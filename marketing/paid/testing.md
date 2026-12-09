Purpose: The paid media testing plan: which tests run when, the one variable each changes, what stays fixed, the sample needed before deciding, and what counts as a winner.
Audience: Head of L&D; CEO, MD or senior leader; Risk, compliance or assurance lead (as test audiences); internal readers: Dave, `growth-lead`
Channel / placement: LinkedIn Sponsored Content; Google Search
Brief sections used: Messaging, Hopes and fears, Proof, Embed at a glance, Calls to action (including "Before launch"), Audience
Research used: `marketing/research/ad-platforms.md` (cost and click-through benchmarks, planning only, all `[VERIFY]`)
Experiment: EXP-R1-21, EXP-R1-22, EXP-R1-23, EXP-R1-28 (Round 1); EXP-R1-27 and new Round 2 IDs from `growth-lead`
Launch timing: post-launch (all Round 1 tests run 12 to 22 Jan 2027)
Status: ready for human

# Paid media testing plan

Rules come from `marketing/growth/experiments.md` and are restated here so the account owner doesn't need to cross-reference. Where this plan is stricter or differs, it says so and `growth-lead` decides.

## 1. Rules for every paid test

1. **One variable.** Message, audience, market, offer or creative. Everything else is held: budget, dates, objective, bid strategy, image (except where the variable is the on-image message), headline, landing page and button.
2. **Run variants at the same time,** never one after another. Launch week isn't like the week after.
3. **No test spans Tue 12 Jan.** The call to action changes that day. All Round 1 paid tests start on 12 Jan.
4. **Don't touch a running test.** No edits to ads, audiences, bids or budgets of one variant alone. Pausing is only allowed under the stop rules in `optimisation.md` (policy, brand, broken tracking, runaway spend). Any change is logged with the date, and the result is marked "confounded".
5. **Results are counts by experiment ID and variant only.** No names, companies or profiles (Rule 3a).
6. **Results are never marketing claims.**

## 2. The Round 1 design

### LinkedIn: one shared control, three one-change spokes

| Campaign | Experiment and variant | Audience | Market | Message | Changes from the control |
|---|---|---|---|---|---|
| L1 | EXP-R1-21 A (**shared control** for -21, -22, -28) | Head of L&D | UK | `COMPL` | none |
| L2 | EXP-R1-21 B ("B-alt") | Head of L&D | UK | `FADE` | message |
| L3 | EXP-R1-22 B | CEO, MD | UK | `COMPL` | audience |
| L4 | EXP-R1-28 B | Head of L&D | US | `COMPL` | market |

Equal daily budgets; same headline, button, objective, bid strategy and landing page (https://learnt.ai/signup); same image except L2's on-image line, which is part of its message.

**EXP-R1-21 variant B is "B-alt"** (`reviews/paid-pack.md`, Ruling 1): "What people learn fades without use. Embed keeps what matters fresh. Backed by science." (87 characters). A's intro is 133 characters. Both sit inside LinkedIn's 150-character display guide (`ad-platforms.md`), so both show in full and neither hides text behind "see more". Length and truncation are therefore not confounders, and the only change is the message. The registry still describes B with the Tatel & Ackerman, 2025 claim; `growth-lead` to update it (flags.md, brand-reviewer paid pack, "Test rules").

**Why a shared control.** `experiments.md` allows at most two LinkedIn tests in Round 1, in separate campaigns, to protect the budget. Two separate tests need four campaigns; this design answers three questions with the same four. **Risks, named:** (a) L1's result decides three tests, so a fluke there affects all three; (b) L1 and L2 are shown to the same audience at the same time. How LinkedIn handles two campaigns from one advertiser aimed at the same audience isn't in research, so this plan makes no assumption about it `[VERIFY: LinkedIn auction behaviour for campaigns with the same audience; market-researcher]`. **`growth-lead` to accept or reject by Fri 11 Dec.** Fallback: drop L4 and run EXP-R1-28 in Round 2.

**Market confounder (EXP-R1-28):** time zones. Both run in local working hours as far as LinkedIn allows `[VERIFY: LinkedIn scheduling options]`; US starts 13:00 UK on 12 Jan.

**Audience confounder (EXP-R1-22):** CEO audiences may cost more per click. Judge on cost per sign-up, not click-through (registry).

### Google: pinned message test

| Ad group | Experiment and variant | Pinned headline 1 / 2 and description 1 | Everything else |
|---|---|---|---|
| G1 `RISK_COMP`, UK | EXP-R1-23 A (control) | `PROOF`: "Backed by science" / "Spacing and recall research" / "Backed by spacing and recall research, linked to every source." | Identical unpinned lines, keywords, landing page (/embed-compliance), budget; rotate evenly |
| | EXP-R1-23 B | `EASE`: "About 20 minutes to set up" / "First 25 users free" / "About 20 minutes to set up. First 25 users free. Get started free." | |

If the science page doesn't link every source by Fri 18 Dec, A's pinned description becomes "Backed by science." before the test starts, never during it (`ads-google.md` section 6).

Confounder (registry): RSAs mix lines themselves. Pinning the angle lines limits that, but unpinned headlines still rotate, equally in both variants.

### Not tested in Round 1

The pre-launch demo campaign (L5), retargeting (L6), the Risk LinkedIn campaign (L7, aggressive only) and every `BASE` Google ad group run as single ads. Their numbers are a baseline for Round 2, not test results.

## 3. Sample needed before deciding

### The rule (from `experiments.md`)

| Decision | Minimum per variant | Also |
|---|---|---|
| Click-level (click-through, cost per click) | **100 clicks** | and **7 days** running |
| Conversion-level (sign-ups per £100, cost per sign-up) | **20 sign-ups** | and 7 days |
| Below either | directional only: record as a hint, not a learning, and retest | |

### What the budget can buy (standard scenario, planning only)

| Test | Spend per variant `[HUMAN: budget]` | Clicks per variant at research benchmarks `[VERIFY]` | Sign-ups per variant at the launch plan's 2–3% placeholder | Can it be called in Round 1? |
|---|---|---|---|---|
| EXP-R1-21, -22, -28 (each campaign) | about £790 | 79 to 113 (at £7 to £10 a click; median $9.16 UK, $8.99 US) | about 2 to 3 | **Click-level: just, if costs come in at the low end. Conversion-level: no.** |
| EXP-R1-23 | about £300 | 75 to 300 (at £1 to £4 a click, UK) | about 2 to 9 | **Click-level: likely. Conversion-level: no.** |

To reach 20 sign-ups per variant at a 2 to 3% sign-up rate, each variant needs roughly 670 to 1,000 clicks. On LinkedIn that's about £4,700 to £10,000 **per variant** at these click costs. No scenario in a £10,000 budget can call a LinkedIn sign-up winner in Round 1. The plan doesn't pretend otherwise:

- **Round 1 decides on clicks** (click-through, cost per click) and treats cost per sign-up as directional.
- **Round 2 continues the best-looking variant against a new challenger,** with the reserve, so sign-ups build up across rounds for the same ad.
- **Cost per team going live** and **share of sign-ups from the primary audiences** are tracked from day one, as quality guardrails. They'll take longest to mean anything.

How many impressions 100 clicks needs: at the published LinkedIn click-through of about 0.4 to 0.5% (`ad-platforms.md`, `[VERIFY]`), around 20,000 to 25,000 impressions per variant.

## 4. What counts as a winner

Proposed thresholds; all `[HUMAN: confirm]` with `growth-lead`. These are in `flags.md` (brand-reviewer paid pack, "Test rules"): the 20% relative gap, the 20% guardrail, whether to require a significance check, and click-through as the Round 1 decision measure in place of the registry's sign-ups per £100.

| Situation | Call |
|---|---|
| Minimum sample met; challenger ahead on the primary measure by **at least 20% (relative)** `[HUMAN: confirm]`; guardrails not worse by more than 20% `[HUMAN: confirm]` | **Winner: challenger.** It becomes the control next round. |
| Minimum sample met; control ahead by at least 20%, or the gap is under 20% | **Keep the control.** Ties go to the control, which is the simpler, cheaper choice. |
| Minimum sample met; gap at least 20%, but a guardrail is worse by more than 20% | **No winner.** Record the trade-off; `growth-lead` decides. |
| Minimum sample not met | **Directional.** Log the hint; carry both into the next round, or retest. |
| Stop rule triggered (`optimisation.md`) | **Stopped.** Not a result. |

A 20% gap at these sample sizes can still be chance. For a firmer read, `growth-lead` may run a standard two-proportion significance check (for example at 90% confidence) on click-through or sign-up rate before calling it `[HUMAN: confirm whether to require this]`.

### Primary measure and guardrails by test

| Test | Primary (Round 1 decision) | Primary (registry, needs 20 sign-ups) | Guardrails |
|---|---|---|---|
| EXP-R1-21 message | Click-through | Sign-ups per £100 | Sign-up rate (sign-ups per 100 visits); negative comments (count) |
| EXP-R1-22 audience | Cost per click, then sign-ups per £100 (directional) | Sign-ups per £100 | Teams going live per sign-up; share of sign-ups matching the audience (HubSpot job title) |
| EXP-R1-28 market | Cost per click and sign-up rate | Sign-ups per £100 | Bounce rate; sign-up rate (landing-page fit, since prices show in pounds) |
| EXP-R1-23 message | Click-through | Sign-ups per £100 | Irrelevant search terms (count); sign-up rate |

**For decisions, use the furthest funnel stage with enough numbers** (`funnel.md`). A variant that wins clicks but loses sign-ups has lost.

## 5. Test calendar

| Round | Window | Tests | Notes |
|---|---|---|---|
| Round 1, pre-launch | Tue 5 to Mon 11 Jan | none (L5 demo ad is `BASE`) | Only if Dave approves L5 |
| **Round 1, launch** | **Tue 12 to Fri 22 Jan** | **EXP-R1-21, -22, -28 (LinkedIn); EXP-R1-23 (Google)** | Mid-round check Mon 18 Jan (no decisions before 7 days, except stop rules) |
| Round 1 review | Mon 25 Jan | Calls per section 4; learnings to `marketing/growth/learnings.md` (by `growth-lead`) | |
| Round 2 | Mon 25 Jan to Fri 5 Feb `[HUMAN: confirm window]` | Candidates, one per campaign, in order of priority: (1) the Round 1 leader vs L&D `FEAR-AI` (L-C); (2) EXP-R1-27, Get started free vs See the science (L-D copy); (3) CEO hopes and fears, C-A vs C-B; (4) Risk K-1 vs K-2; (5) Google: carry the EXP-R1-23 leader and test a use-case ad group's angle; (6) retargeting R-A vs R-B; (7) creative: image vs video (asset LI-5) | IDs from `growth-lead`. Budget from the reserve, if Dave releases it. |

## 6. Hand-off

At Round 1 close, the account owner exports **counts only** by ad name (which carries the experiment ID and variant) in the `funnel.md` format to `marketing/growth/data/R1-wk{n}.csv`. `growth-lead` records results in `experiments.md` and learnings in `learnings.md`; this file is updated with the next round's tests.
