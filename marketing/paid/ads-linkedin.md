Purpose: LinkedIn ad copy for every campaign in `plan.md`: Round 1 test ads (EXP-R1-21, -22, -28), the optional pre-launch demo ad, retargeting, the aggressive-scenario Risk ad, and Round 2 drafts, with character counts, hypotheses, UTMs and creative concepts.
Audience: Head of L&D (primary); CEO, MD or senior leader (primary); Risk, compliance or assurance lead; Operations leader
Channel / placement: LinkedIn Sponsored Content, single image (desktop and mobile feed); LinkedIn website retargeting
Brief sections used: Messaging (approved lines, Message by job), The problem Embed solves, Hopes and fears, Embed at a glance, Proof (Tatel & Ackerman, 2025; Roediger & Karpicke, 2006), Audience ("What to tell them"), Use cases, The product, Calls to action (including "Before launch"), Guardrails, Voice and style
Research used: `marketing/research/ad-platforms.md` (checked 2026-12-05): text limits, policies, CAP Code 3.7
Experiment: EXP-R1-21 (variants A and B; variable: message); EXP-R1-22 (variant B; variable: audience; control shared with EXP-R1-21 A); EXP-R1-28 (variant B; variable: market; control shared with EXP-R1-21 A); `BASE` for pre-launch, retargeting and Risk; Round 2 IDs to be allocated by `growth-lead`
Launch timing: both (section 3 is pre-launch; everything else post-launch)
Status: in review

# LinkedIn ads

## How to read this

**Limits used** (`ad-platforms.md`, checked 2026-12-05): introductory text **150 characters recommended** to avoid truncation (maximum unconfirmed: 600 or 3,000 reported); headline **70 recommended** (200 reported as a maximum); description 70, shown only on LinkedIn Audience Network, which is switched off, so no descriptions are written. `[VERIFY: maximums on LinkedIn Help a426534 and in Campaign Manager before final build]`

**Character counts** include spaces and punctuation. "£" counts as one. Intro text is written as one paragraph, with no line breaks, so the count is exact.

**CTA button.** LinkedIn offers a fixed list of button labels; the brief's "Get started free" isn't likely to be one. Use **Sign Up** for sign-up ads and **Request Demo** for the demo ad, or the nearest label `[VERIFY: button list in Campaign Manager; not in research]`. The brief's wording carries the action in the copy and on the landing page.

**Every line comes from the brief.** The source of each is named. Nothing in this file says "proven", gives a percentage about Embed, names a customer, sector, size, competitor, price, date, integration or delivery route, or promises compliance. No exclamation marks, no emoji, British English.

**Ad names** are the taxonomy's full names. **Links** are the full tagged URL for that ad (taxonomy section 3), lower case.

---

## 1. Round 1 hub: EXP-R1-21, -22 and -28 (from Tue 12 Jan)

All four campaigns use the same headline and the same CTA button. Only the stated variable changes from the shared control (A).

### Variant A: shared control (`COMPL`)

| Field | Copy | Chars | Brief source |
|---|---|---|---|
| Ad name | `EXP-R1-21_LI-PAID_UK_LND_GEN_COMPL_SIGNUP_A_CO` | | taxonomy |
| Introductory text | Your LMS records that training happened. Embed shows whether it stuck. See what stuck, what slipped and what it did for the business. | 133 | Messaging, approved lines 5 and 4 |
| Headline | First 25 users free. Up and running in about 20 minutes. | 56 | Embed at a glance (free allowance); Messaging, approved line 6 |
| CTA button | Sign Up `[VERIFY]` | 7 | |
| Image | Set 1, variant A: "Your LMS records that training happened. / Embed shows whether it stuck." (LI-1) | | `creative/briefs/linkedin-ads-set-1.md` |
| Landing page | https://learnt.ai/signup?utm_source=linkedin&utm_medium=paid-social&utm_campaign=exp-r1-21_li-paid_uk&utm_content=lnd_gen_compl_signup_a_co | | Key links |

### Variant B for EXP-R1-21: message (`FADE`)

| Field | Copy | Chars | Brief source |
|---|---|---|---|
| Ad name | `EXP-R1-21_LI-PAID_UK_LND_GEN_FADE_SIGNUP_B_CO` | | |
| Introductory text | What people learn fades without use. Embed keeps what matters fresh. A 2025 review of 457 reports on practical skills estimated that, with no use, half of the accuracy people gained in training was lost after about six and a half months. Source: Tatel & Ackerman, 2025. | 269 (68 + 1 + 168 + 32) | The problem Embed solves (opening line); Voice and style "Do" example; Proof table, Tatel & Ackerman, 2025, word for word |
| Headline | First 25 users free. Up and running in about 20 minutes. | 56 | as A |
| CTA button | Sign Up `[VERIFY]` | 7 | |
| Image | Set 1, variant B: "What people learn fades without use. / Embed keeps what matters fresh." (LI-2) | | |
| Landing page | https://learnt.ai/signup?utm_source=linkedin&utm_medium=paid-social&utm_campaign=exp-r1-21_li-paid_uk&utm_content=lnd_gen_fade_signup_b_co | | |

**Hypothesis (EXP-R1-21, from the registry):** a completion-versus-capability message (A) earns more sign-ups per £100 from UK heads of L&D than a knowing-fades message backed by research (B). Problem framed as proof of impact vs problem framed as decay plus science.

**Notes for `brand-reviewer` on B:**
- B's intro is over the 150-character display guide. The first 150 characters show the angle and the start of the claim, and LinkedIn hides the rest behind "see more". The claim and its source sit together in one unbroken run, so nobody sees the source without the claim, but a reader might see part of the claim before expanding. If that isn't acceptable, use **B-alt**: "What people learn fades without use. Embed keeps what matters fresh. Backed by science." (87 characters: 36 + 1 + 31 + 1 + 18). B-alt drops the claim the registry asks for, so `growth-lead` must update EXP-R1-21's variant wording if B-alt is chosen.
- Named confounder: B is longer than A because the claim must carry its source. Length can't be held equal without cutting approved wording.
- The claim is about skills in general, from a review of other studies. It isn't presented as an Embed result.

### Variant B for EXP-R1-22: audience (CEO)

Same ad as variant A, word for word and image for image, shown to `ROLE_CEO` instead of `ROLE_LND`.

| Field | Copy | Chars |
|---|---|---|
| Ad name | `EXP-R1-22_LI-PAID_UK_CEO_GEN_COMPL_SIGNUP_B_CO` | |
| Introductory text | as variant A | 133 |
| Headline | as variant A | 56 |
| Image | LI-1 unchanged, renamed (LI-3) | |
| Landing page | https://learnt.ai/signup?utm_source=linkedin&utm_medium=paid-social&utm_campaign=exp-r1-22_li-paid_uk&utm_content=ceo_gen_compl_signup_b_co | |

**Hypothesis (registry):** CEOs and MDs sign up at a lower cost than heads of L&D for the same ad, because the brief names the CEO as a primary buyer. Control: L1 (variant A of EXP-R1-21).

### Variant B for EXP-R1-28: market (US)

Same ad as variant A, shown to `ROLE_LND` in the US. British English and no prices, as the brief requires until its US open question is answered.

| Field | Copy | Chars |
|---|---|---|
| Ad name | `EXP-R1-28_LI-PAID_US_LND_GEN_COMPL_SIGNUP_B_CO` | |
| Introductory text | as variant A | 133 |
| Headline | as variant A | 56 |
| Image | LI-1 unchanged, renamed (LI-3) | |
| Landing page | https://learnt.ai/signup?utm_source=linkedin&utm_medium=paid-social&utm_campaign=exp-r1-28_li-paid_us&utm_content=lnd_gen_compl_signup_b_co | |

**Hypothesis (registry):** the same ad costs less per sign-up in the UK than in the US, because prices are in pounds and copy is in British English. Control: L1. Results are evidence for Dave's open question, never a reason to change prices or spelling without the brief.

### Backup ad (all four hub campaigns)

If an ad is rejected, swap in image A0 (text-free) with the **same** intro and headline as that campaign's ad. Use the same ad name with `_A0` added to the file name only; the UTM stays the same. Record the swap in the build sheet, because it changes the creative variable.

### Answer to `creative-director` (due Wed 16 Dec)

The paid media manager agrees with the brief's reading: **same visual, angle text changes**. EXP-R1-21's variable is the message, and the on-image text is part of the message: A's image carries A's line, B's image carries B's line. Photo, layout, colours, freshness line, lockup and text position stay identical. `growth-lead` to confirm.

---

## 2. Retargeting (from Tue 12 Jan, `BASE`)

Visitors to Embed pages in the last 30 days who didn't reach the sign-up confirmation page (`plan.md`, L6). UK and US together, so no prices. One ad runs in Round 1; R-B is ready for a Round 2 test.

| Variant | Field | Copy | Chars | Brief source |
|---|---|---|---|---|
| R-A (runs) | Ad name | `BASE_LI-PAID_ALL_ALL_GEN_EASE_SIGNUP_X_CO` | | |
| | Introductory text | Up and running in about 20 minutes. First 25 users free. No more than 3 minutes a week. | 87 | Messaging, approved lines 6 and 7; Embed at a glance |
| | Headline | Competent, not just trained. | 28 | Messaging, approved line 3 |
| | CTA button | Sign Up `[VERIFY]` | 7 | |
| | Image | A0 (text-free), or a new retargeting image (LI-6) | | |
| | Landing page | https://learnt.ai/signup?utm_source=linkedin&utm_medium=paid-social&utm_campaign=base_li-paid_all&utm_content=all_gen_ease_signup_x_co | | |
| R-B (Round 2) | Introductory text | Your people, measurably better at what matters. Up and running in about 20 minutes. First 25 users free. | 104 | Messaging, approved line 1; approved line 6; Embed at a glance |
| | Headline | See what stuck, what slipped and what it did for the business. | 62 | Messaging, approved line 4 |

**Hypothesis for Round 2:** for people who have already visited, a pure ease reminder (R-A) earns more sign-ups per £100 than an outcome-led reminder (R-B). Ease-led vs outcome-led. `[growth-lead: allocate a Round 2 ID]`

---

## 3. Pre-launch demo ad (Tue 5 to Mon 11 Jan, only if Dave approves; `BASE`)

Book a demo is the main action before launch (brief, "Before launch"). No "free", no price, no date, no "launch", no "coming soon".

| Variant | Field | Copy | Chars | Brief source |
|---|---|---|---|---|
| P-1 (recommended) | Ad name | `BASE_LI-PAID_UK_LND_GEN_COMPL_DEMO_X_CO` | | |
| | Introductory text | Your LMS records that training happened. Embed shows whether it stuck. See what stuck, what slipped and what it did for the business. | 133 | Messaging, approved lines 5 and 4 |
| | Headline | Book a demo of Embed by Learnt.ai | 33 | Calls to action; Naming |
| | CTA button | Request Demo `[VERIFY]` | 12 | |
| | Image | Set 1, variant A (LI-4 reuses LI-1) | | |
| | Landing page | https://app.learnt.ai/book-a-demo?utm_source=linkedin&utm_medium=paid-social&utm_campaign=base_li-paid_uk&utm_content=lnd_gen_compl_demo_x_co | | |
| P-2 (alternative, if Dave prefers a CEO-style hook) | Introductory text | You know what your AI can do. Do you know what your people can do? Embed makes your people measurably better at what matters. | 125 | Hopes and fears (CEO line); Embed at a glance, one line |
| | Headline | Book a demo of Embed by Learnt.ai | 33 | |
| | Ad name, if used | `BASE_LI-PAID_UK_LND_GEN_FEAR-AI_DEMO_X_CO`, with `utm_content=lnd_gen_fear-ai_demo_x_co` | | |

Only one of P-1 and P-2 runs. With about a week and a small budget, this is a `BASE` placement, not a test. P-1 keeps the image and message the same as the launch control, so December and January results line up.

---

## 4. Risk, compliance or assurance (aggressive scenario in Round 1, otherwise Round 2; `BASE`)

Landing page: https://learnt.ai/embed-compliance. Image concept: "The evidence trail" (new brief requested from `creative-director`).

| Variant | Field | Copy | Chars | Brief source |
|---|---|---|---|---|
| K-1 (runs if aggressive) | Ad name | `BASE_LI-PAID_UK_RISK_COMP_COMPL_SIGNUP_X_CO` | | |
| | Introductory text | Competent, not just trained. A dated evidence trail behind every capability, and early warning when it starts to drift. | 119 | Messaging, approved line 3; Audience table, Risk "What to tell them" |
| | Headline | Everyone passed the course. Embed shows who still knows what to do. | 67 | Use cases, Compliance angle (first two sentences) |
| | Landing page | https://learnt.ai/embed-compliance?utm_source=linkedin&utm_medium=paid-social&utm_campaign=base_li-paid_uk&utm_content=risk_comp_compl_signup_x_co | | |
| K-2 (Round 2) | Introductory text | When the work changes, know your people are still competent. Evidence that people are competent, to support your audits and assurance. | 134 | Hopes and fears, Risk line; Guardrails ("Instead" wording) |
| | Headline | as K-1 | 67 | |

**Hypothesis for Round 2:** risk leads respond better to evidence first (K-1: "Competent, not just trained." plus the evidence trail) than to change first (K-2: the brief's Hopes and fears line). Evidence-led vs change-led. Neither promises compliance: "to support your audits and assurance" is the brief's own replacement for compliance promises.

---

## 5. Round 2 drafts (copy ready now; IDs from `growth-lead`; UTMs follow the same pattern with the new ID)

Each set holds the headline, image, audience and landing page fixed, and changes the introductory text only.

### 5a. CEO, MD or senior leader: hopes and fears (awareness)

Audience `ROLE_CEO`. Landing page https://learnt.ai/signup. Headline for all three: "First 25 users free. Up and running in about 20 minutes." (56). Image concept: "Two questions" (new brief requested).

| Variant | Angle | Introductory text | Chars | Brief source |
|---|---|---|---|---|
| C-A | `FEAR-AI` | You know what your AI can do. Do you know what your people can do? Embed makes your people measurably better at what matters. | 125 | Hopes and fears, CEO line 1; Embed at a glance, one line |
| C-B | `FEAR-AI` | You're investing in AI. Are you investing in the people who have to use it well? Embed keeps what matters fresh, and shows you who can do it. | 141 | Hopes and fears, CEO line 2; Voice and style "Do" example |
| C-C | `BLIND` | You can't see whether people can actually do what matters until it goes wrong. Embed keeps what matters fresh, and shows you who can do it. | 139 | Message by job, "Name the problem"; Voice and style "Do" example |

**Hypotheses:** C-A vs C-B tests which of the brief's two CEO questions earns more sign-ups per £100: capability visibility vs investment in people. C-A vs C-C tests AI-framed vs problem-framed (no AI mention). Run one pair at a time. Each names the concern in the reader's own words and then answers it with the hope and the action (button). None ends on the fear.

### 5b. Head of L&D: AI and proof (awareness)

Audience `ROLE_LND`. Headline: "First 25 users free. Up and running in about 20 minutes." (56).

| Variant | Angle | Introductory text | Chars | Brief source | Landing page |
|---|---|---|---|---|---|
| L-C | `FEAR-AI` | AI is changing the work. Make sure your people change with it, and prove it. See what stuck, what slipped and what it did for the business. | 139 | Hopes and fears, L&D line; Messaging, approved line 4 | /signup |
| L-D | `PROOF` | Being tested on material produced better long-term retention than studying it again. Source: Roediger & Karpicke, 2006. No more than 3 minutes a week. | 150 (84 + 35 + 1 + 30) | Proof table, Roediger & Karpicke, 2006, word for word; Messaging, approved line 7 | /signup (A) vs /embed-science (B) |

**Hypotheses:** L-C vs the Round 1 winner (`COMPL` or `FADE`) tests whether L&D leaders respond to the AI framing. L-D is the ad for **EXP-R1-27** (offer: Get started free vs See the science as the destination, same copy). The registry lists EXP-R1-27 as a Round 2 candidate; `growth-lead` decides its ID. The science link for variant B would be https://learnt.ai/embed-science?utm_source=linkedin&utm_medium=paid-social&utm_campaign=exp-r1-27_li-paid_uk&utm_content=lnd_gen_proof_science_b_co `[growth-lead: confirm ID for Round 2]`.

### 5c. Operations leader: health and safety (consideration)

Audience `ROLE_OPS`. Landing page https://learnt.ai/embed-health-and-safety. Headline for both: "First 25 users free. Up and running in about 20 minutes." (56). Image concept: "On the job" (new brief requested).

| Variant | Angle | Introductory text | Chars | Brief source |
|---|---|---|---|---|
| O-1 | `FADE` | Safety know-how fades. Embed keeps it fresh, 3 minutes a week. Realistic scenarios, built from your own policies and procedures. | 128 | Use cases, Health and safety angle; The product, Scenarios |
| O-2 | `EASE` | Teams stay ready in 3 minutes a week, without leaving the job. Built from what you already have: PDF, PowerPoint, text or your own words. | 137 | Audience table, Operations "What to tell them"; Embed at a glance, Content |

**Hypothesis:** operations leaders respond more to the risk of fading safety know-how (O-1) than to the promise of no time off the job (O-2). Risk-led vs time-led. The brief has no Operations row in Hopes and fears, so neither uses a fear line (`flags.md`).

---

## 6. Checks before submitting to `brand-reviewer`

- [x] Every line traced to a named brief section; no new claims
- [x] Science claims word for word, with source, never as Embed results; no clinical trial claim in ads (LinkedIn healthcare policy not read, `ad-platforms.md`)
- [x] No "proven", no Embed percentages, customers, logos, competitors, prices, VAT, monthly terms, integrations, delivery routes, patent, dates or "launch"
- [x] Get started free first from 12 Jan; Book a demo only in the pre-launch ad
- [x] "First 25 users free" only in the brief's wording; "users" appears only in that line
- [x] Fear lines always followed by hope and an action
- [x] British English; no exclamation marks, emoji or banned words
- [x] Every ad has an experiment ID or `BASE`, and a full taxonomy UTM
- [ ] Intro and headline maximums confirmed in Campaign Manager `[VERIFY]`
- [ ] CTA button labels confirmed `[VERIFY]`
