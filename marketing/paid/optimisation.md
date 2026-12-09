Purpose: The weekly optimisation rulebook for Embed's paid campaigns: the numbers to watch, daily launch-week checks, and clear if-then rules for pausing ads and keywords, moving budget, and stopping spend, with thresholds for Dave to confirm.
Audience: internal (the ad account owner `[HUMAN]`, Dave, `growth-lead`). Campaigns target the brief's CEO, Head of L&D, Risk and Operations rows.
Channel / placement: LinkedIn Campaign Manager; Google Ads
Brief sections used: Pricing (worked examples, for judging cost per team), Calls to action, Guardrails
Research used: `marketing/research/ad-platforms.md` (benchmarks for planning only, `[VERIFY]`)
Experiment: applies to EXP-R1-21, -22, -23, -28 and all `BASE` paid placements
Launch timing: post-launch (from Tue 12 Jan 2027), plus the pre-launch campaign if it runs
Status: ready for human

# Optimisation rulebook

**Who applies it:** the ad account owner `[HUMAN: name the role that applies these rules once ads are live; flags.md, brand-reviewer paid pack]`, every Monday (weekly rules) and every weekday morning in launch week (daily checks). **Who approves changes:** Dave approves any budget move between campaigns and any new ad (`optimisation` doesn't bypass the daily review). The team drafts the weekly note; a human makes every change in the tools.

**Every threshold below is a proposal marked `[HUMAN: confirm]`.** Dave confirms them by Fri 8 Jan. They're recalibrated after Round 1 with real numbers. The launch plan's cost-per-sign-up ceiling to test against is **£100 to £200** (`launch-plan.md`, section 1); this rulebook uses **£150** as the working figure until Dave confirms one.

---

## 1. The numbers to watch

| Number | How it's worked out | Where from | Why it matters |
|---|---|---|---|
| **Cost per sign-up** | spend ÷ `account_created` | Platform conversions (daily); HubSpot by first-touch experiment (weekly, the number of record) | The main number |
| **Sign-up rate** | sign-ups ÷ visits × 100 | Analytics visits by `utm_content`; HubSpot sign-ups | Is the ad bringing the right people to the page? |
| **Click-through rate (CTR)** | clicks ÷ impressions | Platform | Did the message earn attention? Round 1's main test measure |
| **Cost per click (CPC)** | spend ÷ clicks | Platform | Compare with research ranges: LinkedIn about £7 to £10; Google UK £1 to £4 (`[VERIFY]`) |
| **Cost per team going live** | spend ÷ `went_live` | HubSpot by first-touch experiment | The quality number. A team of 100 on annual payment is £3,600 a year (brief, Pricing), so a team going live is worth far more than a click. |
| **Share of sign-ups from the primary audiences** | sign-ups whose job title matches the brief's audience rows ÷ all sign-ups | HubSpot (job title), checked by hand, counts only | Launch plan target at least 50% `[HUMAN: confirm]` |
| **Cost per demo booked** (secondary) | spend ÷ `demo_booked` | TidyCal, HubSpot | Pre-launch main action; after launch, secondary |
| **Frequency** (LinkedIn) | average times each person saw the ad | Campaign Manager `[VERIFY: where LinkedIn reports frequency; market-researcher, flags.md]` | Fatigue |
| **Search terms** (Google) | what people actually typed | Google Ads search terms report, counts only | Wasted spend and new negatives |
| **Spend vs plan** | spend to date ÷ planned spend to date | Platform | Pacing |

Read in this order: spend vs plan, then tracking health, then quality (live, primary share), then cost per sign-up, then CTR and CPC. **Use the furthest funnel stage with enough numbers** (`funnel.md`).

---

## 2. Daily checks in launch week (Tue 12 to Fri 15 Jan), 10 minutes each morning

| # | Check | If | Then |
|---|---|---|---|
| D1 | Every campaign is serving | A campaign shows no impressions by 12:00 on its first day | Check ad review status and audience size; swap in backup ad A0 if rejected (`ads-linkedin.md`) |
| D2 | Tracking works | Clicks recorded but **no visits** with that campaign's UTMs in analytics, or sign-ups in HubSpot arrive with no experiment ID for a whole day | **Pause the affected campaigns** until fixed (launch plan: no ads live without tracking). Tell `seo-conversion-specialist`. |
| D3 | Spend pace | Yesterday's spend on any line is more than 1.5× its planned daily amount `[HUMAN: confirm]` | Check for a fault (Google may spend up to 2× daily, `ad-platforms.md`); lower the daily cap if it repeats |
| D4 | Search terms (Google) | Any search term clearly outside the audience (students, jobs, courses, "embed code") | Add it to the negative list (`keywords.md`) the same day. Negatives may be added during a test. |
| D5 | Comments on LinkedIn ads | Any question or criticism | The team drafts a reply from the brief within one working day; a human posts it. Hide only spam or abuse. Never delete fair criticism. Count comments by sentiment (positive, neutral, negative) for the test guardrail. |
| D6 | Copy problem | Anyone spots a line that breaks the brief, the CAP Code or a platform rule | **Pause that ad at once**, tell `brand-reviewer`, log it |

No other changes in the first 7 days. Launch day mixes press, Product Hunt and posts, so early numbers mislead (`funnel.md`).

---

## 3. Weekly rules (every Monday, from Mon 18 Jan)

### 3a. When to pause an ad, keyword or campaign

| Rule | Applies to | Condition `[HUMAN: confirm every threshold]` | Action |
|---|---|---|---|
| P1 Zero sign-ups, high spend | Any `BASE` ad group or campaign | Spend at least **2× the working cost-per-sign-up figure (£300)** with **0 sign-ups** and at least 7 days running | Pause. Note it as a learning. |
| P2 Zero sign-ups, test variant | A variant in EXP-R1-21, -22, -23 or -28 | Spend at least **3× the working figure (£450)** with **0 sign-ups** while the other variant has at least 3 sign-ups | Stop the test early and mark it "stopped", not "won". Move the budget per 3b. |
| P3 Keyword waste | A Google keyword | Spend at least **£50** with **0 sign-ups** and CTR under **2%** after 7 days | Pause the keyword. (EXP-R1-23 keywords: wait for the test to end unless P2 applies.) |
| P4 Informational leash | A Google keyword with intent I (`keywords.md`) | Spend at least **£30** with 0 sign-ups | Pause the keyword |
| P5 Low attention | A LinkedIn ad not in a test | CTR below **0.3%** after at least **10,000 impressions** (published medians are about 0.4 to 0.5%, `[VERIFY]`) | Pause and ask `creative-director` and the team for a new variant from the brief |
| P6 Fatigue | Any LinkedIn ad | Frequency above **4** in 7 days `[VERIFY: LinkedIn frequency reporting; market-researcher, flags.md]`, and CTR down by a third from its first week | Refresh (new image or approved line) at the next round, or widen the audience |
| P7 Wrong people | Any campaign | Share of sign-ups from the primary audiences under **30%** with at least 10 sign-ups | Check targeting (titles, size, exclusions); tighten before adding budget |
| P8 Policy or brand | Any ad | Rejected, or flagged by `brand-reviewer` or Dave | Pause at once; replace only with a reviewed, approved ad |

### 3b. When to move budget between campaigns

| Rule | Condition `[HUMAN: confirm]` | Action |
|---|---|---|
| B1 Weekly only | | Budget moves happen on Mondays only, and only with Dave's approval in the daily review |
| B2 Small steps | | Move no more than **25%** of a campaign's remaining budget in one week |
| B3 Protect tests | A test is running and no stop rule applies | **Don't move budget between its variants.** Equal budgets are part of the test. |
| B4 Protect the shared control | L1 (EXP-R1-21 A) | L1 keeps its budget until all three of its tests (-21, -22, -28) are decided or stopped |
| B5 Where freed money goes | A campaign is paused or a test stopped | First to the campaign with the lowest cost per sign-up that has at least 5 sign-ups; if none has 5, to the one with the lowest cost per click among those meeting the primary-audience share. Otherwise hold it for Round 2. |
| B6 Channel shift | After 7 days, one channel's cost per sign-up is under half the other's, each with at least 5 sign-ups | Propose to Dave a shift of up to 25% of the remaining budget between LinkedIn and Google |
| B7 Market shift | After 7 days, US cost per sign-up is more than **2×** the UK's, each with at least 5 sign-ups | Propose shifting US Google budget to UK. Keep L4 until EXP-R1-28 ends. |
| B8 Half-budget rule | By Mon 18 Jan | No line has spent more than half its budget (`launch-plan.md`). If one has, lower its daily cap. |
| B9 Reserve | Round 1 review, Mon 25 Jan | The reserve is released only by Dave, only for Round 2 tests with a clear hypothesis in `testing.md` |

### 3c. When to scale

| Rule | Condition `[HUMAN: confirm]` | Action |
|---|---|---|
| S1 | A campaign's cost per sign-up is under the working figure (£150), with at least 10 sign-ups, and the primary-audience share is at least 50% | Propose to Dave a budget increase of up to 25% from the reserve or from rule B5 |
| S2 | A campaign's cost per team going live is under `[HUMAN: confirm, for example 3× the cost-per-sign-up figure]` with at least 3 teams live | Same as S1. This outranks cost per sign-up when both exist. |

---

## 4. Stop all spend

Pause every paid campaign if any of these happens, then tell Dave the same day:

- Sign-up at https://learnt.ai/signup is broken or closed.
- Tracking fails across all campaigns (rule D2 everywhere).
- A public claim in an ad is found to break the brief or the CAP Code.
- Dave asks.

---

## 5. The weekly note (drafted by the team for the daily review; counts only)

```
Week: [Mon]–[Sun]
| Experiment | Variant | Campaign | Spend | Impr. | Clicks | CTR | CPC | Visits | Sign-ups | Sign-up rate | Cost per sign-up | Live | Primary share | Status |
Rules triggered: [rule ID, campaign, action proposed]
Budget moves proposed (for Dave): [from, to, amount, rule]
New negatives added: [count, list in keywords.md]
Comments: [positive / neutral / negative counts]
```

No names, companies, job titles of individuals or free-text answers (Rule 3a). Data goes to `marketing/growth/data/` in the `funnel.md` format.
