# Bubble change log: app `learntai`

Every major change to the Bubble app starts with a savepoint. This log records what each one protects, so you can see what restoring it would undo.

## How to read and use this log

- **Newest first.** Each entry is one savepoint plus the changes made after it.
- **Restoring a savepoint undoes every change listed in that entry and every entry above it** on the same branch.
- **To restore:** open the Bubble editor, go to Settings, then Versions (Version control). Choose the branch, find the savepoint by its name or time, and restore it. Restoring is a human action.
- **Times** are UTC. The savepoint number is Bubble's timestamp, which the restore tool also accepts.

## Savepoint naming

From 28 November 2026, savepoints are named like this:

`SP-NNN · Before: <what is about to change> · <branch>`

For example: `SP-008 · Before: daily Paddle sync workflow · paddle-test`

Savepoints SP-001 to SP-007 were made before this naming rule existed, so Bubble shows them by their original messages, listed below.

**Numbering clash (1 December 2026):** two sessions worked at once. The Paddle work on Main used SP-027 to SP-031, and the manager-reporting work on `manager-reporting` also used SP-027 and SP-028. Bubble cannot rename savepoints, so both pairs keep their names; tell them apart by branch and timestamp. New savepoints take the next number after the highest one in this log, whichever branch they are on.

---

## SP-047 · Before: initial assessment popup wording (scheduled, overdue, needed) on capability detail, learner detail and Attention Centre · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 3 December 2026 (UTC)
- **Timestamp:** 1796307651001
- **Why:** David asked that the initial assessment popups tell the manager or admin to remind the person to get started and answer their first question. He also asked for the reporting popups to be checked, the back link to read "Back to Manager Overview" in manager mode, and "Back to my learning" to match the back link.
- **What changed (status popups, same change on three pages):**
  - Pages and popups: `embed_reporting_capability_detail` (`cd_action_popup`), `embed_reporting_learner_detail` (`ld_action_popup`) and `embed_admin_attention-centre` (drawer `ac_drawer_status`). Team detail and the overview have no status popup.
  - Initial assessment scheduled, "What is already happening" (`cd_ias_happen_t`, `ld_ias_happen_t`, `ac_ds_ias_happen_t`):
    - Was: "Embed has already scheduled the next assessed activity."
    - Now: "Embed has automatically scheduled the first assessed question for this capability."
  - Initial assessment scheduled, "Recommended next step" (`cd_ias_next_t`, `ld_ias_next_t`, `ac_ds_ias_next_t`):
    - Was: "No manual action is needed yet."
    - Now: "Remind <first name, or 'this person'> to get started in Embed and answer their first question. This status will update once they have answered. There is no need to schedule anything else."
  - Initial assessment overdue, "Recommended next step" (`cd_iao_next_t`, `ld_iao_next_t`, `ac_ds_iao_next_t`):
    - Was: "Follow up the overdue activity with the learner. Do not create another intervention."
    - Now: "Remind <first name> to get started in Embed and answer their first question, which is now overdue. There is no need to schedule another activity."
  - Initial assessment needed, "Recommended next step" (`cd_iam_next_t`, `ld_iam_next_t`, `ac_ds_iam_next_t`): new conditional. In manager mode (mode = manager, or role is not admin), it reads "Ask an Embed admin to schedule an initial assessment for this capability." The "Schedule initial assessment" button is already hidden in manager mode. Admins see the existing text.
- **What changed (back links):**
  - Text "Back to Organisation Overview" has a new conditional: in manager mode it reads "Back to Manager Overview". Elements: `bVTwY0` (team detail), `bVTsC0` (capability detail), `bVUQm0` (learner detail), `bVUUV0` (Attention Centre).
  - Overview manager header, `bVZPN` "Group Back to my learning", restyled to match the back link:
    - border removed; the hover background conditional deleted
    - height no longer fixed (min height 40px); gap 0
    - `bVZPP` icon changed to `bootstrap arrow-left-square-fill`
    - `bVZPR` text 12px bold white
  - No elements renamed; none touched had default names.
- **Found, not changed (engine):** for one test person, the three first assessments created on 27 November were cancelled on 2 December, when a content set was deactivated. When the set was reactivated a minute later, no new first assessment was created, and the states still show an active intervention count of 1. That is why their popup correctly says nothing is scheduled. A fix to the reactivation path needs approval.
- **Restoring SP-047 undoes:** the popup wording and manager-mode conditionals above, the "Back to Manager Overview" conditionals, and the "Back to my learning" restyle (border, hover colour, icon and size come back).

---

## SP-046 · Before: health donut counts each person once by worst colour · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 3 December 2026 (UTC)
- **Timestamp:** 1796291592919
- **Why:** the donut counted people per colour, so a person red on one capability and amber on another appeared in both slices. Only the Red slice applied the Status dropdown again. David asked for it to be logical for everyone, admins and managers alike.
- **What changed:** the Values of `bVJJW` (Chart Health donut) on `embed_reporting_overview`. Each person is now counted once, by their worst colour:
  - **Red:** people with any red capability.
  - **Amber:** people with any amber capability, minus those in Red.
  - **Green:** people with any green capability, minus those in Red or Amber.
  - All three start from `report_users`, which already applies the Team, Job role, Tag and Status filters. The repeated Status filter on Red was removed. The slices now add up to the number of filtered people who have at least one capability result.
- **Restoring undoes:** the new Values expression only.

---

## SP-045 · Before: overview health card says Team health and fills the row in single-team manager mode · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 3 December 2026 (UTC)
- **Timestamp:** 1796290239582
- **Why:** David saw "Organisation health" on the manager overview, in a narrow card with empty space beside it. For a single-team manager the "Team performance" table next to it is hidden (Phase 4), which left the 300px card on its own.
- **What changed (`embed_reporting_overview`):**
  - `bVIts` (renamed from "Text Organisation health" to **Text Health card title**): new conditional, so in manager mode the title reads "Team health".
  - `bVIsk` (renamed from "Group_ContentList copy" to **Group Health card**): fixed width replaced by min and max width of 300px, so admins see the same size. A new conditional, manager mode with exactly one team, lifts the max width to 100% and removes the right margin, so the card fills the row.
  - `bVJJW` (renamed from "Pie&DonutChart🍩 A" to **Chart Health donut**): centred, max width 420px.
- **Restoring undoes:** the title conditional, the card width change and conditional, the chart centring and the three names.

---

## SP-044 · Before: evidence-needs-refreshing counts exclude no-evidence-yet records · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796231128760
- **Why:** David decided (2 December 2026) that the report cards are a to-do list and should only count real work, the same way for admins and managers. A record with no evidence yet (`evidence_gap_days` = 999) is not refresh work. Its to-do is the first activity, which appears under Overdue activities once it is late. The "Evidence out of date" tab in Actions Needed already left these out.
- **What changed:** each "Evidence needs refreshing" count now also requires `evidence_gap_days ≠ 999`:
  - `bVInh` on `embed_reporting_overview` (people with stale evidence)
  - `td_metrics_cd_metricvalue_gaps` on `embed_reporting_team_detail` (people)
  - `cd_metricvalue_gaps` on `embed_reporting_capability_detail` (records)
- **Not checked:** per-row evidence labels in the people tables and on learner detail. Only the three counts were changed.
- **Restoring undoes:** the three count changes above. The SP-043 changes are kept.

---

## SP-043 · Before: Attention Centre tables visible to managers (RG data source conditions) · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796214949964
- **Why:** David tested as person 01 (Customer Service manager). Actions Needed showed the "Learners in Red" heading with no rows and no empty message. The data did load (SP-042 follow-up), but the tables only took their rows from it for admins.
- **What changed:** the data source conditionals on three repeating groups on `embed_admin_attention-centre` changed from "Current User's Embed_Role is admin" to "Current User's Embed_Role is admin or Current User's mgr_reporting_teams:count > 0", which is the same rule as `ac_wf_load_results`:
  - `ac_support_rg` (RG_Support) conditional 0: Performance concern, from `perf_results`
  - `ac_support_rg` conditional 1: Evidence out of date, from `evidence_results`
  - `ac_follow_rg` (RG_FollowUp) conditional 0: Overdue activities, from `fu_results`
  - The tables still show only what "Load results" put in the page states. In manager mode that is the manager's scope, and privacy rules still apply.
- **Not changed (decision for David):** the overview's "Evidence needs refreshing" card counts records with no evidence yet (gap of 999 days). Actions Needed leaves those out of "Evidence out of date" by design. For Customer Service all 15 records are "no evidence yet", so the card shows 5 people and the tab shows none. This is the same for admins.
- **Restoring undoes:** the three conditional changes above.

---

## SP-042 · Before: manager fixes on capability detail, team detail, attention centre and overview redirect · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796211523491
- **Why:** David tested as a learner-role manager (person 03 after removing their own admin role) and found 4 problems: no data on capability detail or Actions Needed, content left-aligned, Back going to the learner dashboard, and the admin sidebar flashing on load.
- **What changed:**
  - **Data:** the page-load conditions on `cd_wf_load` (capability detail) and `ac_wf_init` (Actions Needed) were admin-only. They now run for admins or anyone with a manager scope. The existing manager-mode data steps then load the scoped data.
  - **Back to overview:** overview guard `bVSOU` now sends a non-admin to the learner dashboard only if they have no manager scope or are inactive. New workflow `bVZQq` ("Page loaded (manager without mode): reload in manager mode") reloads the overview with `mode=manager` when a manager arrives without it. Any back link that drops the mode now lands correctly.
  - **Alignment:** `cd_dashboard_pane`, `ac_dashboard_pane` and `td_dashboard_pane` now have a 1,160px max width, so they centre in manager mode as the overview does. The admin view is unchanged.
  - **Sidebar flash:** `cd_bVHEm`, `ac_bVHEm` and `td_bVHEm` are now hidden by default and shown only for admins outside manager mode, with the narrow-screen hide applied after. Before, they were visible by default and hidden only once the user's role had loaded.
- **Restoring undoes:** all of the above.
- **Follow-up batch (same savepoint), after David's re-test:**
  - `td_wf_load_snapshot` (team detail) and `ld_wf_learner` (learner detail) only loaded for the "admin" or "manager" **role**, so a learner-role manager got a blank page. Both now load for admins or anyone with a manager scope.
  - `ac_wf_load_results` (the Actions Needed "Load results" event) was still admin-only, so it now uses the same rule.
  - The overview sidebar `bVHEm` and the learner detail sidebar `ld_bVHEm` are now hidden by default and shown only for admins outside manager mode. That is the same fix as the other pages, which stops the flash.
  - `ld_dashboard_pane` now has a 1,160px max width so it centres.

## SP-041 · Before: admin-only server checks on write workflows across embed_admin pages · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796197200503
- **Why:** the admin pages relied only on a page-load redirect, which runs in the browser and can be bypassed. Bubble checks workflow conditions on the server, so each workflow that writes data or calls Paddle now also requires `Current User's Embed_Role is admin`. That matches the page guard. Existing conditions are kept: the admin check is added in front with "and".
- **What changed (IN PROGRESS: pages done so far):**
  - `embed_admin_user_mgmt`: `bUoWI` bulk update, `bUolw` and `bUpDT` create tag, `bUouH` create user, `bUpQK` and `bUrAd0` edit user, `bUplQ` import upload.
  - `embed_admin_billing`: `bVYyj` and `bVYyp` checkout, `bVZCJ`, `bVZEm` sync, `bVZFD` portal, `bVZFn` invoice, `bVZFr` page-load invoice list, `bVZGH` and `bVZIg` card update, `bVZGL` change plan, `bVZGv` cancel, `bVZIk` restore.
  - `embed_admin_permissions`: `bVLlw` add admin, `bVLmq` remove admin.
  - `embed_admin_settings`: `bVLIC` repair sweep, `bVLIY` save settings.
  - `embed_admin_tag_mgmt`: `bUrIh`, `bUrKC`, `bUrJK`, `bUrKO`.
  - `embed_admin_job_roles`: `bUspe`, `bUsrC`, `bUsqH`, `bUsrO`.
  - `embed_admin_capability_mgmt`: `bUviE`, `bUvjc`, `bUvyX`, `bUvyp`, `bUvih`, `bUvjo`.
  - `embed_admin_content_sets`: `bUjjA` new content set.
  - `embed_admin_content_set` (18): `bUzZe`, `bVIUe`, `bVIVQ` add items; `bUzcw`, `bVCaA`, `bVCaf` save events; `bUzaq` assign, `bUzay` unassign; `bVIQv` deactivate; `bVIbD` edit title; `bVNyo0`, `bVOAg0` audience; `bVPzv`, `bVQCp` pause or resume; `bVQBV` delete audience; `bVPxe` approve all; `cs_rl_wf_arch_ok` archive and `cs_rl_wf_restore` restore resource.
  - `embed_admin_content-generation` (11): `bVAyh`, `bVDfB`, `bVDqi` save events; `bVCMP`, `bVDZw`, `bVDmE` approve; `bVCce`, `bVDaE`, `bVDmP` reject; `bVEBo` approve all; `bVEEt` finish review. Left unchanged on purpose: the three "condition is true" onboarding steps (`bVCJh`, `cg_wf_ob_review`, `cg_wf_ob_appr`), to avoid breaking onboarding; the page itself still requires admin.
  - (`embed_admin_team_mgmt` was done in SP-040; `embed_admin_interventions` has no write workflows.)
  - `embed_admin_get_started`: `bUwPJ` user import upload.
  - `embed_admin_content_set_broken` (an old page with **no admin guard on load**): `bUkKj` activate, `bUkMV` deactivate, `bUlga` assign, `bUlik` unassign, `bUkoQ` add item, `bUlHq0` save. Recommended: delete this page if it is no longer used.
  - **Total: 78 workflows on 13 pages** (plus 4 team workflows in SP-040). Bubble's issue check: no issues on any batch.
  - **Not yet checked:** the reusable elements used by these pages (`embed_generate_content`, `Generate_content`, `embed_go_live_popup`, `embed_add_live_audience`, `embed_select_content_set__for_assignment`, `embed_contentsets_line_settings_menu`, `embed_supporting_resources`, `embed_add_resource`, `embed_onboarding_generate_content`). Some may also be used on learner or onboarding pages, so each needs checking before an admin-only condition is added.
- **Restoring undoes:** the admin checks listed above.

## SP-040 · Before: admin-only conditions on team create and edit workflows · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796196988258
- **What changed:** on `embed_admin_team_mgmt`, the four team-saving workflows now also require `Current User's Embed_Role is admin`:
  - `bUqaf0` New Team (Active)
  - `bUrBC0` New Team (Inactive)
  - `bUqbW0` Existing Team (Active)
  - `bUrBU0` Existing Team (Inactive)

  Before, only the page-load redirect protected them, so a non-admin who bypassed it could set themselves as a team's manager and gain reporting access. Existing names kept; nothing created.
- **Restoring undoes:** the admin checks on those four workflows.

## SP-039 · Before: rebuild recalculate-manager-scope as single atomic writes (race fix found in Phase 7) · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796196481280
- **Why:** Phase 7 found incomplete scope lists in Spice Ltd. Overlapping recalculations cleared and refilled the lists over several steps and parallel jobs, wiping each other's results.
- **What changed in backend workflow `recalculate-manager-scope` (`bVZKo`):**
  - Step `bVZKq`: now clears both lists only when the manager is not eligible (not Active, no organisation, or organisation inactive).
  - Step `bVZKr`: sets `mgr_reporting_teams` in one write, from a nested search of the manager's active teams plus 5 levels of active descendants in the same organisation, made unique.
  - Step `bVZKs`: sets `mgr_reporting_learners` in one write, merging a search of users in each of the first 20 scope teams, made unique and filtered to the manager's organisation.
  - Steps `bVZKt` to `bVZKw` (the old level-by-level additions): deleted.
  - Step `bVZKx`: now schedules `add-team-members-to-manager-scope` only for teams 21 onwards, and only when the scope has more than 20 teams.
  - Issue check clean.
- **Tested in the development database (Spice Ltd):** moving a team, removing and re-adding a manager, transferring a learner and deactivating a manager all updated the lists correctly. All test data was restored. Learnt.ai's organisation was recalculated by clearing and restoring Founding Team's manager.
- **Restoring undoes:** the rebuilt steps (the old race-prone version comes back).

## SP-038 · Before: manager filter options and hide Email manager when no other manager · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796195566166
- **What changed:**
  - **Filter options limited to the manager's scope** (new conditionals; admin view unchanged):
    - Overview (`embed_reporting_overview`, when `mode=manager`): Job Role dropdown `bVGxY` and Tag dropdown `bVGxe`. The Team dropdown `bVGxS` was already limited.
    - Capability detail: `cd_filter_team`, `cd_filter_jobrole`, `cd_filter_tag`.
    - Actions Needed: `ac_filter_selected_team`, `ac_filter_selected_job_role`, `ac_filter_selected_tag`.
    - Teams come from `Current User's mgr_reporting_teams`. Job roles and tags come from `Current User's mgr_reporting_learners`, each one's job role or tags, made unique.
  - **"Email manager" hidden when there is no other manager** (`ac_f_email_mgr` and `ac_s_email_mgr`): a new conditional hides the button in manager mode when the learner's active team managers with an email address, other than the Current User, number zero. This is the same list the chooser shows.
  - No elements, workflows or fields created, so nothing to rename.
- **Not done:** a privacy rule letting team managers with the learner role read tag names. Bubble rejects every condition that checks "manages at least one team" or "tag belongs to a learner in my scope", because privacy rules only accept one-step checks. The only rule Bubble accepts would show every tag name in the organisation to every active user, so it was left for David to decide. Job roles are unaffected: learner-role users can already read job roles in their organisation.
- **Restoring undoes:** the filter conditionals and the Email manager hide conditionals above.

## SP-037 · Before: manager mode on Actions Needed (attention centre) and email actions · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796194945377
- **Why:** Phase 6 of manager reporting: the Actions Needed page (`embed_admin_attention-centre`) and its mailto actions for managers. Manager mode is decided as in SP-036: URL `mode=manager`, or the user is not an admin.
- **What changed (all on `embed_admin_attention-centre`):**
  - **Access guard `ac_bVSOU`:** previously every non-admin was sent to the learner dashboard. Now that happens only to someone in manager mode without a non-empty scope or an Active account.
  - **Workflow `Load results`:** the three existing loads (`ac_wf_load_results_set_fu_results`, `_perf_results`, `_evidence_results`) now run only for admins in admin mode. New manager-mode twins:
    - `Set fu_results from manager scope (manager mode)` (bVZQS)
    - `Set perf_results from manager scope (manager mode)` (bVZQT)
    - `Set evidence_results from manager scope (manager mode)` (bVZQU)
    - Each has the same conditions, sorting and filters as the admin version, but starts from Current User's `mgr_reporting_learners`. Empty constraints are not ignored at the outer search, so an empty scope returns nothing.
  - **Group email, workflow `Email affected learners`:** the admin recipient search (`ac_wf_bulk_email_a1`) is admin mode only. The new `Set bulk_emails from manager scope (manager mode)` (bVZQV) builds the list only from the manager's people with overdue activities who match the filters and have an email, deduplicated, at the moment the button is clicked. These are unchanged: learners go in BCC, the email is addressed to the Current User, the 25-recipient limit, the confirmation pop-up and the template. Nothing is sent automatically.
  - **Email manager (overdue and support):** the admin option lists (`ac_wf_f_email_mgr_a0`, `ac_wf_s_email_mgr_a0`) are admin mode only. The new versions `Set manager_options excluding me (manager mode, overdue)` (bVZQW) and `(manager mode, support)` (bVZQX) offer the learner's active team managers with an email, minus the Current User. They don't require the "manager" role, because managers are now defined by team relationships. Teams outside the manager's scope are hidden by privacy, so only managers of in-scope teams appear.
  - **Create support actions:** "Schedule initial assessment" (`ac_ds_iam_primary`), "Schedule evidence refresh" (`ac_ds_erm_primary`) and "Create support" (`ac_ds_sn_primary`) are hidden in manager mode, and their workflows now require admin mode.
  - **Back** (bVUUz0) sends `mode=manager` when in manager mode.
  - **Layout:** `Group_Sidebar` (`ac_bVHEm`) hidden and `Group YZZ` (`ac_bVHEo`) centred in manager mode.
- **Known limits:**
  - **Email manager button:** if the learner has no other manager, it still shows and opens an empty chooser. It should be hidden in that case; this is left for the test pass.
  - **Filters:** the Team, Job Role and Tag filters list organisation values, but can only narrow the results.
- **Restoring undoes:** all of the above.

---

## SP-036 · Before: manager mode on team, capability and learner detail pages · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796193928370
- **Why:** Phase 5 of manager reporting: the detail pages behind the overview's View links.
- **How manager mode is decided on these pages:** `mode=manager` in the URL, or the user is not an admin. Admins get manager mode only through the URL, so the admin experience is unchanged; for everyone else these pages are always in manager mode.
- **What changed:**
  - **Access guards:** `td_wf_noaccess`, `cd_bVSOU`, `ld_bVSOU`. Previously anyone with the admin or manager role got in. Now someone in manager mode is redirected (team detail to the no-access page, the other two to the learner dashboard) unless they have a non-empty scope and are Active. Admins in admin mode are unaffected.
  - **New scope checks:**
    - `Page loaded (manager mode): redirect if team not in scope` (bVZQJ) on team detail.
    - `Page loaded (manager mode): redirect if learner not in scope` (bVZQM) on learner detail.
    - Each sends the user to `embed_reporting_overview?mode=manager` if the team or learner in the URL is not in their `mgr_reporting_teams` or `mgr_reporting_learners`. A changed URL cannot open someone else's team or person.
  - **Capability detail data, workflow `ce_load_report_data`:** the three existing loads (`cd_load_a0` to `a2`) now run only for admins in admin mode. New twins in manager mode:
    - `Set all_report_users from manager scope (manager mode)` (bVZQP)
    - `Set all_report_state from manager scope (manager mode)` (bVZQQ)
    - `Set open_report_interventions from manager scope (manager mode)` (bVZQR)
    - All three are limited to the manager's people, with empty constraints not ignored.
  - **Team and learner detail data:** unchanged. They only show a team or person that passed the scope check, and privacy rules cover the rest.
  - **Admin-only actions hidden and blocked in manager mode.** Each button has a new hide conditional, and its workflow now requires admin mode:
    - Capability detail: Schedule initial assessment (`cd_iam_primary`), Schedule evidence refresh (`cd_erm_primary`), Create support (`cd_sn_primary`), Manage (`cd_manage`), View capability in admin (`cd_viewcap`).
    - Learner detail: Schedule initial assessment (`ld_iam_primary`), Schedule evidence refresh (`ld_erm_primary`), Create support (`ld_sn_primary`).
    - New intervention button (`ld_newintervention`): hidden only. Its workflow already required the admin role.
  - **Layout:** on all three pages `Group_Sidebar` is hidden and `Group YZZ` centres its content in manager mode.
  - **Navigation carries manager mode:**
    - The overview's team and capability View links pass `mode` through.
    - The capability and learner detail Back buttons, and the team and learner "invalid record" redirects, send `mode=manager` when in manager mode.
    - Team detail's Back already passes its current URL settings along.
- **Known limits:**
  - **Header:** the detail pages have no "My team reports" header; they use their existing Back buttons.
  - **Admins who also manage a team:** links between detail pages (team to learner, capability to team) don't add `mode`, so these users fall back to the admin view after that step. Everyone else stays in manager mode by role.
  - **Capability detail filters:** the Team, Job Role and Tag dropdowns still list organisation values. Choosing one only narrows the manager's data.
  - **Actions Needed:** links to the Actions Needed page (`embed_admin_attention-centre`) still go to the admin-only page. That is Phase 6.
- **Restoring undoes:** all of the above.

---

## SP-035 · Before: manager-scoped data, headings, team filter and My teams table on the overview · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796188712668
- **Why:** Phase 4 of manager reporting. In manager mode every figure must come from the manager's own scope, including for someone who is both admin and manager.
- **What changed (all on `embed_reporting_overview`):**
  - **Workflow `ce_load_report_data`:**
    - The existing action is renamed `Set report states for whole organisation (admin mode)` (bVJHa) and now runs only when `mode` is not `manager`. Its searches are unchanged.
    - New action `Set report states from manager scope (manager mode)` (bVZQG), only when `mode=manager`. It sets the same three states from the manager's scope: people = Current User's `mgr_reporting_learners` filtered to their organisation and the Status filter; capability states and open interventions = searches limited to those people (organisation, active capabilities, and pending or delivered not completed, as in admin mode). Empty constraints are not ignored, so an empty scope returns nothing.
    - Every KPI, table and chart already reads these states, so the calculations are the same in both modes.
  - **Text_Title** (bVHEO) reads "My team overview" in manager mode.
  - **Text Monitor organisation** (bVHEK) reads "Understand capability across your teams, identify where support is needed and follow up outstanding activities." in manager mode.
  - **Text Team performance** (bVJEk) reads "My teams" in manager mode.
  - **DropdownReportTeam** (bVGxS): in manager mode, choices are Current User's `mgr_reporting_teams` and the placeholder is "All my teams". Clearing it returns all of the manager's people, never the organisation.
  - **RepeatingGroup Teams** (bVJEC): in manager mode, lists only teams that are both in the report and in the manager's scope.
  - **Group_Filter_Team** (bVGxN) and **Group_ContentList copy 3** ("My teams" table, bVJDi): hidden when the manager has exactly one team.
  - **New `Text Manager scope label`** (bVZQH) under the subtitle, manager mode only: "Showing results for: <selected team, or All my teams>", or the single team's name.
- **Not changed:** the Job Role and Tag dropdowns still list every role and tag in the organisation. Choosing one narrows the manager's people, so it cannot widen access. The admin view is unchanged.
- **Restoring undoes:** all of the above. Manager mode goes back to the organisation-wide searches, limited only by privacy rules.

---

## SP-034 · Before: align learner dashboard header and manager-mode report layout · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 2 December 2026 (UTC)
- **Timestamp:** 1796188520021
- **Why:** David's test screenshots: on the learner dashboard the header links sat far to the left of the main card, and in manager mode the report content stayed left-aligned after the sidebar was hidden.
- **What changed:**
  - **`embed_learner-dash`, `Page Wrapper` (bUdEU, the header row):** min width 90% to 0px, max width 1160px to 850px (the same as `Group_Main`), alignment centre to right, side margins 20 to 0, top and bottom margins 5 to 10. The header links now sit above the right-hand edge of the main card.
  - **`Group Nav My team` (bVZNp):** new conditional hides it when Current User's Embed_Role is admin. Admins keep the "Admin Dashboard" link and still reach team reports from the "My team reports" card.
  - **`embed_reporting_overview`, `Group YZZ` (bVHEo):** new conditional centres its contents when `mode=manager`, so the report lines up under the manager header. The admin layout is unchanged.
  - **`Group Back to my learning` (bVZPN):** styled as a pill (1px light border, rounded 18, padding 14).
- **Restoring undoes:** these layout changes only.

---

## SP-033 · Before: manager navigation, learner dashboard card and manager-mode layout on reports · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 1 December 2026 (UTC)
- **Timestamp:** 1796122080982
- **Why:** Phase 3 of manager reporting. Managers reach team reports from their learner dashboard without the admin environment.
- **What changed:**
  - **`embed_learner-dash`, new:**
    - `Group My team reports card` (bVZNd), in Group_Main below the organisation label, with `Icon My team reports`, `Group My team reports text`, `Text My team reports title`, `Text My team reports description` and `Button View team reports` (bVZNn). Visible only when Current User's `mgr_reporting_teams` count > 0 and they are Active. No team statistics on the dashboard.
    - `Group Nav My team` (bVZNp), with `Icon Nav My team` and `Text Nav My team`, in the header row before the admin button. Same visibility rule.
    - Workflows `Button View team reports clicked: open team reports (manager mode)` (bVZOQ) and `Group Nav My team clicked: open team reports (manager mode)` (bVZOT), both going to `embed_reporting_overview` with `mode=manager`.
  - **`embed_reporting_overview`, new:**
    - `Group Manager header` (bVZPJ), with `Text Manager header title` ("My team reports") and `Group Back to my learning` (bVZPN) plus its icon and text. Visible only in manager mode (URL `mode=manager`, a non-empty scope, Active).
    - Workflow `Group Back to my learning clicked: go to learner dashboard` (bVZPT).
    - Workflow `Page loaded (manager mode): load team report data` (bVZPE): resets the loaded flag, sets the Organisation state and runs `ce_load_report_data`, only in manager mode.
  - **`embed_reporting_overview`, changed:**
    - `Group_Sidebar` (bVHEm): new conditional hides it (and collapses its 290px) when `mode=manager`.
    - `Page loaded: redirect if not admin and not in manager mode` (bVSOU, renamed): previously sent every non-admin to the learner dashboard. Now it does so unless they are in manager mode with a non-empty scope and Active.
    - "Page is loaded_Admin" (bVHGG): now also requires `mode` is not `manager`, so the admin load never runs in manager mode.
    - The page's child order was renumbered by Bubble when the header was inserted (Group YZZ order 18 to 2); the visual order is unchanged.
- **Fix (1 December 2026, after David's test):** the three scope backend workflows from SP-028 (manager-reporting) never filled the lists. They read their parameters with "Current Workflow Item", which resolved to empty when run, so `recalculate-org-manager-scopes` stopped at its condition and `recalculate-manager-scope` changed nothing. Every parameter reference in `add-team-members-to-manager-scope` (bVZKk, bVZKm), `recalculate-manager-scope` (bVZKq to bVZKx) and `recalculate-org-manager-scopes` (bVZKy, bVZLA) now uses "API Event Parameter" with the workflow's id, as the editor-built workflows do. Found in the server logs: 83 runs of `recalculate-manager-scope` with no lists written, and 5 runs of `recalculate-org-manager-scopes` stopping at "org is not empty".
- **Security note:** the `mode` parameter only chooses the layout. Data access still depends on the privacy rules from SP-028 (manager-reporting), so a manager who removes the parameter is simply redirected, and an admin who adds it sees only their manager scope once Phase 4 is in.
- **Restoring undoes:** all of the above. The learner dashboard loses the card and link, and the overview goes back to admin-only.

---

## SP-028 (manager-reporting) · Before: manager scope fields, recalculation workflows and manager privacy rules · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`)
- **Time:** 30 November to 1 December 2026 (UTC)
- **Timestamp:** 1796051587991
- **Why:** Phase 2 of manager reporting (design in `marketing/automation/manager-reporting-design.md`). Gives managers secure, relationship-based read access to their own teams' records, and closes the old rules that let any user with the "manager" role read their whole organisation.
- **What changed:**
  - **User, new fields:** `mgr_reporting_teams` (list of Teams), `mgr_reporting_learners` (list of User). Written only by the backend workflows below.
  - **Backend workflows, new (none exposed as public API, all ignore privacy):**
    - `recalculate-org-manager-scopes` (bVZKy, parameter `org`): runs `recalculate-manager-scope` for every team manager in the organisation and anyone who still holds a scope list there.
    - `recalculate-manager-scope` (bVZKo, parameter `manager`): clears both lists, then (only if the manager is Active and their organisation is active) sets the teams they manage, adds active descendant teams level by level up to 5 levels (same organisation only), and runs the next workflow for each team.
    - `add-team-members-to-manager-scope` (bVZKk, parameters `manager`, `team`): adds that team's members (same organisation) to the manager's learner list, only while the team is still in their list and active.
  - **Database triggers, new:**
    - `user-team-or-status-changed: recalculate-manager-scopes` (bVZMl): when a user's Teams, status or organisation changes, recalculates the managers of the old and new teams and up to five parent levels, plus the user themselves.
    - `team-structure-changed: recalculate-org-manager-scopes` (bVZMn): when a team's manager, parent, active flag or organisation changes (including create and delete), recalculates the old and new organisation.
  - **Privacy rules.** Each manager rule checks: Current User's scope list contains the record's learner (or team), the record is in Current User's organisation, Current User's organisation is not empty, and Current User is Active.
    - Embed_LearnerCapabilityState: "Manager" (org-wide, role-based) replaced by "Manager — learners in reporting scope", all fields.
    - Embed_CapabilityScorePoint: "Embed_Manager" (org-wide) replaced, fields limited (no `source_signal`).
    - User: "Manager — users in managed teams" (org-wide, included email-confirmation codes) replaced, fields limited to name, profile picture, job role, Teams, tags, status, last activity, organisation.
    - Teams: "Embed Manager" (direct teams only, all fields) replaced with scope-based rule, no members, admins or subscriptions.
    - Embed_Intervention, Embed_InterventionDelivery, Embed_CompetenceSignal: new "Manager — learners in reporting scope" rules with limited fields (no audit reasons, raw JSON responses, internal notes or processing dates).
  - **Intervention runner hardened:**
    - `embed_intervention`, "Set Current_Intervention State" (bUcxA): the URL search now also requires `learner = Current User`.
    - Mobile view `intervention`, "Set Current_Intervention State" (bVTFW0): only sets the intervention when its learner is Current User. Either way, someone else's intervention resolves to nothing and the existing "no intervention found" guard redirects.
  - **Removed:** a draft action that would have filled each learner's `reporting_managers`. Bubble's checker rejected it, and the field is not needed.
- **Restoring undoes:** all of the above. The old role-based manager privacy rules come back, including the organisation-wide gap.

---

## SP-032 · Before: prefill admin email in Paddle checkout (find/create Paddle customer, customer_id on transaction) · Main

- **Branch:** Main (`test`), at David's request
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796062444363
- **Why:** David asked for the admin's email to be filled in for them in the Paddle checkout. Passing the email to `Paddle.Checkout.open` had broken checkout on live (SP-031 follow-up), so this attaches a Paddle customer to the transaction on the server instead and leaves the browser script unchanged.
- **What changed:**
  - **Two new API Connector calls** in the Paddle Billing collection (bVYuY):
    - `find_customer_by_email` (bVZMV): GET `/customers?email=`.
    - `create_customer` (bVZMY): POST `/customers` with `{"email": ...}`.
    - Both are actions and use the `paddle_api_host` global expression for the host. Initialising `create_customer` made one sandbox customer, `embed-init-test@example.com`.
  - **Two new steps in each of the six checkout workflows**, placed before the server script:
    - Billing page: monthly button (bVYyj), annual button (bVYyp), and page-load monthly (bVZLS) and annual (bVZLN).
    - Content set page: pop-up monthly (bVZLw) and pop-up annual (bVZLq).
    - The steps:
      - `Find Paddle customer by admin email` runs only when the organisation has no `paddle_customer_id` and the user has an email. Its IDs are bVZMb, bVZMd, bVZMf, bVZMh, bVZMj and bVZMZ.
      - `Create Paddle customer if none found` runs under the same condition and only when the find step returned nothing. Its IDs are bVZMc, bVZMe, bVZMg, bVZMi, bVZMk and bVZMa.
  - **Six server scripts** (bVYym, bVYys, bVZLP, bVZLU, bVZLt, bVZLz):
    - A new key, `customer`, is joined from three sources: the organisation's `paddle_customer_id`, the customer found by email, or the newly created customer. Only one of these is ever filled.
    - Each script now adds `customer_id` to the transaction body when that key has a value. Paddle then prefills and locks the email in checkout.
  - **Unchanged:** the browser "Run javascript" steps still use the plain `Paddle.Checkout.open({transactionId, settings})` that is known to work.
- **Restoring SP-032 undoes:** the twelve find/create steps and the `customer_id` line and key in the six server scripts. The two API calls were created just before the savepoint, so they stay. Delete them by hand if they are no longer wanted.
- **If checkout breaks:** restore SP-032, or remove the `customer` key from the six server scripts. Checkout then goes back to asking for the email.

## SP-031 · Before: checkout on the content set page, and assign the selected people after payment · Main

- **Branch:** Main (`test`), at David's request
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796056614834
- **Why:** when an admin assigned people beyond the free 25, the pop-up sent them to Billing to pay, and the people they had selected were forgotten. David asked for checkout to open where they are, and for those people to be assigned once payment goes through.
- **What changed:**
  - **New data type `Embed_PendingAssignment`:**
    - Fields: organisation, content_set, users (list), assigned_by, places, cycle, status (pending / done / cancelled), applied_at.
    - Privacy rule "Creator only": only the admin who created it can see or find it. The backend reads it with privacy rules ignored.
  - **New backend workflow `billing-apply-pending-assignments`** (bVZLb), with parameter `org`. It takes the organisation's most recent pending selection from the last 24 hours and:
    1. schedules `wf_assign_content_set_to_user` for each saved person (snapshot, manual, assigned by the original admin) (bVZLe)
    2. schedules `wf_refresh_content_set_counts` (bVZLf)
    3. marks the selection done (bVZLg).

    The normal assignment gate still applies.
  - **Webhook `paddle_webhook`:** new step `New plan active: assign the people saved before checkout` (bVZLh). On `subscription.created` with status active, it runs the workflow above 5 seconds later, after the organisation has been marked active.
  - **Content set page (`embed_admin_content_set`):**
    - **HTML header:** loads Paddle.js, using the same sandbox/live check as elsewhere. It reports `checkout.completed` and `checkout.closed` (without payment) back to the page.
    - **New custom state `checkout_status`** (text).
    - **Four new JavascripttoBubble elements,** placed at the bottom of the page:
      - `JStoB Plan chooser annual picked` (bVZLi)
      - `JStoB Plan chooser monthly picked` (bVZLk)
      - `JStoB Checkout paid` (bVZLm)
      - `JStoB Checkout closed without paying` (bVZLo)
    - **Workflows:**
      - `Annual picked in pop-up: save selection and open checkout` (bVZLq) and `Monthly picked in pop-up: save selection and open checkout` (bVZLw). Each saves the selection as an `Embed_PendingAssignment`, builds the transaction with the same server script as Billing, creates it in Paddle, and opens checkout with the email filled in and quantities locked.
      - `Checkout paid: show confirmation and refresh the list` (bVZMC): sets `checkout_status` to paid and refreshes the assignment list after 12 and 30 seconds.
      - `Checkout closed without paying: cancel the saved selection` (bVZMH).
      - `Group_assign_selected is clicked` now resets `checkout_status` (bVZMK).
    - **Popup Assignment refused:**
      - New `Text Payment received` (bVZML), shown after payment.
      - The message (bVZCR) and the plan chooser (bVZLX) are hidden after payment.
      - The chooser's "Continue to payment" button now opens checkout on this page. Pages without the new connectors still go to Billing, as before.
- **Restoring undoes:** all of the above. The pop-up goes back to sending admins to Billing, and their selection isn't remembered. The data type stays in the database until it's removed by hand.
- **Follow-up fixes after the first live test (same day, no new savepoint):**
  - `JStoB Plan chooser annual picked` and `JStoB Plan chooser monthly picked` now have "Publish value" switched on. Without it, the number of places reached Bubble empty and the plan fell back to 26.
  - Paddle checkout showed "Something went wrong" when opened from the pop-up. The only change since the last successful live purchase was the email prefill from SP-030 (`customer.email` passed with `transactionId`), so it has been removed from all six "open checkout" steps (bVZBv, bVZBw, bVZLR, bVZLW, bVZLv, bVZMB). The quantity lock (`allowQuantity: false`) stays. To prefill the email later, create the Paddle customer first and put its id on the transaction.
  - The checkout still failed on live with only `allowQuantity: false` left. All six steps are now back to the exact script that worked on live earlier today: `Paddle.Checkout.open({ transactionId, settings: { displayMode: "overlay", theme: "light" } })`. The checkout quantity controls show again. Changing them in Paddle doesn't change Embed: the overnight sync resets the subscription to the places in use.

---

## SP-030 · Before: prefill the admin's email in Paddle checkout · Main

- **Branch:** Main (`test`)
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796056142240
- **What changed:** in the four "Run javascript" steps that open checkout on Billing, the script now passes the email and turns off quantity and line editing. The four steps are:
  - Button Pay monthly (bVZBv)
  - Button Pay annually (bVZBw)
  - `Page loaded with checkout=year: open annual checkout` (bVZLR)
  - `Page loaded with checkout=month: open monthly checkout` (bVZLW)

  The details:
  - `param2` is the current user's email, passed as `customer.email`. If the user has no email stored (for example some SSO accounts), the field is left blank.
  - `settings.allowQuantity: false`, so the buyer can't change quantities or remove lines in checkout. Changing them would put the subscription out of step with the places chosen in Embed.
  - `settings.allowDiscountRemoval: false`.
- **Restoring undoes:** the email prefill and the quantity lock.

---

## SP-029 · Before: treat /version-live as live (not sandbox) in Paddle.js headers and plan choosers · Main

- **Branch:** Main (`test`)
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796055688618
- **Why:** On `learnt.ai/version-live/...`, the page treated itself as the sandbox, because the check was "the path starts with `/version-`". Bubble created the transaction in live Paddle, but checkout opened with the sandbox Paddle.js, so Paddle's overlay showed "Page Not Found".
- **What changed:** the sandbox check is now `/^\/version-(?!live(\/|$))/`. That means sandbox on `/version-test` and branch versions, and live with no prefix or on `/version-live`. It's updated in:
  - the HTML headers of `embed_admin_billing` (bVYut), `pay` (bVYuS) and `embed-pricing` (bVYlt)
  - `HTML Plan chooser (upgrade pop-up)` (bVZLX) and `HTML Plan chooser (Billing)` (bVZLZ).
- **Restoring undoes:** the fix. `/version-live` would use the sandbox in the browser again.

---

## SP-028 · Before: plan chooser (places, monthly/annual, price) in the upgrade pop-up and on Billing · Main

- **Branch:** Main (`test`). David asked for these billing fixes to be made directly in Main.
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796053880560
- **Why:** David found the SP-027 pop-up buttons hard to read. The plan size ("Your plan will cover N people") wasn't something he could change. He asked for a chooser like the pricing page.
- **What changed:**
  - **New `HTML Plan chooser (upgrade pop-up)` (bVZLX) in `Popup Assignment refused` (bVZCN, was Popup H):**
    - An Annual (save 20%) / Monthly toggle.
    - A Places stepper that starts at the number needed. It allows at least 26 and at most 1,000.
    - A price breakdown by band, using the brief's local price table, with the total and the saving.
    - A "Continue to payment" button.
    - The note "Prices exclude local taxes, which are added at checkout where they apply."
    - The visitor's currency comes from Paddle's location check, as on the pricing page.
    - The button goes to Billing with `?checkout=year|month&places=N`. The existing page-load workflows then open Paddle checkout for that number.
    - Shown only when there's no plan.
  - **Pop-up, when there's no plan:**
    - The message now reads "Assigning these people would take you to N people… you need a paid plan".
    - `Group Place limit summary` (bVZCs, was Group KZZZZ), `Button Go to Billing` (bVZDE, was Group NZZZZ) and `Button Pay monthly (replaced by plan chooser)` (bVZLB) are hidden.
    - The place-limit case for paying organisations is unchanged.
  - **New `HTML Plan chooser (Billing)` (bVZLZ) on Billing, in Group A:** the same chooser. It starts at max(people in use, the `places` parameter), and is shown when there's no plan and 1,000 or fewer people.
  - **Billing page:**
    - `Group Pay buttons (replaced by plan chooser)` (bVYyZ, was Group C) and `Text Plan size (replaced by plan chooser)` (bVZLL) are now always hidden.
    - The free-places text (bVYyV) is shortened.
  - **Renamed:**
    - `Page loaded with checkout=year: open annual checkout` (bVZLN)
    - `Page loaded with checkout=month: open monthly checkout` (bVZLS)
    - `Button Pay monthly clicked: go to Billing (unused)` (bVZLF)
    - `Text Pay monthly` (bVZLD)
- **Restoring undoes:** both choosers. The SP-027 pop-up buttons and the Billing Pay monthly/Pay annually buttons come back.

---

## SP-027 · Before: buy a plan straight from the upgrade pop-up, and buy buttons always shown on Billing · paddle-test

- **Branch:** `paddle-test` (`13psj`)
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796052283834
- **Why:** David found that with 22 people assigned, trying to assign 5 more showed the upgrade pop-up, but Billing had no way to buy. The Pay monthly and Pay annually buttons only appeared once 25 or more people were assigned.
- **What changed:**
  - **Content set page, upgrade pop-up (Popup H, bVZCN):**
    - The "Choose a plan" button is now **"Pay annually (save 20%)"** (bVZDE).
    - A new **"Pay monthly"** button (bVZLB) shows only when there's no plan.
    - Each button goes to Billing with `?checkout=year` or `?checkout=month` and `&places=<count after this assignment>`.
    - The message is reworded.
    - When the organisation is paying (the place-limit case), the button still says "Go to Billing" and opens Billing with no parameters.
  - **Billing page (bVYut):**
    - The Pay monthly and Pay annually buttons (Group C, bVYyZ) now show whenever there's no plan and 1,000 or fewer people, not only from 25 people.
    - New text (bVZLL): "Your plan will cover N people", where N is the largest of people in use, the `places` parameter and 26.
    - Under 25 people, the free-places text now points to the buttons.
    - Both checkout scripts (bVYym, bVYys) size the plan as max(people in use, `places`).
    - Two new page-load workflows (bVZLN for annual, bVZLS for monthly) open Paddle checkout straight away when the URL has `checkout=year` or `checkout=month` and there's no plan.
    - After payment, the page reloads without the parameters, so checkout doesn't reopen.
  - **Go-live pop-up (bVIAy):** the "Go to Billing" link (bVZHg) now passes `places=<count after going live>`.
- **Restoring undoes:** all of the above. The pop-up goes back to "Choose a plan", and the Billing buttons show only from 25 people.

---

## SP-027 (manager-reporting) · Before: manager reporting · manager-reporting

- **Branch:** `manager-reporting` (`53pxu`), created from Main (`test`), which matched live at the time
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796051074629
- **What changed:** nothing yet. New branch for building manager reporting, kept apart from Main and live. Taken at David's request.
- **Restoring undoes:** all manager-reporting work on this branch.

---

## SP-026 · Before: deploy Main (with paddle-test merged) to live · Main

- **Branch:** Main (`test`)
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796050261040
- **What changed:** taken after David merged `paddle-test` into Main (114 non-conflicting changes) and before he deploys Main to live. Taken at David's request.
- **Restoring undoes:** nothing yet. This is the point to return Main to if the deploy needs rolling back.

---

## SP-025 · Before: merge paddle-test into Main · paddle-test

- **Branch:** `paddle-test` (`13psj`)
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796049154107
- **What changed:** nothing yet. This is the restore point before David merges `paddle-test` into Main and deploys.
- **Restoring undoes:** nothing on `paddle-test` beyond this point.

---

## SP-024 · Before: live Paddle client-side token in Billing, pay and pricing page headers · paddle-test

- **Branch:** `paddle-test` (`13psj`)
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796048923237
- **What changed:** in the HTML headers of `embed_admin_billing` (bVYut), `pay` (bVYuS) and `embed-pricing` (bVYlt), the `LIVE_TOKEN_NEEDED` placeholder is replaced with the live client-side token "Embed web checkout". Nothing else changed, and test and branch versions still use the sandbox token.
- **Restoring undoes:** the live token. Live checkout and live local prices would stop initialising.

---

## SP-023 · Before: paid places kept until renewal, failed increases go past due, spare places on Billing · paddle-test

- **Branch:** `paddle-test` (`13psj`)
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796041872328
- **What changed:**
  - `billing_sync_org` server script (bVZEY):
    - Paid places are a ceiling until renewal. Decreases are only sent in the last 3 days before `next_billed_at`.
    - Increases are charged above the paid places, with `on_payment_failure: apply_change`.
    - `billable_people` now holds the paid places.
  - Billing overview HTML (bVZDP):
    - A "Paid for" band on the meter.
    - A "N paid places ready to use" card when paid places exceed people in use, with the renewal date.
    - "How billing works" text updated.
  - Cost previews (bVZJk, bVZJm):
    - New `data-paid` and `data-st` attributes.
    - Spare paid places are used first. The preview says the bill doesn't change when the new people fit within paid places.
- **Restoring undoes:** all of the above. The sync goes back to lowering the bill straight away, and failed increases go back to `prevent_change`.

---

## SP-022 · Before: restyle the cost preview boxes · paddle-test

- **Branch:** `paddle-test` (`13psj`)
- **Time:** 30 November 2026 (UTC)
- **Timestamp:** 1796034226870
- **What changed:**
  - Cost preview HTML on the content set page (bVZJk, class `emb-cost-a`) and in the go-live pop-up (bVZJm, class `emb-cost-l`) restyled as a card. It has a light tinted background, a primary-colour left edge and a round badge (`+k` or a tick). Below the badge sit a bold headline ("Assigning these people adds 1 billable place"), a body line with the amounts in bold, and a faint tax note.
  - Tax note shortened to "Prices exclude local taxes." at David's request. This is shorter than the brief's full wording.
  - bVZJk margins: 20 left and right, 4 top, 14 bottom.
  - The calculation is unchanged.
- **Restoring undoes:** the new styling and the shortened tax note. The plain-text preview from SP-019 comes back.

---

## SP-021 · Before: fix Paddle host (settings record instead of yes/no text) and Billing page top gap

- **Bubble name:** "SP-021 · Before: fix Paddle host (settings record instead of yes/no text) and Billing page top gap · paddle-test"
- **Numbering:** SP-020 is reserved for the Postmark admin-email session (see `postmark-admin-emails-handoff.md`), so this one is SP-021.
- **Branch:** paddle-test (`13psj`) · **Time:** 30 Nov 2026 10:06 UTC · **Timestamp:** 1796033203003
- **Bug found:** since SP-013, the global expression `paddle_api_host` returned the text "yes" instead of a host.
  - Bubble ignored the yes/no formatting properties, so every Paddle call failed ("Unable to resolve DNS for yes"). This covered the webhook's `get_notification`, the daily sync, and all calls on the Billing page.
  - On Billing it showed as the SP-018 message "Something went wrong reaching our payment provider…".
- **Changed after it:**
  - **New data type `Embed_AppConfig`** with field `paddle_host` (text).
    - Privacy: logged-in users can find it and see `paddle_host` only. Backend workflows ignore privacy.
    - **Test database:** one record, `paddle_host` = `sandbox-api.paddle.com`.
  - **`paddle_api_host` (bVZHM)** is now "Search for Embed_AppConfigs:first item's paddle_host, defaulting to api.paddle.com".
    - Test and live have separate databases, so test reads the sandbox host. Live has no record and gets `api.paddle.com`.
    - The sync script still detects live by the host being `api.paddle.com`.
  - **Billing page:** "JavascripttoBubble A" (bVZJa, checkout error) moved from the top of the page to the bottom. At the top it added a 30px gap above the side menu and main panel.
  - **Embed pricing page:** "JavascripttoBubble B" (bVZIq, local prices) also moved to the bottom, for the same reason.
- **Overlap with SP-020:** this savepoint was taken while the SP-020 work was in progress. Restoring it also undoes the SP-020 changes made after 10:06 UTC: `billing_place_limit_check` (`bVZKd`), the new step in `9. ce_apply_live_content_set_sync` (`bVZKi`) and the new step in `paddle_webhook` (`bVZKh`).
- **Restoring it undoes:** the fix. Paddle calls would fail again, and the gaps would come back. Also undoes everything in later entries.

## SP-020 · Before: admin billing emails (place limit reached, plan ended)

- **Bubble name:** "SP-020 · Before: admin billing emails (place limit reached, plan ended) · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 30 Nov 2026 (UTC) · **Timestamp:** 1796030660842
- **Changed after it:**
  - **New field:** `Organisation.billing_limit_email_sent_at` (date). It limits the place-limit email to one every 24 hours per organisation.
  - **Two new API Connector calls** in the "Postmark" collection (`bTJjY0`). Both POST to `/email/withTemplate` on stream `embed_transactional` from noreply@learnt.ai. David pasted the server token and initialised them, which sent one test email of each to his test inbox.
    - `Embed_Admin_Place_Limit_Reached` (`bVZJw`): template `embed-place-limit-reached`, model `name`, `limit`, `billing_url`.
    - `Embed_Admin_Plan_Ended` (`bVZKF`): template `embed-plan-ended`, model `name`, `pause_date`, `billing_url`.
  - **New backend workflow `billing_send_admin_email` (`bVZKM`)**, with parameters `user`, `kind` ("limit" or "ended") and `org`.
    - Runs only when the user is in the org and has an email.
    - Sends the place-limit email when `kind` is "limit", with `limit` = the org's `billing_place_limit`.
    - Sends the plan-ended email when `kind` is "ended" and `billing_plan_ended_at` is set, with `pause_date` = `billing_plan_ended_at` + 14 days, formatted like "14 December 2026".
    - `billing_url` = Website home URL + `embed_admin_billing`. It includes `/version-…` on test branches.
  - **New backend workflow `billing_place_limit_check` (`bVZKd`)**, with parameters `content_set` and `user`.
    - **Its condition copies the case where `9A` refuses someone:** the set is live, the person is active in the org and not already billable, and the org is paying with a place limit. Billable people must be at or over both the limit and 25. It also needs `billing_limit_email_sent_at` to be empty or more than 24 hours old.
    - **Actions:** set `billing_limit_email_sent_at` to now (`bVZKf`), then schedule `billing_send_admin_email` with kind "limit" for every admin in the org (`bVZKg`).
  - **`9. ce_apply_live_content_set_sync` (`bVOui0`):** new action `bVZKi`, straight after the `9A` scheduling (`bVOxR`). It schedules `billing_place_limit_check` on the same list of people. `9A` itself is unchanged.
    - **Why not inside `9A`, as the hand-off said:** `9A` refuses in its event condition, so none of its actions run when someone is refused.
  - **`paddle_webhook` (`bVYuk`):** new action `bVZKh`, just before `bVZID`. On `subscription.canceled`, it schedules `billing_send_admin_email` with kind "ended" for every admin in the org.
    - It runs only when the org has more than 25 billable people and `billing_plan_ended_at` is still empty, so a repeated cancel event doesn't send it twice.
- **Postmark (not part of the savepoint):** templates `embed-place-limit-reached` (ID 48833319) and `embed-plan-ended` (ID 48833287) were created on the `learnt.ai_embed` layout. Restoring the savepoint doesn't remove them.
- **Overlap with SP-021:** SP-021's savepoint (10:06 UTC) was taken partway through this work. The field, both API calls and `billing_send_admin_email` came before it; the other changes came after.
- **Restoring it undoes:** the new field, both API calls, both new backend workflows, the new step in `9. ce_apply_live_content_set_sync` and the new step in `paddle_webhook`.

## SP-019 · Before: cost preview when assigning people or making a set live

- **Bubble name:** "SP-019 · Before: cost preview when assigning people or making a set live · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 29 Nov 2026 17:37 UTC · **Timestamp:** 1795973867584
- **Changed after it:**
  - **Content set page (`embed_admin_content_set`):** new HTML element (bVZJk) in Group_Snapshot, under the Assign / Unassign toolbar.
    - **When it shows:** only when the organisation is paying, the set is live and some selected people aren't assigned yet.
    - **What it works out:** billable people now (n0), and after adding the selected people (n1). Both are unique users on live, unarchived sets.
    - **What it says:** "Assigning these people adds N billable places: about X when billing updates overnight, for the rest of this billing period, then Y more a month/year." This is followed by the brief's taxes line.
  - **Go-live pop-up (`embed_go_live_popup`):** the same preview (bVZJm), above the "can't go live" notice. It shows for a paying organisation when the selected set isn't live yet. n1 adds the set's assignees to the current billable people. The wording starts "Going live adds…".
  - **How the figures are worked out:**
    - Prices come from the brief's local price table for the organisation's billing currency.
    - Monthly is 25% higher and rounded to the minor unit.
    - "Now" is pro rata to `billing_period_ends_at` (approximate).
  - **Other messages:**
    - When people are already counted: "your bill doesn't change".
    - When everyone is within the free 25: "all within your 25 free places".
    - Over 1,000: points to hello@learnt.ai.
  - **Separate markers:** the two previews use different markers (`emb-cost-a` and `emb-cost-l`), so they don't read each other's figures.
- **Restoring it undoes:** both previews. Also undoes everything in later entries.

## SP-018 · Before: clear message when checkout or a Paddle step fails on Billing

- **Bubble name:** "SP-018 · Before: clear message when checkout or a Paddle step fails on Billing · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 29 Nov 2026 17:32 UTC · **Timestamp:** 1795973522479
- **Changed after it (page `embed_admin_billing`):**
  - **New event "An unhandled error occurs" (bVZJc)**, catching any workflow error. This covers the pay buttons, the invoice list and PDF, update card, cancel, keep my plan, and the portal. It replaces Bubble's default technical error pop-up. It:
    - sets `checkout_error` to "Something went wrong reaching our payment provider. Please try again in a moment. If it keeps happening, email hello@learnt.ai."
    - shows the same message in the page's alert.
  - **Paddle.js header:** on `checkout.error` (the overlay can't open), it calls `bubble_fn_checkouterr`.
    - That triggers the new "JavascripttoBubble A" (bVZJa).
    - Its event (bVZJg) shows "Checkout couldn't open. Please try again in a moment. If it keeps happening, email hello@learnt.ai." in the same two places.
  - **The existing `checkout_error` text (bVYyh)** under the pay buttons is now 12px, semibold, amber (the colour of the cancellation notice). Each pay button still clears it when pressed.
- **Restoring it undoes:** the friendly messages. Errors would go back to Bubble's default pop-up, and a failed overlay would show nothing. Also undoes everything in later entries.

## SP-017 · Before: Billing as a tab within Settings

- **Bubble name:** "SP-017 · Before: Billing as a tab within Settings · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 29 Nov 2026 17:09 UTC · **Timestamp:** 1795972142885
- **Changed after it:**
  - **Settings page (`embed_admin_settings`):** a new tab bar (Group O, bVZJA) sits under the header.
    - **General** (bVZJC) is active, filled in the primary colour.
    - **Billing** (bVZJG) is an outline tab. Clicking it opens `embed_admin_billing` (workflow bVZJK).
  - **Billing page (`embed_admin_billing`):**
    - The header (Group F, bVYwA) moved to the top of Group_Main. Before this, the SP-015 notice cards sat above it.
    - The header now reads "Settings" / "Manage how Embed works for your organization."
    - A matching tab bar (Group EZ, bVZJN) has Billing active (bVZJT). General (bVZJP) goes back to Settings (workflow bVZJX).
  - **Side menu:** unchanged. Settings is highlighted on both pages, and there is no separate Billing menu item.
- **Restoring it undoes:** both tab bars, the header text and order on Billing. The notice cards would sit above the Billing title again. Also undoes everything in later entries.

## SP-016 · Before: local prices on the Embed pricing page

- **Bubble name:** "SP-016 · Before: local prices on the Embed pricing page (Paddle location, brief's local price table) · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 29 Nov 2026 16:39 UTC · **Timestamp:** 1795970342938
- **Changed after it (page `embed-pricing`):**
  - **HTML header:** a script `embPricing` holding the brief's local price table (29 currencies, symbols as in the brief). It builds every price text on the page for the chosen number of places and billing cycle.
    - Paddle.js asks Paddle for a price preview with no address, so Paddle uses the visitor's IP address and returns their currency.
    - The page then shows that currency's figures from the brief's table. Paddle's own amounts aren't used, so only approved figures appear.
    - ARS, TRY, anything not in the table, and any failure all show GBP.
    - Sandbox (test `pri_01m8eewge0946hf2kef2evgkx8`) on `/version-…`. Live (`pri_01m8m0mfyz2cvx6zfbqqctxne5`) once the `LIVE_TOKEN_NEEDED` placeholder is replaced with the live client token. Until then, live shows GBP.
  - **New element "JavascripttoBubble B" (bVZIq):** suffix `embprice`, text value. The script sends 21 texts joined by `|`.
  - **21 texts now show item #1–21 of that value**, split by `|`:
    - hero line, Free £0, Capable headline and sentence, band explanation
    - calculator total, three band lines, saving line
    - the nine price-table cells, the examples line and the rounding note
  - **Monthly text conditionals:** they point at the same items, because the script already allows for the billing cycle. The visibility conditionals, and the "Custom price" override over 1,000, are unchanged.
  - **Run javascript** `embPricing.render(places, billing)` was added to page load, the places input, the slider event and the three billing toggles.
  - **GBP output** was checked against the old texts at 100, 251 and 300 places, both cycles. It's identical, except the 501–1,000 monthly-equivalent cell now reads "£3.00" as the table showed before.
- **Restoring it undoes:** local prices. The page goes back to GBP-only Bubble expressions. Also undoes everything in later entries.

## SP-015 · Before: payment-failed banner, plan-end pause after 14 days, restore paused people

- **Numbering clash:** a parallel session (the live catalogue hand-off) also named its savepoint SP-015, four minutes earlier (16:01 UTC). Both savepoints exist in Bubble under these names. This one is the later. Tell them apart by timestamp. The next savepoint is SP-016.
- **Bubble name:** "SP-015 · Before: payment-failed banner, plan-end pause after 14 days, restore paused people · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 29 Nov 2026 16:05 UTC · **Timestamp:** 1795968344176
- **Changed after it:**
  - **New fields:**
    - `Embed_ContentSetAssignment.billing_paused` (yes/no)
    - `Embed_ContentSetAssignment.billing_paused_at` (date)
    - `Organisation.billing_plan_ended_at` (date)
  - **New backend workflow `billing_plan_end_pause` (org), bVZHu.** It runs only if the organisation is still `canceled` and `billing_plan_ended_at` is set. It then:
    1. Keeps the 25 people assigned first. These are the active assignments on live, unarchived sets, sorted by `assigned_at`, taking each item's user, unique, items until #25.
    2. Marks everyone else's active assignments `billing_paused` = yes, with `billing_paused_at` set.
    3. Runs the existing `wf_unassign_content_set_from_user` on each of them, one second apart. Nothing is deleted.
  - **New backend workflow `billing_restore_paused` (org, admin), bVZHw:**
    1. Runs the existing `wf_assign_content_set_to_user` on every paused assignment, one second apart, with origin Manual and the original assignment mode. The usual gate applies: on a paid plan everyone comes back, on the free plan people come back up to 25.
    2. Five minutes later, it runs `billing_clear_pause`.
  - **New backend workflow `billing_clear_pause` (assignment), bVZHs:** clears `billing_paused` on a paused assignment once that person has an active assignment to the same set again.
  - **`paddle_webhook`, three new steps** after the scheduling step:
    - On `subscription.canceled`: sets `billing_plan_ended_at` (once), and schedules `billing_plan_end_pause` for 14 days after the event.
    - On `subscription.created` or `subscription.activated`: clears `billing_plan_ended_at`, so a pending pause does nothing.
  - **Billing page (`embed_admin_billing`), three new cards** at the top of Group_Main, in the admin card style:
    - **"Your last payment didn't go through"** (Group CZ): shown when the status is `past_due`. Its **Update payment card** button runs the same Paddle update-card overlay as the existing button.
    - **"Your plan has ended"** (Group BZ): shown when the plan is cancelled, the end date is set, nobody is paused yet and more than 25 people are billable. It gives the pause date, which is the end date plus 14 days.
    - **"N people are paused"** (Group Z): shown when any paused assignments exist. Its **Restore people** button schedules `billing_restore_paused` and shows "Restoring people. Refresh this page in a few minutes to see the result."
- **Restoring it undoes:** the banner, the cards, the 14-day pause and the restore, and the three new fields. Any assignments already paused would stay inactive, with no way to restore them from the page. Also undoes everything in later entries.
## SP-015 · Before: live band product IDs in the sync script

- **Bubble name:** "SP-015 · Before: live band product IDs in the sync script · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 29 Nov 2026 16:01 UTC · **Timestamp:** 1795968119702
- **Changed after it (backend workflow `billing_sync_org`, action "Server script" `bVZEY`):**
  - In `BP_LIVE`, the three `LIVE_PRODUCT_NEEDED` values became the live Paddle band product IDs, in order: `pro_01m8m0m7baxz2qxt05xh3d0bj7` (places 26 to 250), `pro_01m8m0m7nh6y2qn62x189cmbdw` (251 to 500), `pro_01m8m0m7wmas24xcm79m4q0r9e` (501 to 1,000).
  - Nothing else in the script changed.
- **Restoring it undoes:** the live IDs. In live mode the sync would again stop with `ERROR:live_products_missing` whenever it needs a new band price. Also undoes everything in later entries.

## SP-014 · Before: go-live pop-up explains when a set would go over the free 25 or place limit

- **Bubble name:** "SP-014 · Before: go-live pop-up explains when a set would go over the free 25 or place limit · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 29 Nov 2026 09:36 UTC · **Timestamp:** 1795944971424
- **Changed after it (reusable `embed_go_live_popup`):**
  - **New notice box "Group F" (bVZHW)**, placed above the Cancel / Go live buttons: a white box with a grey border and 8px corners.
    - It's shown only when the selected set isn't live yet **and** going live would put the organisation over its allowance. That means more than 25 billable people, **and** either no paid plan (or a cancelled one) or more than the place limit. This is the same rule as the backend gate on `1. wf_go_live_content_set`.
    - It holds three texts:
      - "This set can't go live yet"
      - The count after going live. Without a plan, it says the first 25 are free and a plan is needed. With a plan, it gives the place limit and says to raise it or unassign people.
      - A "Go to Billing" link, which opens `embed_admin_billing` (new workflow bVZHe).
  - **`Button_GoLive`:** new last conditional. When the notice shows, the button is faded and can't be clicked.
- **Restoring it undoes:** the notice and the faded button. A refused go-live would again do nothing with no message. Also undoes everything in later entries.

## SP-013 · Before: Paddle calls, Paddle.js and sync switch between sandbox (test) and live

- **Bubble name:** "SP-013 · Before: Paddle calls, Paddle.js and sync switch between sandbox (test) and live · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 29 Nov 2026 09:07 UTC · **Timestamp:** 1795943249851
- **Changed after it:**
  - **New global expression `paddle_api_host` (bVZHM):** "Isn't live version" formatted as text. It gives `sandbox-api.paddle.com` on test and branch versions, and `api.paddle.com` on live.
  - **All nine Paddle API Connector calls** now start `https://[paddle_host]/…`. Each has a public `paddle_host` parameter whose sample value is the sandbox host.
    - Re-initialised against the sandbox, with response fields unchanged: `get_notification`, `get_subscription_raw`, `list_transactions`, `get_invoice_pdf`, `get_update_card_transaction`, `create_portal_session`, `create_transaction`.
    - Not re-initialised: `update_subscription` and `cancel_subscription_at_period_end`. Re-initialising would change or cancel a real sandbox subscription. Their stored response fields still apply.
  - **All 12 steps that call Paddle** pass `paddle_api_host` as `paddle_host`:
    - webhook: `get_notification`
    - `billing_sync_org`: get, update and cancel
    - Billing page: two checkout buttons, portal, invoice PDF, invoice list, update card, keep my plan, cancel.
  - **Paddle.js** in the HTML headers of `embed_admin_billing` and `pay`:
    - On `/version-…` it uses the sandbox and the `test_` token.
    - On live it uses the live token. The `LIVE_TOKEN_NEEDED` placeholder means live checkout won't initialise until the real token is pasted in.
  - **`billing_sync_org` server script:**
    - New key `host` (from `paddle_api_host`).
    - It uses sandbox band products on test and `BP_LIVE` on live.
    - While the live IDs are still `LIVE_PRODUCT_NEEDED`, a live sync that needs a new price returns `ERROR:live_products_missing` and sends nothing to Paddle.
- **Restoring it undoes:** the sandbox/live switch. Everything goes back to hard-coded sandbox addresses and token. Also undoes everything in later entries.

## SP-012 · Before: webhook reads cancellations made in Paddle

- **Bubble name:** "SP-012 · Before: webhook reads cancellations made in Paddle (re-initialise get_notification) · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 29 Nov 2026 06:55 UTC · **Timestamp:** 1795935308692
- **Changed after it:**
  - **`get_notification`** was re-initialised with a real cancellation event (`ntf_01m8gpm5wmqfn3dbtf78daeb24`), so Bubble now knows `scheduled_change.action` and `scheduled_change.effective_at`.
  - **`paddle_webhook` "Make changes to Organisation":**
    - `billing_scheduled_change` now stores the action (for example "cancel").
    - New: `billing_cancel_requested` is set to yes when Paddle reports a scheduled cancellation that the daily sync didn't make. It's set to no when the cancellation is removed.
    - This covers cancellations made in the app, in the customer portal, or by Learnt.ai staff in Paddle's dashboard.
  - **`billing_sync_org`:** the step that sets `billing_auto_cancelled` to yes now runs *before* the cancel call, so the webhook never mistakes the sync's own cancellation for the customer's.
- **Restoring it undoes:** the webhook's handling of cancellations. Also everything in later entries.

## SP-011 · Before: restyling the Payments and invoices card

- **Bubble name:** "SP-011 · Before: restyling Payments and invoices card to match the Billing page · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 28 Nov 2026 19:51 UTC · **Timestamp:** 1795895503739
- **Changed after it:**
  - Text styling put back on the Payments and invoices card and the cancel pop-up. The "Body" style had overridden the colours and weights set when the elements were created.
    - Card titles are now 14px semi-bold in the primary colour, matching "Place limit" and "Add more people". Body text is 12px in the primary colour.
    - Button labels are 12px bold.
  - Invoice list:
    - Column headings DATE / INVOICE / AMOUNT, hidden when there are no invoices.
    - The date is semi-bold.
    - The invoice number is muted.
    - The amount always shows two decimal places, for example "GBP 6.00".
    - Download is a small outlined pill.
- **Restoring it undoes:** the styling only.

## SP-010 · Before: in-app billing (invoices, card, cancel)

- **Bubble name:** "SP-010 · Before: in-app billing (invoices list, update card, cancel and keep plan) · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 28 Nov 2026 10:25 UTC · **Timestamp:** 1795861514592
- **Changed after it:**
  - **API Connector, three new calls:**
    - `list_transactions` (completed, billed and past-due payments for the subscription)
    - `get_invoice_pdf` (a short-lived download link for one invoice)
    - `get_update_card_transaction` (the transaction Paddle needs to change the card).
  - **Organisation fields:**
    - `billing_cancel_requested`: the admin cancelled.
    - `billing_auto_cancelled`: the daily sync cancelled because the organisation dropped to 25 or fewer.
  - **Billing page, "Payments and invoices" card:**
    - new wording explaining that Paddle is the payment provider and reseller
    - an "Update payment card" button, which opens Paddle's card form over the page
    - a "Cancel plan" button, which opens a confirmation pop-up
    - "Keep my plan" and a notice showing the end date, while a cancellation is pending
    - an invoice list loaded when the page opens (date, invoice number, amount, Download), with a message when there are no payments yet
    - the portal button relabelled "More billing options" and restyled as a secondary button.
  - **Cancel pop-up (Popup B)**, built in the admin style. "Cancel plan" schedules the cancellation at the end of the period. "Keep my plan" (in the pop-up, and on the page while a cancellation is pending) removes it.
  - **Daily sync:**
    - It passes `billing_auto_cancelled` to the script, which leaves any cancellation it didn't make itself alone (`SKIP:cancel_requested`).
    - It sets `billing_auto_cancelled` to yes when it cancels, and back to no when it removes its own cancellation.
- **Restoring it undoes:** the in-app invoices, card update and cancellation, and the sync's cancellation safeguard. Also everything in later entries.

## SP-009 · Before: Manage billing and the upgrade pop-up

- **Bubble name:** "SP-009 · Before: Manage billing (Paddle customer portal) and upgrade pop-up at 26 people · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 28 Nov 2026 09:53 UTC · **Timestamp:** 1795859599060
- **Changed after it:**
  - **API Connector:** new call `create_portal_session`: POST /customers/{id}/portal-sessions with the subscription ID. It returns a short-lived link to Paddle's customer portal.
  - **Billing page:** a new card, "Payments and invoices", shown once the organisation has a Paddle customer ID. Its "Manage billing and invoices" button creates a portal session and opens Paddle's portal, where the admin can update their card, download invoices and receipts, see payment history or cancel.
  - **Content set page, refusal pop-up:** when the organisation isn't paying and an assignment would take it past 25, the pop-up becomes an upgrade prompt:
    - title "Add more people with a paid plan" and a rocket icon
    - a message explaining that the first 25 are free, that you pay only for people beyond 25, and that a place limit can keep spend under control
    - the box shows free places, the count after this assignment, and the paid places
    - buttons "Not now" and "Choose a plan" (which goes to Billing).

    The wording when the place limit is reached is unchanged.
- **Restoring it undoes:** the portal button, the API call, and the upgrade wording, so the plain refusal message comes back. Also everything in later entries.

## SP-008 · Before: daily Paddle sync

- **Bubble name:** "SP-008 · Before: daily Paddle sync (API calls, sync workflow, recurring event, Organisation fields) · paddle-test"
- **Branch:** paddle-test (`13psj`) · **Time:** 28 Nov 2026 09:07 UTC · **Timestamp:** 1795856870583
- **Changed after it:**
  - **API Connector** (collection "Paddle Billing (sandbox)"), three new calls, all returning raw text:
    - `get_subscription_raw`: GET /subscriptions/{id}.
    - `update_subscription`: PATCH /subscriptions/{id}; the body is a parameter.
    - `cancel_subscription_at_period_end`: POST /subscriptions/{id}/cancel with `effective_from: next_billing_period`.
  - **Organisation fields:** `billing_sync_scheduled` (yes/no), `billing_sync_result` (text), `billing_sync_checked_at` (date).
  - **Backend workflow `billing_sync_org`** (parameter: org). Steps:
    1. Fetch the subscription from Paddle.
    2. A server script compares the live billable count with what's billed and returns NONE, CANCEL, SKIP or ERROR, or an update body.
    3. If it returned an update body, send it to Paddle.
    4. If it returned CANCEL, schedule the cancellation at the end of the period.
    5. Record the result and the time on the Organisation.
  - **Recurring event `billing_daily_sync`** (on Organisation): runs `billing_sync_org` every day.
  - **`paddle_webhook`:** two new steps after "Make changes to Organisation". The first time an active subscription event arrives for an organisation, they start the daily schedule at 03:00 UTC the next day and set `billing_sync_scheduled` to yes.
  - **Billing page:** an owner-only link, "sync this organisation with Paddle now", that runs `billing_sync_org` immediately (for testing and support).
- **Outside Bubble (Paddle sandbox):** three band products were created for the sync's line items:
  - `pro_01m8gpgqy6z188ck3ppvjj4ajy` (places 26 to 250)
  - `pro_01m8gpgr11k18b98asy8pd2ey3` (places 251 to 500)
  - `pro_01m8gpgr46g9nqwaprx0avcyrq` (places 501 to 1,000)

  Restoring the savepoint doesn't remove them.
- **Restoring it undoes:** the daily sync, its schedule, the fields and the three API calls. Also everything in later entries.

## SP-007 · Before: restyling pop-up buttons and info boxes

- **Bubble name:** "Before restyling pop-up buttons and info boxes on content set and billing pages"
- **Branch:** paddle-test (`13psj`) · **Time:** 27 Nov 2026 17:18 UTC · **Timestamp:** 1795799882383
- **Changed after it:**
  - Refusal pop-up (content set page) and place-limit pop-up (Billing page): buttons restyled to match "Assign selected". The primary button is filled in the primary colour; Close has a white fill with a primary-colour border. Both have hover states and centred labels.
  - Both info boxes changed from a teal tint with an icon to a white box with a grey border and no icon.
- **Restoring it undoes:** the button and box restyle only.

## SP-006 · Before: place-limit-too-low pop-up and paid places tile

- **Bubble name:** "Before adding the place-limit-too-low pop-up and paid places tile on embed_admin_billing"
- **Branch:** paddle-test · **Time:** 27 Nov 2026 17:03 UTC · **Timestamp:** 1795798986690
- **Changed after it:**
  - Billing page: saving a place limit lower than the number of people on live content sets is refused. A pop-up ("The limit can't go that low") shows the limit entered and the current count, with Close and Go to Content sets buttons.
  - Billing overview: the "Places billed" tile became "Paid places", showing billed places minus 25 (never below 0) with "N in total, first 25 free" underneath.
- **Restoring it undoes:** the limit check, its pop-up, and the paid places tile. Also everything in SP-007.

## SP-005 · Before: restyling the Billing page and refusal pop-up

- **Bubble name:** "Before restyling the billing page and the assignment refusal pop-up to match the admin site"
- **Branch:** paddle-test · **Time:** 27 Nov 2026 16:47 UTC · **Timestamp:** 1795798023050
- **Changed after it:**
  - Billing page rebuilt as admin-style cards:
    - an HTML overview with the places in use, a meter, plan tiles and "How billing works"
    - an "Add more people" card, shown when the organisation isn't paying
    - a "Place limit" card, shown when it is paying.
  - Refusal pop-up on the content set page restyled to match the go-live pop-up: close icon, icon and heading, an info box, and Close and Go to Billing buttons.
- **Restoring it undoes:** the Billing page redesign and the pop-up restyle. Also everything in SP-006 and SP-007.

## SP-004 · Before: limit-refusal pop-up on the content set page

- **Bubble name:** "Before limit-refusal popup on embed_admin_content_set"
- **Branch:** paddle-test · **Time:** 27 Nov 2026 16:32 UTC · **Timestamp:** 1795797154882
- **Changed after it:**
  - Content set page, Assign button:
    - It now first works out how many people would be billable afterwards (page state `limit_after_count`).
    - If that's allowed, it assigns and shows "Assignments updated" as before.
    - If it's blocked, nothing is assigned, there's no alert, and the "Nobody has been assigned" pop-up appears.
- **Restoring it undoes:** the clear refusal on the page; refused assignments would show the old "updated" alert again. The backend gate stays. Also everything in SP-005 to SP-007.

## SP-003 · Before: billing consent wording and place limit

- **Bubble name:** "Before billing consent wording and place limit"
- **Branch:** paddle-test · **Time:** 27 Nov 2026 15:34 UTC · **Timestamp:** 1795793642810
- **Changed after it:**
  - The consent wording at checkout.
  - The organisation field `billing_place_limit`, plus the place limit input and Save button on the Billing page.
  - The billing gates on three workflows (`wf_assign_content_set_to_user`, `9A wf_upsert_live_content_set_assignment` and `wf_go_live_content_set`) now also block anything over the place limit. Some of the gates may have been added before this savepoint; check the conditions after restoring.
- **Restoring it undoes:** the place limit and the gates' place-limit checks. Also everything in SP-004 to SP-007.

## SP-002 · Before: switching to the Paddle overlay checkout

- **Bubble name:** "Before switching embed_admin_billing to Paddle overlay checkout"
- **Branch:** paddle-test · **Time:** 27 Nov 2026 15:13 UTC · **Timestamp:** 1795792401289
- **Changed after it:** the Pay monthly and Pay annually buttons open Paddle's overlay checkout on the page (Paddle.js in the page header) instead of going to a separate checkout page. The page reloads after payment.
- **Restoring it undoes:** the overlay checkout. Also everything in SP-003 to SP-007.

## SP-001 · Before: checkout workflows on the Billing page

- **Bubble name:** "Before checkout workflows on embed_admin_billing (Paddle self-serve checkout)"
- **Branch:** paddle-test · **Time:** 27 Nov 2026 14:46 UTC · **Timestamp:** 1795790799137
- **Changed after it:** the self-serve checkout on the Billing page:
  - a billable-count server script
  - the API call `create_transaction`
  - the Pay monthly and Pay annually workflows.
- **Restoring it undoes:** self-serve checkout and everything since.

## Before SP-001 (no savepoint)

Built on the `paddle-test` branch before the savepoint rule. These are recorded in `paddle-billing-spec.md`:

- the `pay` test page and the `embed_admin_billing` page
- the billing fields on Organisation
- the `Embed_PaddleEvent` data type
- the `paddle_webhook` backend workflow
- the Paddle Billing (sandbox) API collection with `get_notification`.
