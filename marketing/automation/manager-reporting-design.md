# Manager reporting: Phase 1 findings and permission design

Bubble app `learntai`, branch `manager-reporting` (`53pxu`). Savepoint SP-027 taken before any change.
Status: design for approval. Nothing has been changed in the app yet.

## 1. What already exists

### Data

| Type (editor name) | Relevant fields |
|---|---|
| User | `Embed_Role` (option Embed_UserRole: learner, admin, manager, bd_lead), `Embed_Status` (Active / inactive), `Organisation`, `Teams` (list of Teams), `job_role`, `assignment_tags`, `reporting_managers` (list of User, currently empty for every user) |
| Teams | `manager_user` (one User), `parent_team` (Teams), `Members` (list of User, mostly unused), `active`, `Organisation`, `Admins` |
| Embed_LearnerCapabilityState, Embed_Intervention, Embed_InterventionDelivery, Embed_CompetenceSignal, Embed_CapabilityScorePoint | all carry `learner` and `organisation` directly |

- **Team membership** is held on the learner (`User's Teams`). The existing reports filter with "User's Teams contains <team>". `Teams' Members` is filled on only one test team, so it is not the source of truth.
- **One manager per team** (`manager_user` is a single User). Several managers per team would need a new list field; not proposed now.
- **Hierarchy exists**: `parent_team`. Learnt.ai's test organisation has Founding Team with three child teams.
- An admin can also be a manager: the Founding Team's manager has the admin role. `Embed_Role` holds only one value, so the role cannot represent "admin and manager".

### Reports

`embed_reporting_overview` (and the detail pages built the same way) works like this:

1. Page load runs only when `Current User's Embed_Role is admin`.
2. `ce_load_report_data` sets custom states:
   - `all_report_users` = Search Users (organisation = Current User's, status = dropdown)
   - `all_report_state` = Search Embed_LearnerCapabilityStates (organisation = Current User's, learner in that user search, capability active)
   - `open_report_interventions` = Search Embed_Interventions (same learner constraint, pending or delivered, not completed)
3. `ce_apply_report_filters` narrows `report_users` from `all_report_users` by Team, Job Role, Tag and Status, ignoring empty filters.
4. Every KPI, chart and table is computed from those states.

So the whole report already flows from one list of people. Manager mode can reuse every calculation by changing what `all_report_users` starts from.

### Existing privacy rules: security gaps (these are on Main and live today)

| Type | Existing rule | Problem |
|---|---|---|
| User | "Manager — users in managed teams" | Condition is only "Embed_Role is manager and same organisation". Any user with the manager role can search **every user in the organisation**, including email-confirmation codes. |
| Embed_LearnerCapabilityState | "Manager" | Same condition: any manager-role user can read **every learner's capability state in the organisation**. |
| Embed_CapabilityScorePoint | "Embed_Manager" | Same: organisation-wide score history. |
| Teams | "Embed Manager" | Correctly limited to `manager_user is Current User`, but direct teams only. |
| Embed_Intervention, Embed_InterventionDelivery, Embed_CompetenceSignal | no manager rule | Managers can see only their own records. |

Today one test user has the manager role, so the exposure is small, but it is live. Phase 2 replaces these rules.

## 2. Proposed permission model

**Access comes from relationships, not the role.** A user has manager reporting access when they are logged in, Active, in an organisation, and the `manager_user` of at least one active team in that organisation. The manager role is not needed and is not trusted for reporting.

### New fields on User (two)

| Field | Type | Holds |
|---|---|---|
| `mgr_reporting_teams` | list of Teams | Active teams the user manages, plus active descendant teams, same organisation only |
| `mgr_reporting_learners` | list of User | Every user in the organisation whose `Teams` includes any of those teams (deduplicated) |

Why they are needed: Bubble privacy rules can only check one step from the record ("This record's learner is in Current User's list"). Without a stored list on the manager, a rule cannot express "learner is in a team I manage or that sits under one I manage".

Rules for these fields:
- Written **only** by backend workflows. No page action, input or API call may change them. The User privacy rules give no auto-binding, and the Data API stays off for User modifications by managers.
- Derived from `Teams.manager_user`, `Teams.parent_team`, `Teams.active` and `User.Teams`. Those stay the source of truth.
- `reporting_managers` on each learner (existing, empty) is filled by the same recalculation so the "Email manager" action can find the learner's managers.

### Recalculation

- Backend workflow `recalculate-org-manager-scopes` (parameter: organisation). It recalculates every manager in the organisation and clears the lists of anyone who no longer manages a team. Running it again produces the same result, with no duplicates.
- Descendants are resolved level by level, up to **5 levels** below a managed team. Lists are deduplicated, so a circular parent chain cannot loop or grant extra access.
- It is triggered **at the end of each change**, not nightly, from: team create, edit, deactivate, parent change, manager change; user team change, status change, organisation change; user import; bulk user update.
- **Fail closed**: when a manager's own status is not Active, or the team is inactive, the lists are emptied. Every privacy rule also checks the user is Active and in the same organisation, so a stale list cannot widen access.
- New validation on team edit: a team's parent must be in the same organisation and cannot be the team itself or one of its descendants. The manager must belong to the same organisation.

### Privacy rules (replacing the gaps above)

Every manager rule has this condition shape:

> `Current User's mgr_reporting_learners contains This <record>'s learner` and `This <record>'s organisation is Current User's Organisation` and `Current User's Organisation is not empty` and `Current User's Embed_Status is Active`

| Type | Manager rule | Fields visible to managers |
|---|---|---|
| User | `Current User's mgr_reporting_learners contains This User` (+ org, Active) | first and last name, full name, email, job role, Teams, assignment tags, status, last activity, `reporting_managers`. Not: auth codes, billing, tokens, permission lists, other app fields |
| Teams | `Current User's mgr_reporting_teams contains This Teams` (+ org, Active) | name, description, parent team, manager, active, organisation |
| Embed_LearnerCapabilityState | learner rule above | reporting fields; internal engine fields (`latent_score_S`, streak counters, sweep timestamps) hidden where reports do not use them |
| Embed_Intervention | learner rule above | capability, type, status, scheduled, due, completed, trigger reason |
| Embed_InterventionDelivery | learner rule above | completion, score, scored date, response text where reports show it. Not `response_json` |
| Embed_CompetenceSignal | learner rule above | type, score, timestamp, verified. Not `notes` |
| Embed_CapabilityScorePoint | learner rule above | all except `source_signal` |

The three organisation-wide "manager role" rules are removed. Admin and learner rules are unchanged. Capability, job role and tag types are checked in Phase 2 and changed only if a manager cannot read what the report needs.

**Known limit:** a Bubble list field holds at most 10,000 items, so one manager can cover up to 10,000 learners. That is well above current customers. Larger scopes would need the scope moved onto the records themselves.

## 3. How the reports change (Phases 3 to 6, summary)

- A `mode` URL parameter (`manager`) selects presentation only. Access always comes from the stored lists and privacy rules, so changing the parameter cannot grant anything.
- In manager mode, `all_report_users` = `Current User's mgr_reporting_learners` filtered to the Current User's organisation and the status dropdown. Every existing calculation then runs on that list unchanged. When the list is empty, the page shows the empty state and runs no searches, so it never falls back to the whole organisation.
- Team dropdown options = `Current User's mgr_reporting_teams`. "All my teams" = no team filter, which already means "everyone in `all_report_users`".
- The sidebar is hidden and collapsed in manager mode, a learner-style header is added, and admin-only actions are hidden. The workflows behind them get an explicit admin check.
- Detail pages check that the team, learner, capability or intervention in the URL is within scope before loading anything.
- Learner dashboard: a "My team reports" card, shown only when `Current User's mgr_reporting_teams` is not empty.

## 4. Decisions made because the app differs from the spec

1. **One manager per team.** The spec allows several where the structure supports it. It does not, so this release supports one manager per team. A person can still manage several teams.
2. **Team membership comes from `User's Teams`**, matching the existing admin report, not `Teams' Members`.
3. **Manager access ignores `Embed_Role`.** Existing manager-role users who manage no team lose report access. Admins who manage a team gain the manager view.
4. **Five-level hierarchy cap.**

## 5. Not yet inspected (first step of Phase 2)

- The team, user, import and bulk-update workflows that must trigger recalculation.
- Learner-facing searches on `embed_learner-dash`, `embed_intervention` and the mobile views, which need explicit `learner = Current User` constraints.
- The detail pages, Actions Needed and the mailto actions.
