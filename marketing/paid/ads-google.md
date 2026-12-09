Purpose: Google Search responsive search ad (RSA) copy for every ad group in `plan.md`: the EXP-R1-23 compliance test (A `PROOF` vs B `EASE`, with pinning), always-on use-case and brand ad groups, and US ad groups, with character counts, hypotheses and UTMs.
Audience: Risk, compliance or assurance lead; Head of L&D; Operations leader; CEO, MD or senior leader (inferred from the search, not targeted)
Channel / placement: Google Search, responsive search ads (search network only)
Brief sections used: Messaging (approved lines, Message by job), Use cases (angles and pages), Embed at a glance, Audience ("What to tell them"), The product (Scenarios; Human review), Guardrails ("Instead" wording), Calls to action, Key links, Naming
Research used: `marketing/research/ad-platforms.md` (RSA limits, policies, checked 2026-12-05); `marketing/research/keywords.md`; `marketing/seo/keyword-map.md`
Experiment: EXP-R1-23 (variants A and B; variable: message, headlines 1 and 2 and description 1 pinned); `BASE` for all other ad groups
Launch timing: post-launch (from Tue 12 Jan 2027)
Status: ready for human

# Google Search ads

## How to read this

**Limits** (`ad-platforms.md`, Google Ads Help, checked 2026-12-05): up to 15 headlines (minimum 3), **30 characters** each; up to 4 descriptions (minimum 2), **90 characters** each; 2 display paths, **15 characters** each.

**Counts** include spaces and punctuation. Headlines drop the closing full stop, as is normal for search headlines; the wording is otherwise the brief's.

**How RSAs work.** Google mixes headlines and descriptions itself. Unless a line is pinned, any headline can appear with any other, in any order, and some won't show. So every headline here must make sense on its own and next to any other. Pinning fixes a line to a position `[VERIFY: pinning behaviour and ad strength effects in Google Ads Help; not in research]`.

**No prices in any ad** (VAT is unanswered in the brief and flagged as a go-live gate). **No "Book a demo" in headlines.** It's secondary, so it appears only as an optional sitelink. No competitor names, no "LMS" as a description of Embed (only "your LMS" as the contrast), no "learners".

**Final URL with tags.** Each ad's final URL holds its full UTM string, because `utm_content` differs by variant. `utm_term={keyword}` lets Google fill in the keyword `[VERIFY: ValueTrack parameter name and whether to use the final URL suffix instead; Google Ads Help]`. Keep auto-tagging on as well (taxonomy rule 5).

### Shared headline pool (counts)

Used across ad groups. Each is the brief's wording or a direct excerpt of it.

| # | Headline | Chars | Brief source |
|---|---|---|---|
| S1 | Embed by Learnt.ai | 18 | Naming |
| S2 | Competent, not just trained | 27 | Messaging, approved line 3 |
| S3 | Backed by science | 17 | Messaging, approved line 8 |
| S4 | First 25 users free | 19 | Embed at a glance |
| S5 | Get started free | 16 | Calls to action |
| S6 | About 20 minutes to set up | 26 | Message by job, "Remove friction" |
| S7 | No more than 3 minutes a week | 29 | Messaging, approved line 7 |
| S8 | Timed so it sticks | 18 | Message by job, "Explain how" |
| S9 | Embed keeps what matters fresh | 30 | Voice and style, "Do" example |
| S10 | See who can actually do what | 28 | In plain words ("Leaders see, live, who can actually do what") |
| S11 | Built from what you have | 24 | The product, section 3 heading |
| S12 | Alongside your LMS | 18 | Where it sits ("alongside a learning management system") |
| S13 | AI drafts, a person approves | 28 | Guardrails ("AI drafts, a person approves every question.") |
| S14 | See what stuck, what slipped | 28 | Messaging, approved line 4 (excerpt) |

### Shared description pool (counts)

| # | Description | Chars | Brief source |
|---|---|---|---|
| SD1 | Your LMS records that training happened. Embed shows whether it stuck. | 70 | Messaging, approved line 5 |
| SD2 | About 20 minutes to set up. First 25 users free. Get started free. | 66 | Message by job, "Remove friction" and "Close" |
| SD3 | A few minutes a week of practice on what matters, timed so it sticks. | 69 | Message by job, "Explain how" |
| SD4 | Built from what you already have: PDF, PowerPoint, text or your own words. | 74 | Embed at a glance, Content |
| SD5 | Backed by spacing and recall research, linked to every source. | 62 | Message by job, "Prove it" `[VERIFY: by Fri 18 Dec, https://learnt.ai/embed-science links every source; if not, use the fallback in section 6]` |
| SD6 | Capability reinforcement and assurance, working alongside your LMS. | 67 | Guardrails ("Instead" wording) |
| SD7 | AI drafts, a person approves every question. | 44 | Guardrails |

---

## 1. EXP-R1-23: compliance search test (UK)

Campaign `EXP-R1-23_G-PAID_UK`, ad group `RISK_COMP`. Landing page https://learnt.ai/embed-compliance. Keywords in `keywords.md`, group G1.

**Hypothesis (registry):** "Backed by science." (`PROOF`) wins more sign-ups per £100 from compliance searches than "About 20 minutes to set up. First 25 users free." (`EASE`), because risk and compliance leads want evidence that stands up. Proof-led vs ease-led.

**Keeping it to one variable.** Two RSAs in one ad group, with ad rotation set to rotate evenly, not optimise `[VERIFY: setting name and availability in Google Ads]`. Headline positions 1 and 2 and description position 1 are **pinned** to the angle lines. Everything unpinned is **identical in A and B**. Same keywords, landing page, budget and dates.

### Pinned lines (the only difference)

| Position | A: `PROOF` (control) | Chars | B: `EASE` | Chars |
|---|---|---|---|---|
| Headline 1 (pinned) | Backed by science | 17 | About 20 minutes to set up | 26 |
| Headline 2 (pinned) | Spacing and recall research | 27 | First 25 users free | 19 |
| Description 1 (pinned) | Backed by spacing and recall research, linked to every source. (fallback: "Backed by science." 17; section 6) | 62 | About 20 minutes to set up. First 25 users free. Get started free. | 66 |

Brief sources: A, Messaging approved line 8 and Message by job "Prove it" (H2 is an excerpt of it). B, Message by job "Remove friction" and "Close"; Embed at a glance.

### Unpinned lines (identical in A and B)

| Type | Line | Chars | Brief source |
|---|---|---|---|
| Headline | Everyone passed the course | 26 | Use cases, Compliance angle |
| Headline | See who still knows what to do | 30 | Use cases, Compliance angle ("Embed shows who still knows what to do") |
| Headline | Evidence people are competent | 29 | Guardrails ("Evidence that people are competent…") |
| Headline | Support your audits | 19 | Guardrails ("…to support your audits and assurance") |
| Headline | A dated evidence trail | 22 | Audience table, Risk "What to tell them" |
| Headline | Competent, not just trained | 27 | S2 |
| Headline | Get started free | 16 | S5 |
| Headline | Embed by Learnt.ai | 18 | S1 |
| Description | Everyone passed the course. Embed shows who still knows what to do, and keeps the evidence | 90 | Use cases, Compliance angle, word for word; closing full stop dropped to fit 90 |
| Description | A dated evidence trail behind every capability, and early warning when it starts to drift. | 90 | Audience table, Risk "What to tell them", word for word |
| Description | Evidence that people are competent, to support your audits and assurance. | 73 | Guardrails, word for word |

Display paths: `compliance` (10) / `evidence` (8).

| Variant | Ad name | Final URL |
|---|---|---|
| A | `PROOF_SIGNUP_A` | https://learnt.ai/embed-compliance?utm_source=google&utm_medium=cpc&utm_campaign=exp-r1-23_g-paid_uk&utm_content=risk_comp_proof_signup_a_co&utm_term={keyword} |
| B | `EASE_SIGNUP_B` | https://learnt.ai/embed-compliance?utm_source=google&utm_medium=cpc&utm_campaign=exp-r1-23_g-paid_uk&utm_content=risk_comp_ease_signup_b_co&utm_term={keyword} |

Compliance note: no line promises compliance, audit outcomes or regulatory approval. "Support your audits" is the brief's own approved replacement.

---

## 2. Always-on UK ad groups (`BASE_G-PAID_UK`)

One RSA per ad group (variant `X`). No pinning except where a problem line must not stand alone (noted). Google's own asset report shows which lines serve; that's a hint for Round 2, not a test result.

### G2 `LND_GEN`: reinforcement, capability, completion vs capability

Landing page: https://learnt.ai/embed-how-it-works. Paths: `how-it-works` (12) / `embed` (5).

| Type | Line | Chars | Source |
|---|---|---|---|
| Headline | Competent, not just trained | 27 | S2 |
| Headline | See what stuck, what slipped | 28 | S14 |
| Headline | Embed keeps what matters fresh | 30 | S9 |
| Headline | No more than 3 minutes a week | 29 | S7 |
| Headline | About 20 minutes to set up | 26 | S6 |
| Headline | First 25 users free | 19 | S4 |
| Headline | Get started free | 16 | S5 |
| Headline | Built from what you have | 24 | S11 |
| Headline | Alongside your LMS | 18 | S12 |
| Headline | Backed by science | 17 | S3 |
| Headline | Embed by Learnt.ai | 18 | S1 |
| Headline | Timed so it sticks | 18 | S8 |
| Description | Your LMS records that training happened. Embed shows whether it stuck. | 70 | SD1 |
| Description | A few minutes a week of practice on what matters, timed so it sticks. | 69 | SD3 |
| Description | Built from what you already have: PDF, PowerPoint, text or your own words. | 74 | SD4 |
| Description | About 20 minutes to set up. First 25 users free. Get started free. | 66 | SD2 |

Ad name `COMPL_SIGNUP_X`. Final URL: https://learnt.ai/embed-how-it-works?utm_source=google&utm_medium=cpc&utm_campaign=base_g-paid_uk&utm_content=lnd_gen_compl_signup_x_co&utm_term={keyword}

### G3 `OPS_HS`: health and safety

Landing page: https://learnt.ai/embed-health-and-safety. Paths: `safety` (6) / `know-how` (8).

| Type | Line | Chars | Source |
|---|---|---|---|
| Headline | Safety know-how fades | 21 | Use cases, Health and safety angle |
| Headline | Keep safety know-how fresh | 26 | Same angle ("Embed keeps it fresh") |
| Headline | No more than 3 minutes a week | 29 | S7 |
| Headline | Competent, not just trained | 27 | S2 |
| Headline | About 20 minutes to set up | 26 | S6 |
| Headline | First 25 users free | 19 | S4 |
| Headline | Get started free | 16 | S5 |
| Headline | See who can actually do what | 28 | S10 |
| Headline | Embed by Learnt.ai | 18 | S1 |
| Headline | Backed by science | 17 | S3 |
| Description | Safety know-how fades. Embed keeps it fresh, 3 minutes a week. | 62 | Use cases, Health and safety angle, word for word |
| Description | Teams stay ready in 3 minutes a week, without leaving the job. | 62 | Audience table, Operations "What to tell them" |
| Description | Realistic scenarios, built from your own policies and procedures. | 65 | The product, Scenarios |
| Description | About 20 minutes to set up. First 25 users free. Get started free. | 66 | SD2 |

Ad name `FADE_SIGNUP_X`. Final URL: https://learnt.ai/embed-health-and-safety?utm_source=google&utm_medium=cpc&utm_campaign=base_g-paid_uk&utm_content=ops_hs_fade_signup_x_co&utm_term={keyword}

No line promises safety outcomes.

### G4 `RISK_CYBER`: cyber security awareness

Landing page: https://learnt.ai/embed-cyber-security. Paths: `cyber` (5) / `awareness` (9).

| Type | Line | Chars | Source |
|---|---|---|---|
| Headline | Annual awareness doesn't last | 29 | Use cases, Cyber angle ("Once-a-year awareness doesn't last."), shortened to fit 30; "Annual" approved by `brand-reviewer` (`reviews/paid-pack.md`, Ruling 2) |
| Headline | Short, regular scenarios | 24 | Same angle |
| Headline | Keep people sharp | 17 | Same angle |
| Headline | No more than 3 minutes a week | 29 | S7 |
| Headline | About 20 minutes to set up | 26 | S6 |
| Headline | First 25 users free | 19 | S4 |
| Headline | Get started free | 16 | S5 |
| Headline | Timed so it sticks | 18 | S8 |
| Headline | Embed by Learnt.ai | 18 | S1 |
| Headline | Backed by science | 17 | S3 |
| Description | Once-a-year awareness doesn't last. Short, regular scenarios keep people sharp. | 79 | Use cases, Cyber angle, word for word |
| Description | A few minutes a week of practice on what matters, timed so it sticks. | 69 | SD3 |
| Description | Built from what you already have: PDF, PowerPoint, text or your own words. | 74 | SD4 |
| Description | About 20 minutes to set up. First 25 users free. Get started free. | 66 | SD2 |

Ad name `FADE_SIGNUP_X`. Final URL: https://learnt.ai/embed-cyber-security?utm_source=google&utm_medium=cpc&utm_campaign=base_g-paid_uk&utm_content=risk_cyber_fade_signup_x_co&utm_term={keyword}

### G5 `ALL_GEN`: brand

Landing page: https://learnt.ai/ (people searching the name want the front door). Paths: `embed` (5).

| Type | Line | Chars | Source |
|---|---|---|---|
| Headline (pinned to position 1) | Embed by Learnt.ai | 18 | Naming |
| Headline | Learnt.ai | 9 | Naming |
| Headline | Competent, not just trained | 27 | S2 |
| Headline | First 25 users free | 19 | S4 |
| Headline | Get started free | 16 | S5 |
| Headline | About 20 minutes to set up | 26 | S6 |
| Headline | No more than 3 minutes a week | 29 | S7 |
| Headline | Backed by science | 17 | S3 |
| Description | Your people, measurably better at what matters. | 47 | Messaging, approved line 1 |
| Description | Capability reinforcement and assurance, working alongside your LMS. | 67 | SD6 |
| Description | About 20 minutes to set up. First 25 users free. Get started free. | 66 | SD2 |
| Description | AI drafts, a person approves every question. | 44 | SD7 |

Ad name `EASE_SITE_X`. Final URL: https://learnt.ai/?utm_source=google&utm_medium=cpc&utm_campaign=base_g-paid_uk&utm_content=all_gen_ease_site_x_co&utm_term={keyword}

### G6 `OPS_SALES`: sales and product (aggressive scenario, otherwise Round 2)

Landing page: https://learnt.ai/embed-sales. Paths: `sales` (5) / `product` (7). Description position 1 is pinned to the problem line, and the answer lines rotate in position 2.

| Type | Line | Chars | Source |
|---|---|---|---|
| Headline | Launch knowledge fades | 22 | Use cases, Sales angle |
| Headline | Keep product knowledge fresh | 28 | Same angle |
| Headline | Keep sales skills fresh | 23 | Same angle |
| Headline | No more than 3 minutes a week | 29 | S7 |
| Headline | About 20 minutes to set up | 26 | S6 |
| Headline | First 25 users free | 19 | S4 |
| Headline | Get started free | 16 | S5 |
| Headline | Built from what you have | 24 | S11 |
| Headline | Embed by Learnt.ai | 18 | S1 |
| Description (pinned to 1) | Launch knowledge fades once the launch is over. | 47 | Use cases, Sales angle, sentence 1 |
| Description | Embed keeps product knowledge and sales skills fresh. | 53 | Use cases, Sales angle, sentence 2 |
| Description | Built from what you already have: PDF, PowerPoint, text or your own words. | 74 | SD4 |
| Description | About 20 minutes to set up. First 25 users free. Get started free. | 66 | SD2 |

Ad name `FADE_SIGNUP_X`. Final URL: https://learnt.ai/embed-sales?utm_source=google&utm_medium=cpc&utm_campaign=base_g-paid_uk&utm_content=ops_sales_fade_signup_x_co&utm_term={keyword}

"Launch" here is the brief's use-case wording about the customer's product launches, not Embed's.

### G7 `LND_LEAD`: leadership (Round 2)

Landing page: https://learnt.ai/embed-leadership. Paths: `leadership` (10). Description 1 pinned to the problem line.

| Type | Line | Chars | Source |
|---|---|---|---|
| Headline | Keep judgement in practice | 26 | Use cases, Leadership angle ("keeps management judgement in practice") |
| Headline | Competent, not just trained | 27 | S2 |
| Headline | See what stuck, what slipped | 28 | S14 |
| Headline | No more than 3 minutes a week | 29 | S7 |
| Headline | About 20 minutes to set up | 26 | S6 |
| Headline | First 25 users free | 19 | S4 |
| Headline | Get started free | 16 | S5 |
| Headline | Timed so it sticks | 18 | S8 |
| Headline | Embed by Learnt.ai | 18 | S1 |
| Description (pinned to 1) | Managers go back to old habits after the workshop. | 50 | Use cases, Leadership angle, sentence 1 |
| Description | Embed keeps management judgement in practice. | 45 | Use cases, Leadership angle, sentence 2 |
| Description | A few minutes a week of practice on what matters, timed so it sticks. | 69 | SD3 |
| Description | About 20 minutes to set up. First 25 users free. Get started free. | 66 | SD2 |

Ad name `FADE_SIGNUP_X`. Final URL: https://learnt.ai/embed-leadership?utm_source=google&utm_medium=cpc&utm_campaign=base_g-paid_uk&utm_content=lnd_lead_fade_signup_x_co&utm_term={keyword}

### G8 `CEO_CULT`: culture and values (Round 2)

Landing page: https://learnt.ai/embed-culture-and-values. Paths: `values` (6). Description 1 pinned to the problem line.

| Type | Line | Chars | Source |
|---|---|---|---|
| Headline | Behaviours leaders want to see | 30 | Use cases, Culture angle ("the behaviours leaders want to see") |
| Headline | Competent, not just trained | 27 | S2 |
| Headline | See who can actually do what | 28 | S10 |
| Headline | No more than 3 minutes a week | 29 | S7 |
| Headline | About 20 minutes to set up | 26 | S6 |
| Headline | First 25 users free | 19 | S4 |
| Headline | Get started free | 16 | S5 |
| Headline | Built from what you have | 24 | S11 |
| Headline | Embed by Learnt.ai | 18 | S1 |
| Description (pinned to 1) | Values only matter if people live them. | 39 | Use cases, Culture angle, sentence 1 |
| Description | Embed reinforces the behaviours leaders want to see. | 52 | Use cases, Culture angle, sentence 2 |
| Description | A few minutes a week of practice on what matters, timed so it sticks. | 69 | SD3 |
| Description | About 20 minutes to set up. First 25 users free. Get started free. | 66 | SD2 |

Ad name `COMPL_SIGNUP_X` (closest angle code: knowing the values vs living them `[VERIFY: growth-lead to confirm angle code for CEO_CULT]`). Final URL: https://learnt.ai/embed-culture-and-values?utm_source=google&utm_medium=cpc&utm_campaign=base_g-paid_uk&utm_content=ceo_cult_compl_signup_x_co&utm_term={keyword}

---

## 3. US ad groups (`BASE_G-PAID_US`)

Copy is the same as the UK ads: British English and no prices, as the brief requires until its US open question is answered. US spellings ("competency", "program") appear only as **keywords** (`keywords.md`), never in copy.

| Ad group | Copy | Ad name | Final URL |
|---|---|---|---|
| G9 `RISK_COMP` | EXP-R1-23 variant A (pinned lines and unpinned lines as section 1), run as a single `BASE` ad, not part of the test | `PROOF_SIGNUP_X` | https://learnt.ai/embed-compliance?utm_source=google&utm_medium=cpc&utm_campaign=base_g-paid_us&utm_content=risk_comp_proof_signup_x_co&utm_term={keyword} |
| G10 `LND_GEN` | As G2 | `COMPL_SIGNUP_X` | https://learnt.ai/embed-how-it-works?utm_source=google&utm_medium=cpc&utm_campaign=base_g-paid_us&utm_content=lnd_gen_compl_signup_x_co&utm_term={keyword} |

---

## 4. Assets (sitelinks and callouts)

Asset text limits are **not in research** `[VERIFY: sitelink and callout limits, Google Ads Help]`. Proposed, from the brief's link table and approved wording:

| Asset | Text | Chars | Links to | Campaigns |
|---|---|---|---|---|
| Sitelink | See the science | 15 | https://learnt.ai/embed-science | All |
| Sitelink | How it works | 12 | https://learnt.ai/embed-how-it-works | All |
| Sitelink | Getting started | 15 | https://learnt.ai/embed-getting-started | All |
| Sitelink | Pricing | 7 | https://learnt.ai/pricing | **UK only, and only if VAT is answered in the brief by Tue 12 Jan** (see below). Never in `BASE_G-PAID_US`. |
| Sitelink (secondary) | Book a demo | 11 | https://app.learnt.ai/book-a-demo | All |
| Callout | First 25 users free | 19 | | All (subject to the free-offer gate, section 6) |
| Callout | Self-serve | 10 | | All |
| Callout | No sales call needed | 20 | | All |
| Callout | Built from what you have | 24 | | All |

**Pricing sitelink.** The pricing page shows prices in pounds while two of the brief's open questions are unanswered. So:
- **US (`BASE_G-PAID_US`, G9 and G10):** no Pricing sitelink until the brief answers whether US audiences see pounds or US dollars.
- **UK:** the Pricing sitelink is added only if VAT is answered in the brief by Tue 12 Jan. If it isn't, the UK campaigns launch without it. `[HUMAN: Dave, VAT answer in the brief before the Pricing sitelink goes on]` (flags.md, brand-reviewer paid pack, "Google Pricing sitelink").

**Sitelink tagging: variant-neutral, never `_a_` or `_b_`.** Sitelinks are campaign- or ad-group-level assets, shared by every ad in the ad group, so in G1 they're shown with both EXP-R1-23 ads. A sitelink tagged with one variant's slots would credit the other variant's sitelink clicks to it. Two options, in order of preference:
1. **Final URL suffix:** leave sitelink URLs untagged and set each ad's UTMs through a final URL suffix, so a sitelink click carries the tags of the ad it was shown with `[VERIFY: Google Ads Help, whether an ad-level final URL suffix applies to sitelink clicks]`.
2. **Variant-neutral tags** if option 1 doesn't work: the angle and variant slots take a shared value (never `proof` or `ease`, never `a` or `b`), with the exact codes set by `seo-conversion-specialist` and `growth-lead` `[VERIFY: seo-conversion-specialist / growth-lead to set the angle and variant slots for shared assets]`. Sitelink clicks are then reported for the ad group as a whole, not by variant.

Either way, auto-tagging stays on, and sitelink clicks in G1 are reported as shared, not as A or B.

---

## 5. Campaign settings for the account owner

| Setting | Value | Note |
|---|---|---|
| Networks | Search only. No Display, no search partners. | Keeps tests clean |
| Locations | UK campaigns: United Kingdom. US campaigns: United States. People in the location only `[VERIFY: option name]`. | |
| Language | English | |
| Bidding (Round 1) | A click-based strategy with a maximum cost per click `[HUMAN: confirm cap]`. No conversion-based bidding until conversions are tracked and plentiful `[VERIFY: Google's guidance on minimum conversions]`. | Not enough conversions yet for automated bidding |
| Ad rotation (G1) | Rotate evenly `[VERIFY]` | Needed for EXP-R1-23 |
| Auto-tagging | On, as well as UTMs | Taxonomy rule 5 |
| Conversions | `account_created` primary; `demo_booked` secondary (`tracking-needs.md`) | |
| Status until switch-on | **Paused**, not enabled with a future start date. A human switches each campaign on at the time in `plan.md` section 8. | Stops anything serving before the embargo lifts or before sign-up is tested |
| Schedule | UK: brand (G5) and non-brand switched on together, about 09:00 UK on 12 Jan, **only after** a human has completed a test sign-up on the live route. US: about 13:00 UK (08:00 Eastern). | `plan.md` section 8 |
| Shared negative list | `keywords.md` section 3, applied to every campaign | |

---

## 6. Gates before the build (Fri 18 Dec)

| Gate | Check | If it fails |
|---|---|---|
| **Science page (SD5)** | Confirm by Fri 18 Dec, before the build, that https://learnt.ai/embed-science links every source `[VERIFY: web owner or seo-conversion-specialist, on the live page]`. | Replace SD5 with "Backed by science." (17 characters; Messaging, approved line 8) in the description pool, EXP-R1-23 variant A's pinned description 1 and G9 (which reuses A's copy), **before the test starts**. Never change it mid-test. Variant A's headline 1 is then the same words without the full stop; that's acceptable, as A's other pinned lines still differ from B's. |
| **Free offer** | Dave confirms "First 25 users free" has no condition a reader would need to know (`reviews/paid-pack.md`, Ruling 3) `[HUMAN: Dave, free-offer condition]`. | Add the condition in the brief's words once it's in the brief, or remove S4, SD2's "First 25 users free.", the callout and EXP-R1-23 B's headline 2 and description 1. If B loses its pinned lines, EXP-R1-23 needs a new B from `growth-lead` before it starts. |
| **Pricing sitelink** | VAT answered in the brief (UK); US prices answered in the brief (US). | Leave the Pricing sitelink out (section 4). |

## 7. Checks before submitting to `brand-reviewer`

- [x] Every headline 30 characters or fewer, every description 90 or fewer, every path 15 or fewer
- [x] Every line traced to the brief; excerpts noted; one shortening (G4 "Annual"), approved in Ruling 2
- [x] No prices, VAT, monthly terms, customers, percentages, "proven", competitors, integrations or dates
- [x] Problem lines pinned to description 1 where the answer must follow
- [x] Book a demo only as a sitelink, never in a headline
- [x] Experiment ID or `BASE` on every ad; full taxonomy UTMs
- [x] Sitelinks tagged variant-neutral or through a final URL suffix, never `_a_` or `_b_`
- [x] Pricing sitelink never in US campaigns; in UK only if VAT is answered in the brief
- [x] Fallback for SD5 set, to apply before EXP-R1-23 starts
- [ ] Pinning, rotation and ValueTrack confirmed in Google Ads Help `[VERIFY]`
