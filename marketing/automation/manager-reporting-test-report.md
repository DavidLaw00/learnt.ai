# Manager reporting: Phase 7 test report

Bubble app `learntai`, branch `manager-reporting` (`53pxu`), development database only. Nothing deployed to live.
Date: 2 December 2026. Savepoints SP-039 and SP-040 cover the fixes made during testing (see `bubble-changelog.md`).

## How this was tested, and what it can't cover

- **Done by the agent:** data-level tests in the development database (changing teams, managers and members in the Spice Ltd test organisation, then reading the stored scope lists), workflow and privacy-rule inspection, and Bubble's issue checker.
- **Not possible for the agent:** logging in as a real learner or manager. Run mode is password-protected, so the agent cannot open pages, take screenshots or try URLs as another user. Every test marked **Browser check (David)** needs a person logged in as that user.
- All test data changes were reversed and checked afterwards.

## Bugs found and fixed during Phase 7

1. **Scope lists were incomplete (fixed, SP-039).** In Spice Ltd, the L&D manager had Marketing in their teams but none of Marketing's 10 people. The "leaders" manager was missing both teams two levels down. Cause: each recalculation cleared the lists, then filled them over several steps plus parallel per-team jobs. Overlapping runs, which happen whenever several records change together, wiped or overwrote each other's results.
   **Fix:** `recalculate-manager-scope` now writes each list once, completely:
   - teams from a single nested search (the manager's teams plus 5 levels below)
   - learners from a single merged search over the first 20 teams.
   Overlapping runs now all write the same complete answer. The old per-team job runs only when a manager's scope has more than 20 teams (see limits).
2. **Team create and edit had no server-side admin check (fixed, SP-040).** The four team-saving workflows on `embed_admin_team_mgmt` relied only on the page-load redirect, which runs in the browser and can be bypassed. A non-admin who bypassed it could make themselves a team's manager and, through the new triggers, gain reporting access. Each workflow now also requires `Current User's Embed_Role is admin`.

## Results

Key: **Pass** = verified by the agent. **Browser check (David)** = needs a person logged in as that user. **Not done** = gap, with the reason.

### A. Ordinary learner
| # | Test | Result |
|---|---|---|
| 1 | Cannot see My team reports | Browser check (David). Built to show only when `mgr_reporting_teams` is not empty; learner lists are empty. |
| 2 | Cannot open manager reporting by URL | Browser check (David). Page guards redirect when the scope is empty, and privacy rules return nothing. |
| 3 | Own learning works normally | Browser check (David) |
| 4 | Cannot retrieve other learners' records | Pass (rule inspection). Every manager rule requires the record's learner to be in the viewer's stored list, and a learner's list is empty. |

### B. Manager of one team (Spice Ltd, Customer Service manager)
| # | Test | Result |
|---|---|---|
| 5 | My team reports from the learner dashboard | Browser check (David) |
| 6 | Sees only their team | Pass (data). Scope = Customer Service, 5 people. |
| 7 | Cannot see unrelated teams | Pass (data) |
| 8 | Can open their learners | Browser check (David) |
| 9 | Back to personal learning | Browser check (David) |
| 10 | No admin navigation | Browser check (David) |

### C. Manager of several teams
| # | Test | Result |
|---|---|---|
| 11 | Combined results | Pass (data). L&D manager: 3 teams, 21 people. |
| 12 | Can pick each authorised team | Browser check (David). The Team filter now lists only scope teams (SP-038). |
| 13 | Cannot pick other teams | Pass (build). The filter options come from the stored scope. |
| 14 | No double counting | Pass (data). The learner list is de-duplicated; a person in two teams appears once. |
| 15 | Clearing filters stays in scope | Pass (build). "All my teams" means the stored list, never the organisation. |

### D. Hierarchy
| # | Test | Result |
|---|---|---|
| 16 | Senior manager sees descendant teams | Pass (data). The "leaders" manager sees 4 teams, 27 people. |
| 17 | No access to parent teams | Pass (data). The Customer Service and Marketing managers do not see L&D or leaders. |
| 18 | No access to sibling teams | Pass (data). The Customer Service and Marketing managers do not see each other. |
| 19 | Moving a team updates access | Pass (data). Moving Marketing under "leaders" removed it from the L&D manager at once; moving it back restored it. |
| 20 | Circular hierarchies cannot grant access | **Not done.** Lists are de-duplicated, so a loop cannot run forever. But if an admin sets team A's parent to one of A's own descendants, every manager in that loop would see the whole loop. The team form needs validation that refuses a parent that is the team itself or one of its descendants. That validation is not built yet (see outstanding). |

### E. Reporting accuracy
| # | Test | Result |
|---|---|---|
| 21–25 | Admin and manager see identical figures for the same team; KPI cards, charts, capability and learner tables use the scope | Browser check (David). The calculations are unchanged; only the starting list of people differs. Compare the admin and manager views for Customer Service with the same filters. |
| 26 | Actions Needed counts | Browser check (David) |
| 27 | Scheduled, not-overdue initial assessments are not shown as support needs | Browser check (David). The queue logic is the existing admin logic. |
| 28 | Stale evidence not described as poor performance | Browser check (David) |

### F. Record access
| # | Test | Result |
|---|---|---|
| 29–32 | Changing a team, user, intervention or capability ID in the URL | Browser check (David). Each detail page checks scope before loading (Phase 5), and privacy rules return nothing outside scope. |
| 33 | Unauthorised evidence through searches | Pass (rule inspection). Signals, deliveries and score points follow the same learner-in-list rule. |
| 34 | Related records do not leak | Pass (rule inspection), with one open item: the User type's "everyone" rule still exposes `email_confirmed_code` (separate review). |
| 35 | No cross-organisation access | Pass (rule inspection and data). Every rule also requires the same organisation; scope searches are organisation-bound. |

### G. Write protection
| # | Test | Result |
|---|---|---|
| 36–38 | Cannot change scores, answer for others or create signals | Pass (inspection). The learner runners require `learner = Current User` (Phase 2); the engine workflows are backend-only and not public. |
| 39 | Cannot create, reschedule or cancel interventions | Pass for the reporting pages (admin buttons hidden and their workflows blocked in manager mode). `embed_admin_interventions` has no write workflows. |
| 40 | Cannot change own reporting permissions | Pass. The scope fields are written only by backend workflows. Team create and edit now require admin (SP-040). |
| 41 | API endpoints enforce authorisation | Pass. None of the manager-scope or Embed engine backend workflows are public. |

**Wider finding (existed before this work, now mostly fixed in SP-041):** the admin pages' write workflows had no admin check on the server, only the page redirect. A non-admin who bypassed it could, for example, make themselves admin. SP-041 added `Current User's Embed_Role is admin` to 78 workflows on 13 admin pages:
- users, teams, tags, job roles, capabilities
- permissions, settings, billing
- content sets, content generation, get started
- the old broken content set page, which had no guard at all.

Still to do:
- the reusable popups those pages use
- the three automatic onboarding steps on the content generation page, left unchanged so onboarding is not broken.

### H. Email
| # | Test | Result |
|---|---|---|
| 42–50 | Recipients, BCC, de-duplication, limits, no automatic sending, no record changes | Browser check (David). Built in Phase 6 as mailto links only: no email is sent and no record is changed. "Email manager" excludes the Current User and is hidden when no other manager exists (SP-038). |

### I. Permission changes
| # | Test | Result |
|---|---|---|
| 51 | Removing a manager revokes access | Pass (data). The Customer Service manager's lists emptied immediately. |
| 52 | Adding a manager grants access | Pass (data). Restoring them filled the lists correctly. |
| 53 | Transferring a learner removes old access | Pass (data). Person 25 moved from Marketing to Customer Service: the Marketing manager lost them. |
| 54 | Transfer grants new access | Pass (data). The Customer Service manager gained them; moving back reversed both. |
| 55 | Deactivating a manager removes access | Pass (data). Status Inactive emptied both lists; Active restored them. |
| 56 | Bookmarked URLs cannot bypass revocation | Pass (build). Access is checked on every load from the current lists. Browser check (David) recommended. |
| 57 | Already-open page respects new permissions | Browser check (David). New searches use current lists; data already shown in the browser cannot be recalled. |
| 58 | Empty scope returns nothing | Pass (build). Manager searches use `ignore_empty_constraints: false`, so an empty list returns no records. |

### J. Regression
| # | Test | Result |
|---|---|---|
| 59 | Admin reporting unchanged | Browser check (David). Every manager change is conditional on manager mode. |
| 60–62 | Learner dashboard and own activities unchanged | Browser check (David) |
| 63–64 | Reminders and engine workflows unchanged | Pass (inspection). Not modified. |
| 65 | User import, team admin and assignment still work | Browser check (David). Team admin now requires the admin role (SP-040), which admins have. |
| 66 | Admin who is also a manager | Browser check (David). The "leaders" manager in Spice Ltd is an admin with a manager scope: the admin menu gives the admin view; `?mode=manager` gives the manager view. |

## Outstanding before customers can use it

1. **Browser acceptance tests (David).** Everything marked Browser check above. Suggested accounts in Spice Ltd:
   - an ordinary learner: any "Billing test person" 05–25
   - single-team manager: person 01 (Customer Service) or 04 (Marketing)
   - multi-team manager: person 02 (L&D)
   - senior manager and admin: person 03 (leaders)
2. **Backfill on live.** On deployment, existing managers have empty lists until something changes. In the editor (live database): Data, App data, Organisation, select all, **Bulk**, choose `recalculate-org-manager-scopes`. In development this has now been done for Spice Ltd and Learnt.ai by the tests above.
3. **Team parent validation (test 20).** The team form should refuse a parent that is the team itself, one of its descendants, or in another organisation.
4. **Admin write-workflow hardening** across the `embed_admin_*` pages (finding above).
5. **Tag names for learner-role managers** (decision from SP-038).
6. **`email_confirmed_code` exposure** on the User "everyone" rule (separate review).

## Known limits

- One manager per team; hierarchy up to 5 levels below a managed team.
- Learner lists are written in one go for up to 20 teams in a manager's scope. Beyond 20, the extra teams' members are added by follow-up jobs, which can still race if many changes happen at once.
- At most 10,000 learners per manager (Bubble list limit).
- Workload: each recalculation runs about 11 team searches and up to 20 user searches per manager affected. It runs only when teams, managers, membership or status change.
