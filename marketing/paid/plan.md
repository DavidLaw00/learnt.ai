Purpose: Campaign architecture for Embed's paid media (LinkedIn Ads, Google Search, LinkedIn retargeting): channels and roles, campaigns, audiences and landing pages, funnel stages, budget split by scenario, UK/US split, pre-launch vs launch, and launch sequencing.
Audience: CEO, MD or senior leader (primary); Head of L&D (primary); Risk, compliance or assurance lead; Operations leader (brief's audience table)
Channel / placement: LinkedIn Sponsored Content (single image), LinkedIn website retargeting, Google Search (responsive search ads)
Brief sections used: Audience, Use cases, Hopes and fears, Embed at a glance, Pricing (approved lines only), Messaging, Calls to action (including "Before launch"), Key links, Proof, Guardrails, Open questions (to avoid)
Research used: `marketing/research/ad-platforms.md`, `keywords.md`, `calendar.md` (all checked 2026-12-05)
Experiment: EXP-R1-21 (message), EXP-R1-22 (audience), EXP-R1-23 (message), EXP-R1-28 (market); `BASE` for always-on placements. EXP-R1-27 held for Round 2.
Launch timing: both (optional pre-launch demo campaign 5 to 11 Jan; everything else from Tue 12 Jan 2027)
Status: ready for human

# Paid media plan

Owner: `paid-media-manager`. Written Sunday 6 December 2026. Copy: `ads-linkedin.md`, `ads-google.md`. Keywords: `keywords.md`. Tests: `testing.md`. Weekly rules: `optimisation.md`. Tracking requests: `tracking-needs.md`.

**This team plans and writes. A human creates the ad accounts, builds campaigns, sets budgets, installs tags and switches anything on** (CLAUDE.md, Rule 3). Every amount below is the strategist's proposal and stays `[HUMAN: budget]` until Dave picks a scenario. No experiment runs until Dave approves it (`experiments.md`: all are `idea`).

---

## 1. The short version

- **Recommended: the standard scenario.** £6,250 of the £10,000 on paid media `[HUMAN: budget]`: LinkedIn 56%, Google Search 32%, LinkedIn retargeting 12%. By market: UK 67.4%, US 20.6%, retargeting (UK and US together) 12%. On LinkedIn, 75/25 UK/US across the four hub campaigns, 77.5/22.5 with the pre-launch campaign (section 6).
- **One LinkedIn test design, three answers.** A single control campaign (heads of L&D, UK, `COMPL` angle) is shared by three one-change campaigns: a different message (EXP-R1-21), a different audience (EXP-R1-22, CEOs) and a different market (EXP-R1-28, US). Four campaigns answer three questions. This needs `growth-lead` to accept a shared control (section 4).
- **Google tests one thing:** `PROOF` vs `EASE` headlines for compliance searches (EXP-R1-23). Other use-case ad groups run as `BASE` to learn search terms.
- **Everything is built paused before the break, and a human switches each campaign on by hand on Tue 12 Jan,** after a test sign-up on the live route. That includes brand search. The optional pre-launch demo campaign (5 to 11 Jan) is Dave's call.
- **Be honest about sample size.** At published click costs, each LinkedIn campaign buys roughly 80 to 110 clicks in Round 1. That is enough for click-level reads, not for calling winners on sign-ups. Round 1 gives directional results. The reserve pays to confirm them in Round 2.

---

## 2. Channels and the role of each

| Channel | Role | Funnel stage | Audiences | Why |
|---|---|---|---|---|
| **LinkedIn Sponsored Content** (single image) | Reach the brief's buyers by role, seniority and company size. Test message, audience and market. | Awareness and consideration | Head of L&D, CEO (Round 1); Risk, Operations (Round 2, or aggressive scenario) | Targets job function, seniority, title, company size and industry (`ad-platforms.md`). Published median cost per click is about $9 in the UK and US `[VERIFY]`. |
| **Google Search** (responsive search ads) | Catch people already searching for the problem or a use case | Consideration and conversion | Risk and compliance, Head of L&D, Operations (inferred from the query, not targeted) | Cheaper per click in published averages (UK B2B about £2.64 `[VERIFY]`), but nobody knows yet whether people search for this problem: there are no volumes (`keywords.md`). |
| **Google Search, brand** | Catch people who heard about Embed from press, Product Hunt or posts and search the name | Conversion | All | Launch day sends people to search. A small ad stops them landing somewhere else. "Embed" alone is a generic web term, so only "Learnt.ai" terms are bid on (`keywords.md`). |
| **LinkedIn retargeting** (website visitors) | Remind visitors who didn't sign up | Conversion | All visitors to Embed pages | Needs the LinkedIn site tag and a consent decision (G11 in `tracking-plan.md`). The minimum audience size is unconfirmed `[VERIFY]`. |
| **Optional: LinkedIn pre-launch demo campaign** | Book demos, 5 to 11 Jan only, following the brief's "Before launch" note | Conversion (demo) | Head of L&D, UK | Only if Dave approves it (`flags.md`, Budget) and the demo-booking tracking test has passed. |

**Not used in Round 1:**
- **LinkedIn Lead Gen Forms.** `automation-architect` has no Zapier route from LinkedIn forms to HubSpot or TidyCal (none in `marketing/automation/`) `[VERIFY: automation-architect to confirm whether a Zapier route from LinkedIn Lead Gen Forms to HubSpot and TidyCal exists]`. The main action is self-serve sign-up, and lead forms collect personal data that someone then has to handle. Reconsider in Round 2 only if a route exists.
- **Video, document, message and Thought Leader ads.** Specs are incomplete in research. Video and document ads are candidates for Round 2 (assets LI-5 and LI-7).
- **Google Demand Gen and Display.** Not in the plan (assets G-2 and G-3 "not planned").
- **Competitor brand terms.** None, in keywords or targeting. This is Dave's decision (`flags.md`, Budget: "Should the ads bid on or target competitor brand names? The default is no.").

---

## 3. Audiences and targeting (proposal, `[HUMAN: confirm]`)

Target size and sectors are an open question in the brief. This is the strategist's proposed focus (`launch-plan.md`, section 5) and is used **only for targeting**. No ad names a size or sector.

### Built in layers, so the focus is easy to change

Each LinkedIn audience is a role layer plus a focus layer. Save them as separate audience templates in Campaign Manager `[VERIFY: saved audience templates in Campaign Manager]` so the focus can change in one place without touching roles or ads.

| Layer | Name in Campaign Manager | Contents (proposal) | Change it when |
|---|---|---|---|
| Role: Head of L&D | `ROLE_LND` | Job titles: Head of Learning and Development, Learning and Development Manager, L&D Director, Head of Learning, Head of Talent Development, Head of People Development. Or Human Resources job function with Director, VP or CXO seniority (`ad-platforms.md`). | Audience too narrow: switch from titles to function plus seniority |
| Role: CEO, MD or senior leader | `ROLE_CEO` | Seniority: CXO, Owner. Job titles: Chief Executive Officer, Managing Director. | |
| Role: Risk, compliance or assurance | `ROLE_RISK` | Job titles: Head of Compliance, Compliance Manager, Compliance Director, Head of Risk, Risk Director, Head of Assurance, Quality Assurance Manager | Round 2 or aggressive scenario |
| Role: Operations leader | `ROLE_OPS` | Job titles: Operations Director, Head of Operations, Chief Operating Officer, Health and Safety Manager, Head of Health and Safety | Round 2 |
| Focus: size | `FOCUS_SIZE` | Company size roughly 100 to 1,000 employees: LinkedIn's bands nearest that range, for example 201–500 and 501–1,000, plus 51–200 if the audience is too small `[VERIFY: band names in Campaign Manager]` | Dave confirms or changes the focus |
| Focus: sector | `FOCUS_SECTOR` | Energy and utilities, financial services, construction, manufacturing, healthcare workforce `[VERIFY: LinkedIn industry names]` | Added **only if** the audience stays at 50,000+ members (`ad-platforms.md`, `[VERIFY: current minimum]`). Otherwise left off in Round 1. |
| Market | `GEO_UK`, `GEO_US` | Location: United Kingdom; United States. Separate campaigns per market. | |
| Exclusions | `EXCL` | Seniority: Unpaid, Training (entry level) `[VERIFY: names]`. Learnt.ai's own company. Existing customers of Create, if a human uploads a list in Campaign Manager (never stored in this repository; brief: Create customers aren't targeted) `[HUMAN: decide; upload in the tool only]`. | |

Settings for every LinkedIn campaign in a test: LinkedIn Audience Network **off**, audience expansion **off**, the same objective and bid strategy across the four hub campaigns `[VERIFY: setting names, and whether "website visits" or "website conversions" is available before the conversion tag has data]`.

**Audience-size check, before building.** The account owner checks each combination's estimated size in Campaign Manager. If a role plus `FOCUS_SIZE` falls below the minimum, widen in this order: add 51–200 employees; switch titles to function plus seniority; drop `FOCUS_SIZE`. Record what was used in the build sheet, because it changes what EXP-R1-22 compares.

**Google** can't target these roles directly (`ad-platforms.md`). The search query does the targeting; negatives keep out students, job seekers and course buyers (`keywords.md`). Location: UK and US campaigns kept separate, targeting people in the location `[VERIFY: location option names]`. Language: English. Search network only: no Display and no search partners.

---

## 4. Campaigns, ad groups and landing pages

Names follow `marketing/growth/taxonomy.md` section 4 exactly. Every link carries UTM tags from the taxonomy; full links are in `ads-linkedin.md` and `ads-google.md`. Landing pages come only from the brief's Key links and Use cases tables.

### LinkedIn (campaign group `R1_LI-PAID_UK`, `R1_LI-PAID_US`, `R1_LI-PAID_ALL`)

| # | Campaign (taxonomy name) | Audience | What it changes from the control | Angle and stage | Landing page | Timing | Runs in |
|---|---|---|---|---|---|---|---|
| L1 | `EXP-R1-21_LI-PAID_UK_LND_GEN_COMPL_SIGNUP` (**shared control, variant A**) | `ROLE_LND` + `FOCUS_SIZE` + `GEO_UK` | none: this is the control | `COMPL`, consideration | https://learnt.ai/signup | 12 to 22 Jan | All three scenarios |
| L2 | `EXP-R1-21_LI-PAID_UK_LND_GEN_FADE_SIGNUP` (B) | same as L1 | message | `FADE` ("B-alt": fades without use, "Backed by science."), awareness | https://learnt.ai/signup | 12 to 22 Jan | All three |
| L3 | `EXP-R1-22_LI-PAID_UK_CEO_GEN_COMPL_SIGNUP` (B) | `ROLE_CEO` + `FOCUS_SIZE` + `GEO_UK` | audience (role) | `COMPL`, consideration | https://learnt.ai/signup | 12 to 22 Jan | Standard, aggressive |
| L4 | `EXP-R1-28_LI-PAID_US_LND_GEN_COMPL_SIGNUP` (B) | `ROLE_LND` + `FOCUS_SIZE` + `GEO_US` | market | `COMPL`, consideration | https://learnt.ai/signup | 12 to 22 Jan, US working hours | Standard, aggressive |
| L5 | `BASE_LI-PAID_UK_LND_GEN_COMPL_DEMO` | `ROLE_LND` + `FOCUS_SIZE` + `GEO_UK` | n/a, not a test | `COMPL`, conversion (demo) | https://app.learnt.ai/book-a-demo | **Pre-launch:** Tue 5 to Mon 11 Jan only | Standard, aggressive, if Dave approves |
| L6 | `BASE_LI-PAID_ALL_ALL_GEN_EASE_SIGNUP` (retargeting) | Visitors to Embed pages in the last 30 days, excluding people who reached the sign-up confirmation page `[VERIFY: retargeting audience minimum; depends on G8 and G11]` | n/a | `EASE`, conversion | https://learnt.ai/signup | From 12 Jan, once the audience is big enough | All three |
| L7 | `BASE_LI-PAID_UK_RISK_COMP_COMPL_SIGNUP` | `ROLE_RISK` + `FOCUS_SIZE` + `GEO_UK` | n/a | `COMPL`, consideration | https://learnt.ai/embed-compliance | 12 to 22 Jan | Aggressive only (otherwise Round 2) |
| R2 | CEO hopes-and-fears test, L&D `FEAR-AI` and `PROOF`, Operations | see `ads-linkedin.md` section 5 | | | | Round 2 | Copy drafted now; IDs from `growth-lead` |

**The shared control (L1) needs `growth-lead`'s agreement.** `experiments.md` asks for at most two LinkedIn tests in Round 1, in separate campaigns. This design runs three tests with four campaigns, the same number two separate tests would need. L1 is the control for EXP-R1-21, -22 and -28. Each other campaign changes exactly one thing from L1, with the same ad, budget, dates, objective and landing page. Results for the shared control are reported under EXP-R1-21, variant A. **Fallback if `growth-lead` declines:** drop L4 (no US LinkedIn in Round 1), keep L1 to L3, and record L3 as compared with L1.

**The pre-launch campaign (L5)** must not announce a launch, a date, "coming soon", "free" or any price. The brief's "Before launch" note allows pre-launch ads with Book a demo as the main action. CLAUDE.md's "no public announcement before L" is met because the ad invites a demo and announces nothing. `[HUMAN: Dave to confirm that reading]`.

### Google Search

| # | Campaign | Ad group (`AUD_UC`) | Theme | Landing page | Experiment | Stage | Runs in |
|---|---|---|---|---|---|---|---|
| G1 | `EXP-R1-23_G-PAID_UK` | `RISK_COMP` | Compliance evidence, competence assurance | https://learnt.ai/embed-compliance | EXP-R1-23, A `PROOF` vs B `EASE` | Consideration | All three |
| G2 | `BASE_G-PAID_UK` | `LND_GEN` | Reinforcement, capability assessment, completion vs capability | https://learnt.ai/embed-how-it-works | BASE | Consideration | All three |
| G3 | `BASE_G-PAID_UK` | `OPS_HS` | Health and safety refreshers, safety know-how | https://learnt.ai/embed-health-and-safety | BASE | Consideration | All three |
| G4 | `BASE_G-PAID_UK` | `RISK_CYBER` | Cyber awareness beyond the annual course | https://learnt.ai/embed-cyber-security | BASE | Consideration | Standard, aggressive |
| G5 | `BASE_G-PAID_UK` | `ALL_GEN` | Brand: Learnt.ai | https://learnt.ai/ | BASE | Conversion | All three |
| G6 | `BASE_G-PAID_UK` | `OPS_SALES` | Product knowledge, sales reinforcement | https://learnt.ai/embed-sales | BASE | Consideration | Aggressive (otherwise Round 2) |
| G7 | `BASE_G-PAID_UK` | `LND_LEAD` | Making leadership training stick | https://learnt.ai/embed-leadership | BASE | Consideration | Round 2 |
| G8 | `BASE_G-PAID_UK` | `CEO_CULT` | Embedding company values | https://learnt.ai/embed-culture-and-values | BASE | Awareness | Round 2 |
| G9 | `BASE_G-PAID_US` | `RISK_COMP` | As G1, plus US spellings ("competency") as keywords only | https://learnt.ai/embed-compliance | BASE (uses G1's control copy) | Consideration | Standard, aggressive |
| G10 | `BASE_G-PAID_US` | `LND_GEN` | As G2 | https://learnt.ai/embed-how-it-works | BASE | Consideration | Standard, aggressive |

Why use-case pages and not /signup for search: searchers asked a question about a topic, and the use-case page answers it, with Get started free on the page. LinkedIn ads send people straight to https://learnt.ai/signup, as `experiments.md` fixes for EXP-R1-21, -22 and -28. Whether a science-first route works better (EXP-R1-27) is a Round 2 test.

### Use cases covered

| Use case (brief) | Page | Round 1 | Round 2 |
|---|---|---|---|
| Compliance | /embed-compliance | Google G1 (test), G9 (US); LinkedIn L7 if aggressive | LinkedIn Risk |
| Health and safety | /embed-health-and-safety | Google G3 | LinkedIn Operations |
| Cyber security | /embed-cyber-security | Google G4 | |
| Sales and product | /embed-sales | Google G6 if aggressive | Google G6 |
| Leadership | /embed-leadership | none | Google G7 |
| Culture and values | /embed-culture-and-values | none | Google G8 |
| General (no single use case) | /signup, /embed-how-it-works, home | LinkedIn L1 to L6, Google G2, G5, G10 | |

---

## 5. Funnel stages and messages

Each ad uses one approved line from the brief and one claim at most (`launch-plan.md` message house: ads use the umbrella and one pillar, no vision lines).

| Stage | What the ad says | Brief lines | Where it runs |
|---|---|---|---|
| **Awareness:** the problem and the science | Knowing fades; you can't see capability until it goes wrong; the AI question answered with hope | "What people learn fades without use." (The problem) with "Backed by science." (L2); Roediger & Karpicke, 2006, word for word with source (Round 2); Tatel & Ackerman, 2025 only in formats where the whole claim and its source show without a "see more" fold; Hopes and fears lines ("You know what your AI can do. Do you know what your people can do?"), always followed by the hope and an action | L2; Round 2 CEO and L&D `FEAR-AI` and `PROOF` ads; G8 |
| **Consideration:** how it works, 20 minutes, 3 minutes a week | Completion isn't capability; see what stuck; built from what you have; about 20 minutes; no more than 3 minutes a week | "Your LMS records that training happened. Embed shows whether it stuck."; "Competent, not just trained."; "Up and running in about 20 minutes."; "No more than 3 minutes a week."; use-case angles | L1, L3, L4, L7; Google G1 to G4, G6, G7, G9, G10 |
| **Conversion:** 25 free users, pricing | First 25 users free; self-serve; Get started free | "First 25 users free."; "About 20 minutes to set up."; "Get started free." | L6 retargeting; G5 brand; L5 pre-launch (Book a demo) |

**No prices in Round 1 ads.** The brand reviewer has flagged VAT as a go-live gate for any public price (`flags.md`). Monthly payment and the free 25 are open questions, and US audiences shouldn't see pounds as their price. So ads use "First 25 users free" only. Pricing reaches people on https://learnt.ai/pricing, which is Dave's approved page. "From £4 per learner a month, paid annually." can be tested in UK retargeting in Round 2, once VAT is answered in the brief.

**Fear rule.** Every ad that opens with a fear line goes straight on to the hope and an action, and ends on the action. No AI statistics, no job-loss lines (brief, Hopes and fears).

---

## 6. Budget split by scenario

The strategist's three scenarios (`launch-plan.md`, section 8). Paid media covers LinkedIn, Google and retargeting. PR tools, creative production and the reserve are the strategist's lines and aren't split here. **All amounts are `[HUMAN: budget]`.** Percentages are of the paid-media line in each scenario.

| Scenario | Paid media (strategist) | Share of £10,000 | Reserve for Round 2 (strategist) |
|---|---|---|---|
| Lean | £4,000 | 40% | £5,000 |
| **Standard (recommended)** | **£6,250** | **62.5%** | **£1,750** |
| Aggressive | £8,000 | 80% | £0 |

### By campaign (percent of paid media, with the pound amount it stands for)

Pounds are shown so every column can be checked against `launch-plan.md` section 8. All pound amounts are `[HUMAN: budget]`.

| Line | Lean (£4,000) | **Standard (£6,250)** | Aggressive (£8,000) |
|---|---|---|---|
| L5 LinkedIn pre-launch demo, UK (if Dave approves) | 0% (£0) | **5.6% (£350)** | 5.625% (£450) |
| L1 EXP-R1-21 A, shared control, UK L&D | 25% (£1,000) | **12.6% (£787.50)** | 10% (£800) |
| L2 EXP-R1-21 B, UK L&D, `FADE` | 25% (£1,000) | **12.6% (£787.50)** | 10% (£800) |
| L3 EXP-R1-22 B, UK CEO | 0% (£0) | **12.6% (£787.50)** | 10% (£800) |
| L4 EXP-R1-28 B, US L&D | 0% (£0) | **12.6% (£787.50)** | 10% (£800) |
| L7 LinkedIn Risk, UK (BASE) | 0% (£0) | **0% (£0)** | 10.625% (£850) |
| **LinkedIn subtotal** | **50% (£2,000)** | **56% (£3,500)** | **56.25% (£4,500)** |
| G1 EXP-R1-23 compliance, UK | 17.5% (£700) | **9.6% (£600)** | 8.75% (£700) |
| G2 L&D general, UK | 10% (£400) | **5.6% (£350)** | 5% (£400) |
| G3 Health and safety, UK | 6.25% (£250) | **4% (£250)** | 3.75% (£300) |
| G4 Cyber, UK | 0% (£0) | **2.4% (£150)** | 2.5% (£200) |
| G6 Sales, UK | 0% (£0) | **0% (£0)** | 1.25% (£100) |
| G5 Brand, UK | 3.75% (£150) | **2.4% (£150)** | 2.5% (£200) |
| G9 Compliance, US | 0% (£0) | **4% (£250)** | 3.75% (£300) |
| G10 L&D general, US | 0% (£0) | **4% (£250)** | 3.75% (£300) |
| **Google subtotal** | **37.5% (£1,500)** | **32% (£2,000)** | **31.25% (£2,500)** |
| L6 Retargeting, UK and US | 12.5% (£500) | **12% (£750)** | 12.5% (£1,000) |
| **Total** | **100% (£4,000)** | **100% (£6,250)** | **100% (£8,000)** |

The subtotals match `launch-plan.md` section 8 exactly in every scenario: LinkedIn £2,000 / £3,500 / £4,500; Google £1,500 / £2,000 / £2,500; retargeting £500 / £750 / £1,000.

If Dave says no to the pre-launch campaign, its share goes equally to L1 to L4, so the shared control and its spokes stay equal.

### By stage

| | Lean | **Standard** | Aggressive |
|---|---|---|---|
| Awareness (L2) | 25% (£1,000) | **12.6% (£787.50)** | 10% (£800) |
| Consideration (L1, L3, L4, L7, non-brand Google) | 58.75% (£2,350) | **67.4% (£4,212.50)** | 69.375% (£5,550) |
| Conversion (retargeting, brand, pre-launch demo) | 16.25% (£650) | **20% (£1,250)** | 20.625% (£1,650) |

### By market (the true split)

Retargeting (L6) serves UK and US visitors together, so it's shown separately rather than guessed.

| | Lean | **Standard** | Aggressive |
|---|---|---|---|
| UK (L1 to L3, L5, L7, G1 to G6) | 87.5% (£3,500) | **67.4% (£4,212.50)** | 70% (£5,600) |
| US (L4, G9, G10) | 0% (£0; US left to press and Product Hunt) | **20.6% (£1,287.50)** | 17.5% (£1,400) |
| Shared retargeting (L6) | 12.5% (£500) | **12% (£750)** | 12.5% (£1,000) |
| UK/US, excluding shared retargeting | 100/0 | **about 77/23** | 80/20 |

**LinkedIn UK/US split (excluding retargeting):**

| | Lean | **Standard** | Aggressive |
|---|---|---|---|
| Four hub campaigns only (L1 to L4) | 100/0 (L1, L2 only) | **75/25** (£2,362.50 / £787.50) | 75/25 (£2,400 / £800) |
| All LinkedIn, including L5 and L7 | 100/0 | **77.5/22.5** (£2,712.50 / £787.50) | about 82/18 (£3,700 / £800) |

The strategist proposed about 70/30 UK/US on LinkedIn (`launch-plan.md`). This plan comes out at 75/25 across the four hub campaigns (77.5/22.5 with the pre-launch campaign) in the standard scenario, and at about 77/23 across all paid media excluding shared retargeting. The US is weighted lower because prices show only in pounds and US spelling is an open question in the brief. EXP-R1-28 measures exactly that gap. This is one decision for Dave, not two `[HUMAN: confirm one UK/US split; flags.md, brand-reviewer paid pack, "UK/US split: one decision"]`.

Note for the strategist (`launch-plan.md`, not this file): the launch plan's "about £320 a day" for LinkedIn in the standard scenario includes the £350 for the pre-launch campaign. Without it, the launch-window LinkedIn spend is about £286 a day (£3,150 over 11 days).

### What the standard scenario buys (planning only, never for copy)

| Line | Amount `[HUMAN: budget]` | Benchmark used (`ad-platforms.md`, all `[VERIFY]`) | Rough clicks |
|---|---|---|---|
| Each LinkedIn hub campaign (L1 to L4) | about £790, about £72 a day for 11 days | Median CPC $9.16 UK, $8.99 US (ZenABM via third party, Feb 2026); planning at £7 to £10 per click `[VERIFY: GBP equivalent]` | 79 to 113 each |
| Google UK non-brand (G1 to G4) | about £1,350 | UK B2B/SaaS £2.64; UK education and training £1 to £4 | 340 to 1,350 |
| Google US (G9, G10) | about £500 | Corporate training $9.89 per click (method unverified) | roughly 50 to 70 `[VERIFY: GBP equivalent]` |
| Retargeting | about £750 | No benchmark in research | unknown |

At the launch plan's placeholder sign-up rate of 2 to 3% (not a benchmark), each LinkedIn hub campaign yields about 2 to 3 sign-ups. Conversion-level calls need 20 sign-ups per variant (`experiments.md`). **Round 1 can't call sign-up winners on LinkedIn at any of these budgets.** It can read click-through, cost per click and early cost per sign-up as directional signals, and it carries the most promising ads into Round 2. That's why the standard scenario keeps a reserve.

### Pacing

- Daily budgets are equal within each test (L1 to L4; G1's two ads share one ad group budget, with even rotation).
- No line spends more than half its budget before the mid-round check on Mon 18 Jan (`launch-plan.md`).
- LinkedIn's minimum is $10 a day per campaign (`ad-platforms.md`). Every campaign here is well above it.
- Google may spend up to twice the average daily budget on a given day (`ad-platforms.md`). Check spend daily in launch week.
- Spend by day: launch day (12 Jan) is not a fair test day, because press, Product Hunt and posts all land then (`funnel.md`). Budgets stay flat and aren't front-loaded.

---

## 7. Pre-launch vs launch

| | Pre-launch (to Mon 11 Jan) | Launch (from Tue 12 Jan) |
|---|---|---|
| Main action | Book a demo (https://app.learnt.ai/book-a-demo) | Get started free (https://learnt.ai/signup); Book a demo only as secondary, never in a headline |
| Campaigns | L5 only, 5 to 11 Jan, if Dave approves. Nothing in December. | L1 to L4, L6 (and L7 if aggressive); Google G1 to G5, G9, G10 |
| Copy rules | No date, no "launch", no "coming soon", no "free", no price | No date and no "launch" or "new" either: ads stay evergreen until Dave approves public launch wording |
| UTM offer slot | `demo` | `signup` (or `site` for brand) |
| Experiments | None. L5 is `BASE`, too small to test. | EXP-R1-21, -22, -23, -28. No experiment spans 12 January (`experiments.md`). |

---

## 8. Launch sequencing

L = Tuesday 12 January 2027. Times are UK. Dates checked against `calendar.md` and `team-playbook.md`.

| Date | Team (drafts) | Human actions `[HUMAN]` | Gate |
|---|---|---|---|
| Mon 7 to Fri 11 Dec | `brand-reviewer` reviews these files; fixes; `growth-lead` decides on the shared control | Dave decides the scenario, the pre-launch campaign, the UK/US split, competitor terms (default no) and the cookie consent route | |
| By Wed 9 Dec | | Create or confirm the LinkedIn Campaign Manager and Google Ads accounts and billing. Run `keywords.md` through Keyword Planner for the UK and US. | Accounts exist |
| By Thu 10 to Fri 11 Dec | | Web owner (Dave): LinkedIn site tag and Google tag on learnt.ai and app.learnt.ai, behind consent if required; confirmation pages after sign-up and booking (G8, G11). The team doesn't touch Bubble. | Tags firing, so the retargeting audience can build from December traffic |
| Fri 11 Dec | | Demo-booking tracking test (`tracking-plan.md` section 8) | Required before L5 can run |
| Wed 16 Dec | `growth-lead` confirms "same visual, angle text changes" for creative set 1 (paid-media-manager agrees; see `ads-linkedin.md`) | | |
| Thu 17 Dec | Final copy after review; `creative-director` artwork for LI-1 to LI-4 | | |
| **Fri 18 Dec** | Daily review: ads, keywords and plan to Dave | **Dave approves the ads. The account owner builds every campaign as a draft or paused, with start dates set (L5: 5 Jan; launch campaigns: 12 Jan), and does not switch anything on. Campaigns stay paused (not active with a future start date) until a human switches each one on at the times in this table.** A campaign left active with a 12 Jan start date would start serving at 00:00, before the embargo lifts and before the sign-up test. | Last working day before the break. Gates for Dave: free-offer condition, science page (SD5), VAT for the Pricing sitelink (`ads-google.md` section 6) |
| Sat 19 Dec to Sun 3 Jan | Nothing | Nothing goes live. Whether a scheduled LinkedIn campaign enters ad review when saved or when it starts is `[VERIFY: LinkedIn Help]`. | |
| Mon 4 Jan | Restart; check builds against this plan | Check every campaign, audience size, link and UTM. Scotland is on holiday (`calendar.md`). | |
| Tue 5 Jan | | **A human switches L5 on by hand**, if approved | Demo tracking passed |
| Wed 6 to Thu 7 Jan | Rewrite any rejected ad from approved lines | Make sure every launch ad has passed platform review; use backup ad A0 where needed (`launch-plan.md` risk table) | **Ad review risk:** both platforms check landing pages. If https://learnt.ai/signup isn't reachable before 12 Jan, ads pointing to it may be rejected `[HUMAN: web owner to confirm how /signup behaves before L]`. |
| Mon 11 Jan | Check links | Click every ad link once (UTMs survive). Confirm conversions are active in both platforms. **L5 off at 23:59.** | `tracking-plan.md` 11 Jan checklist |
| **Tue 12 Jan (L)** | On call to draft replies to ad comments | **08:00** embargo lifts; **08:01** Product Hunt. Every campaign is still paused. **About 09:00:** once a human has completed a test sign-up on the live route and the launch-day go / no-go check confirms sign-up is open, a human switches on brand search (G5) together with L1 to L3, L6 and G1 to G4. **13:00 UK (08:00 Eastern):** L4, G9, G10 `[VERIFY: US time zones; LinkedIn has no researched ad-scheduling option]`. Each campaign is switched on by hand; none starts on a schedule. | Ads never go live before the embargo lifts or before sign-up works. Brand search is no exception: it says "Get started free", so it waits for the same live test sign-up. |
| Wed 13 to Fri 15 Jan | Daily numbers by experiment ID; search terms review | Apply the daily checks in `optimisation.md` | |
| Mon 18 Jan | Mid-round check | Half-budget rule; first weekly rules. MLK Day: US quieter (`calendar.md`). | |
| Fri 22 Jan | Round 1 closes | Export counts by experiment ID (`funnel.md` format) | |
| Mon 25 Jan | Round 2 plan with `growth-lead` | Dave decides on releasing the reserve | Round 1 review |

**Lining up with press and Product Hunt.** Ads switch on after the embargo lifts and Product Hunt goes live, so no paid impression comes before the news is public. Launch-day numbers are confounded by press, Product Hunt and posts (`funnel.md`). Tests compare variants within a channel on the same days, never channels against each other.

---

## 9. Creative (concepts only; `creative-director` holds the specs)

| Concept | Used by | Brief | Status |
|---|---|---|---|
| "Real work, kept fresh", set 1: A (`COMPL` text), B (`FADE` text), A0 (no text) | L1 to L5; L6 uses A0 | `marketing/creative/briefs/linkedin-ads-set-1.md` (LI-1 to LI-4) | Brief: draft. Artwork: not started. |
| Retargeting image | L6 | Asset LI-6. Proposal: A0 unchanged, or a new brief "Start with one team" `[VERIFY: creative-director to decide in creative/asset-list.md]` | Not started |
| "The evidence trail" (Risk) | L7, Round 2 Risk | New brief requested from `creative-director` | Not started |
| "Two questions" (CEO hopes and fears) | Round 2 CEO test | New brief requested | Not started |
| "On the job" (Operations, health and safety) | Round 2 Operations | New brief requested | Not started |
| None (text only) | All Google ads | n/a (asset G-1) | n/a |

---

## 10. Decisions for Dave, and what he must set up

| # | Decision or set-up | Needed by |
|---|---|---|
| 1 | Budget scenario (standard recommended) | Mon 14 Dec |
| 2 | Pre-launch demo campaign L5, 5 to 11 Jan: yes or no | Fri 18 Dec |
| 3 | UK/US split, one decision: standard scenario is 75/25 on the LinkedIn hub (77.5/22.5 with L5) and about 77/23 across paid media excluding shared retargeting, against the strategist's 70/30 for LinkedIn (section 6) | Fri 18 Dec |
| 4 | Competitor brand terms: default no (`keywords.md`) | Fri 18 Dec |
| 5 | Confirm or change the targeting focus (size and sectors) | Fri 11 Dec (before audience checks) |
| 6 | Ad accounts and billing; who builds and switches on | Wed 9 Dec |
| 7 | LinkedIn site tag and Google tag, consent route, confirmation pages (Bubble, Dave's) | Fri 11 Dec |
| 8 | Keyword Planner run, UK and US | Fri 11 Dec |
| 9 | How /signup behaves before 12 Jan (ad review) | Fri 18 Dec |
| 10 | Thresholds in `optimisation.md` | Fri 8 Jan |
| 11 | Campaigns built and **paused** (not active with a future start date) | **Fri 18 Dec** |
| 12 | Switch on, each campaign by hand, brand search included | Tue 12 Jan, after a live test sign-up and the go / no-go check |
| 13 | Gates: "First 25 users free" has no condition a reader needs to know; the science page links every source; VAT answered before any Pricing sitelink (UK only) | Fri 18 Dec (VAT: Tue 12 Jan) |
| 14 | Pre-launch demo ad: `pr-manager` confirms it doesn't weaken the embargoed press story (flags.md) | Fri 18 Dec |
