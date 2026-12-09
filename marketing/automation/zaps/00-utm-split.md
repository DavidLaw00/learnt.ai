Purpose: A reusable block of Zapier steps that turns the four UTM tags and the "How did you hear about us?" answer into HubSpot's source fields, writing first-touch fields only if they're empty. Used by zap 02 (TidyCal booking) now, and by the Bubble `account_created` zap later.
Audience: Internal (Dave, building in Zapier)
Channel / placement: Zapier (Formatter by Zapier steps inside other zaps)
Brief sections used: Calls to action (Before launch), Use cases, Audience
Research used: none. `marketing/research/outreach-tools.md` doesn't exist yet, so every Zapier step name is `[VERIFY]`
Experiment: none (tracking backbone)
Launch timing: both
Status: draft

# Block U: split the tags into HubSpot fields

Closes tracking-plan gaps **G4** (split, upper case, only if empty) and the **audience `ALL`** part of **G13**. Rules come from `marketing/seo/tracking-plan.md` section 3c and `marketing/growth/taxonomy.md` section 5. Nothing here invents a new rule except where marked "proposed".

**Builder:** `[HUMAN: Dave, or whoever he names]`

## Why it needs so many small steps

- HubSpot's "Create or update contact" overwrites whatever it's given `[VERIFY: Zapier HubSpot action behaviour]`. To keep the first touch, every first-touch value is worked out *before* the update: "the existing value if there is one, otherwise the new one". Formatter's **Default value** does exactly that.
- HubSpot dropdowns reject values that aren't in their option list, which would stop the zap. Every code goes through a **Lookup table** first, so anything unexpected becomes blank instead of an error.
- Formatter steps may not count towards Zapier's task allowance `[VERIFY: Zapier pricing page]`.

## Inputs (from the zap that uses this block)

| Input | Zap 02 (TidyCal) | Bubble zap |
|---|---|---|
| `utm_source`, `utm_medium`, `utm_campaign`, `utm_content` | From the booking, if TidyCal keeps them (option A or B in zap 02). Otherwise blank | From the `account_created` payload |
| How-heard answer | The required booking question | none (leave blank) |
| Existing contact values | From the "Find contact" step | Same |

## Steps

All steps are **Formatter by Zapier** `[VERIFY each transform name in Zapier]`. Name each step in Zapier with its code (U1, U2 …) so the mappings below are easy to follow.

### Work out the new values

| Step | Transform | Input | Settings | Output, using example `exp-r1-03_li-out_uk` / `lnd_comp_fade_demo_a_dl` |
|---|---|---|---|---|
| U1 | Text → Uppercase | `utm_campaign` | | `EXP-R1-03_LI-OUT_UK` |
| U2 | Text → Split text | U1 | Separator `_`; segment: all, as separate fields | Item 1 `EXP-R1-03`, item 2 `LI-OUT`, item 3 `UK` |
| U3 | Text → Uppercase | `utm_content` | | `LND_COMP_FADE_DEMO_A_DL` |
| U4 | Text → Split text | U3 | Same as U2 | Item 1 `LND`, item 2 `COMP` (others unused) |
| U5 | Utilities → Lookup table | U2 item 2 | Rows: `LI-OUT`, `LI-ORG`, `LI-PAID`, `G-PAID`, `PRESS`, `PH`, `LS`, `COMM`, `EMAIL`, `WEB`, `REFERRAL`, each mapped to itself. Fallback: blank | `LI-OUT` |
| U6 | Utilities → Lookup table | How-heard answer (exact option text) | The 12 options in taxonomy section 3, each to its code. "Google" → `WEB` (no Google ads run before launch; review on 12 Jan). "Other" → `OTHER`. Fallback: blank | e.g. `PRESS` |
| U7 | Text → Default value | U5 | Default: U6 | Tag channel, else how-heard code |
| U8 | Text → Default value | U7 | Default: `WEB` | **channel_new** |
| U9 | Text → Extract pattern | U2 item 1 | Pattern `EXP-R\d+-\d{2}\|BASE` `[VERIFY: Formatter regex support]` | **experiment_new** (`EXP-R1-03`; blank if missing or malformed) |
| U10 | Utilities → Lookup table | U2 item 3 | `UK`, `US`, `ALL` to themselves. Fallback blank | **market_new** |
| U11 | Utilities → Lookup table | U4 item 1 | `CEO`, `LND`, `RISK`, `OPS`, `EMP` to themselves. `ALL` and anything else → blank | **audience_new** |
| U12 | Utilities → Lookup table | U4 item 2 | `COMP`, `HS`, `CYBER`, `SALES`, `LEAD`, `CULT` to themselves. `GEN` and anything else → blank | **usecase_new** |
| U13 | Text → Extract pattern | experiment_new | Pattern `R\d+` | `R1` |
| U14 | Text → Default value | U13 | Default: **current round**, typed in: `R1` (change to `R2` on Mon 25 Jan; see build order) | **round_new** |

Notes:
- **No experiment (gap G9):** if there are no tags, experiment_new is blank and stays blank. The dashboard reports blanks as "no experiment". This is the tracking plan's proposed rule; `growth-lead` to confirm.
- **`R0` test links** (`exp-r0-00_web_all`) pass through like real ones, giving experiment `EXP-R0-00`, channel `WEB`, round `R0`. That's how test records are spotted and deleted.

### Merge with what HubSpot already holds ("only if empty")

"Existing" means the value from the zap's **Find contact** step. If no contact was found, it's blank, so the new value wins.

| Step | Transform | Input (existing value) | Default (new value) | Writes to HubSpot |
|---|---|---|---|---|
| M1 | Default value | `embed_first_channel` | channel_new | `embed_first_channel` |
| M2 | Default value | `embed_first_experiment` | experiment_new | `embed_first_experiment` |
| M3 to M6 | Default value ×4 | `embed_utm_source`, `_medium`, `_campaign`, `_content` | raw `utm_source` … `utm_content` (lower case, as received) | the same four fields |
| M7 | Default value | experiment_new (**new first**) | existing `embed_latest_experiment` | `embed_latest_experiment` (updates when there's a new tag, never blanked) |
| M8 | Default value | `embed_audience` | audience_new | `embed_audience` |
| M9 | Default value | `embed_use_cases` | usecase_new | `embed_use_cases` |
| M10 | Default value | `embed_market` (proposed property) | market_new | `embed_market` |
| M11 | Default value | `embed_round` | round_new | `embed_round` |
| M12 | Default value | `embed_launch_timing` | typed in: `Pre-launch` (change to `Post-launch` on Tue 12 Jan) | `embed_launch_timing` |

**One simplification against the taxonomy:** the taxonomy says use cases are "added to, not replaced". Adding to a HubSpot multiple-checkbox field from Zapier risks errors from empty values `[VERIFY]`, so the zap fills use case only if empty, and further use cases are added by hand after a call. Almost every pre-launch link is `GEN`, so little is lost. `growth-lead` to accept.

## Test (run inside zap 02's test plan)

Feed Zapier's test step these dummy values and check each output:

| Case | `utm_campaign` / `utm_content` / how-heard | Expected |
|---|---|---|
| U-a | `exp-r0-00_web_all` / `all_gen_story_demo_x_co` / Product Hunt | channel `WEB`, experiment `EXP-R0-00`, market `ALL`, audience blank, use case blank, round `R0` |
| U-b | blank / blank / A news article or publication | channel `PRESS`, experiment blank, round `R1` |
| U-c | blank / blank / blank | channel `WEB`, everything else blank, round `R1` |
| U-d | `exp-r0-00_typo_uk` / `lnd_comp_fade_demo_a_dl` / Other | channel `OTHER` (bad tag falls back to the answer), experiment `EXP-R0-00`, audience `LND`, use case `COMP` |
| U-e | as U-a, but existing `embed_first_experiment` = `EXP-R0-01` | first experiment stays `EXP-R0-01`; latest experiment becomes `EXP-R0-00` |
