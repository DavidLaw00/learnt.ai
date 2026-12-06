> **6 Dec 2026:** EXP-R1-20 (the launch-page headline test) is parked, because the website is built in Bubble and off limits to the team. Outbound experiments (01–19) belong to Dave's Waalaxy set-up and are outside this team.

Purpose: The experiment registry and the scored Round 1 backlog for the PR and marketing team.
Audience: Internal (Dave and the team)
Channel / placement: All PR and marketing channels
Brief sections used: Messaging (approved lines), Calls to action (including "Before launch"), Hopes and fears, Our story, The problem Embed solves, Proof, Embed at a glance, Audience, Use cases
Research used: none yet
Experiment: this is the registry
Launch timing: both
Status: draft (for Dave's approval in the daily review). Every experiment below is "idea": nothing runs until Dave approves it.

# Experiment registry

Codes and IDs come from `marketing/growth/taxonomy.md`; stages and rates from `marketing/growth/funnel.md`. IDs `EXP-R1-01` to `-19` are reserved for Dave's own outreach and aren't listed here.

## Rules for every experiment

- **One variable** (audience, message, channel, offer, timing or creative). Everything else stays fixed. Where that isn't possible, the confounders are named.
- **Variants use the brief only.** Candidate wording below is taken from the brief's approved lines; writers draft the full pieces and `brand-reviewer` checks every variant before it goes to Dave.
- **No experiment spans Tuesday 12 January**, when the call to action changes from Book a demo to Get started free.
- **Minimum sample before anyone calls a result** (defaults; each experiment can be stricter):
  - click-level decisions: at least 100 clicks per variant and 7 days running
  - conversion-level decisions: at least 20 bookings or sign-ups per variant
  - **below these, a result is directional only.** Record it as a hint, not a learning, and retest.
- **Results are never marketing claims.**
- Status values: `idea`, `ready`, `running`, `analysing`, `decided`.

## Round 1 backlog (ICE-scored, 5 Dec 2026)

ICE: impact, confidence and ease, each 1 to 10; score is the average. Scores are the growth lead's judgement, not data.

| Rank | ID | Channel | Variable | Test | I | C | E | ICE | Phase | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | EXP-R1-21 | LI-PAID | message | Ad angle for heads of L&D: `COMPL` vs `FADE` | 7 | 6 | 7 | 6.7 | Launch | idea |
| 2 | EXP-R1-22 | LI-PAID | audience | Same ad, `CEO` vs `LND` | 8 | 5 | 7 | 6.7 | Launch | idea |
| 3 | EXP-R1-24 | LI-ORG | message | Founder post angle: `STORY` vs `FEAR-AI` | 6 | 4 | 9 | 6.3 | Pre-launch | idea |
| 4 | EXP-R1-20 | WEB | message | Launch-page headline: three approved lines | 8 | 5 | 5 | 6.0 | Launch | idea |
| 5 | EXP-R1-23 | G-PAID | message | Search ad angle for compliance searches: `PROOF` vs `EASE` | 6 | 5 | 7 | 6.0 | Launch | idea |
| 6 | EXP-R1-28 | LI-PAID | audience (market) | Same ad, `UK` vs `US` | 7 | 4 | 6 | 5.7 | Launch | idea |
| 7 | EXP-R1-25 | PRESS | message | Pitch angle: `STORY` vs `FADE` | 7 | 3 | 6 | 5.3 | Pre-launch | idea |
| 8 | EXP-R1-27 | LI-PAID | offer | `SIGNUP` vs `SCIENCE` as the ad's destination | 5 | 4 | 7 | 5.3 | Launch | idea |
| 9 | EXP-R1-26 | PH | creative | Product Hunt tagline, chosen by pre-test | 5 | 3 | 4 | 4.0 | Launch | idea |

**Budget clash:** four ideas use LinkedIn ads. Inside a £10,000 total, run **at most two LinkedIn ad tests in Round 1** (recommended: EXP-R1-21 and EXP-R1-22, in separate campaigns) and keep the rest for Round 2. Spend per test follows `paid-media-manager`'s budget split `[HUMAN: approve]`.

**Deadline:** EXP-R1-25 (press) only works if both pitch versions are approved before embargoed pitches go out, about Wed 16 Dec `[VERIFY dates with research]`. EXP-R1-24 needs posts approved by about Mon 7 Dec to get two weeks before the break.

## Registry

| ID | Name | Owner (drafts) | Status | Result | Decision |
|---|---|---|---|---|---|
| EXP-R1-20 | Launch-page headline | copywriter, seo-conversion-specialist | idea | no data yet | |
| EXP-R1-21 | LinkedIn ad angle, L&D | paid-media-manager, creative-director | idea | no data yet | |
| EXP-R1-22 | LinkedIn ad audience, CEO vs L&D | paid-media-manager | idea | no data yet | |
| EXP-R1-23 | Google ad angle, compliance | paid-media-manager | idea | no data yet | |
| EXP-R1-24 | Founder post angle, pre-launch | social-media-manager | idea | no data yet | |
| EXP-R1-25 | Press pitch angle | pr-manager | idea | no data yet | |
| EXP-R1-26 | Product Hunt tagline | community-launch-manager | idea | no data yet | |
| EXP-R1-27 | LinkedIn ad offer | paid-media-manager | idea | no data yet | |
| EXP-R1-28 | LinkedIn ad market, UK vs US | paid-media-manager | idea | no data yet | |

---

### EXP-R1-20: Launch-page headline

- **Hypothesis:** We believe leading the launch page with "Competent, not just trained." for leaders arriving at launch will raise sign-ups per 100 visits, because the brief frames the problem as performance and risk, not learning.
- **Variable:** message (hero headline only). Page body, call to action and links stay the same.
- **Control (A):** "Your people, measurably better at what matters." **Variants:** (B) "Competent, not just trained." (C) "As AI changes work, keep your people growing with it." Drafts: to come in `marketing/web/` (copywriter).
- **Primary:** sign-ups per 100 visits. **Guardrail:** demo bookings per 100 visits; bounce rate.
- **Minimum:** 20 sign-ups per variant, at least 7 days from 12 January. Three variants splits launch traffic three ways; drop C if traffic is low.
- **Needs:** a true split test on the page, not one headline after another (launch-day traffic isn't like the week after). `[HUMAN: can the site or Bubble split traffic? Which tool?]`
- **Status:** idea. **Result:** no data yet. **Decision / learning:** none yet.

### EXP-R1-21: LinkedIn ad angle for heads of L&D

- **Hypothesis:** We believe "Your LMS records that training happened. Embed shows whether it stuck." (`COMPL`) for heads of L&D in the UK will earn more sign-ups per £100 than the knowing-fades angle (`FADE`), because the brief says L&D leaders need to prove impact beyond completions.
- **Variable:** message. Audience (`LND`, `UK`), format, image, budget, landing page (https://learnt.ai/signup) and dates stay the same.
- **Control (A):** `COMPL`. **Variant (B):** `FADE`, using the Tatel & Ackerman, 2025 claim word for word with its source. Drafts: to come in `marketing/paid/`.
- **Primary:** sign-ups per £100. **Guardrail:** click-through; sign-up rate; negative comments.
- **Minimum:** 100 clicks per variant and 7 days for click-level; 20 sign-ups per variant to call it. Likely directional in Round 1.
- **Status:** idea. **Result:** no data yet.

### EXP-R1-22: LinkedIn ad audience, CEO vs L&D

- **Hypothesis:** We believe CEOs and MDs will sign up at a lower cost than heads of L&D for the same ad, because the brief names the CEO as a primary buyer with the budget and the risk.
- **Variable:** audience. Same ad (`GEN`, the winning or control angle from EXP-R1-21), same budget, dates and landing page.
- **Control (A):** `LND`. **Variant (B):** `CEO`. Targeting by job function or seniority `[VERIFY options with research]`.
- **Primary:** sign-ups per £100. **Guardrail:** show rate on demos; sign-ups that go live (quality).
- **Minimum:** as EXP-R1-21. **Confounder:** CEO audiences may cost more per click; judge on cost per sign-up, not click-through.
- **Status:** idea. **Result:** no data yet.

### EXP-R1-23: Google ad angle for compliance searches

- **Hypothesis:** We believe "Backed by science." (`PROOF`) for people searching about compliance will win more sign-ups per £100 than "Up and running in about 20 minutes. First 25 users free." (`EASE`), because risk and compliance leads want evidence that stands up.
- **Variable:** message (headlines). Keywords, ad group (`RISK_COMP`), landing page (/embed-compliance) and budget stay the same. Keyword list from `seo-conversion-specialist`.
- **Control (A):** `PROOF`. **Variant (B):** `EASE`. Character limits `[VERIFY with research]`. Drafts: to come in `marketing/paid/`.
- **Primary:** sign-ups per £100. **Guardrail:** click-through; irrelevant search terms.
- **Minimum:** as EXP-R1-21. **Confounder:** responsive search ads mix headlines automatically; pin the angle line, or the test is confounded.
- **Status:** idea. **Result:** no data yet.

### EXP-R1-24: Founder post angle, pre-launch

- **Hypothesis:** We believe founder posts that open with the story ("We built 110 AI tools used by more than 34,000 people. Then we chose a bigger mission…") will earn more demo bookings per 1,000 impressions than posts opening with the AI fear and its answer ("You know what your AI can do. Do you know what your people can do?"), because the brief says the story is what sets us apart from the noise.
- **Variable:** message (opening and angle). Same founder per pair, same weekday and time slot, same call to action (Book a demo, tagged link), similar length.
- **Control (A):** `STORY`. **Variant (B):** `FEAR-AI`, which must answer the fear with a hope and an action. Drafts: to come in `marketing/social/`.
- **Primary:** link clicks per 1,000 impressions. **Guardrail:** demo bookings from the tagged links; negative comments.
- **Minimum:** at least 4 posts per variant, alternating, across Mon 7 to Fri 18 Dec and Mon 4 to Mon 11 Jan. **Directional only:** each post has a different topic, and the LinkedIn feed varies from day to day. No post mentions the launch date.
- **Status:** idea. **Result:** no data yet.

### EXP-R1-25: Press pitch angle

- **Hypothesis:** We believe pitching the founders' story (`STORY`) will win more journalist replies per pitch than pitching the knowing-fades problem with its science (`FADE`), because people-development experts who chose people over AI tools are a fresher angle than learning research.
- **Variable:** message (pitch angle). Same release, embargo, sender, send window and tier mix: alternate the versions within each tier of `marketing/press/`'s media list.
- **Control (A):** `STORY`. **Variant (B):** `FADE`. Drafts: to come in `marketing/press/`.
- **Primary:** positive replies per 10 pitches. **Guardrail:** coverage pieces; negative replies or requests not to be contacted.
- **Minimum:** the media list is small, so this will be **directional only**, whatever the result. Log counts by version only, never journalists' names.
- **Status:** idea. **Result:** no data yet.

### EXP-R1-26: Product Hunt tagline

- **Hypothesis:** We believe a tagline built on "Competent, not just trained." will earn more sign-ups per 100 Product Hunt visits than one built on "Your people, measurably better at what matters.", because it states the difference in fewer words.
- **Variable:** creative (tagline). **But Product Hunt is a one-off launch, so it can't be split-tested there.** Proposal: Dave picks between two or three brief-based taglines after a quick preference check with a few trusted contacts `[HUMAN: willing?]`, then the chosen one is measured on the day. Record it as a decision with a directional measure, not a winner.
- **Options:** from the brief's approved lines; character limit `[VERIFY with research]`. Drafts: to come in `marketing/community/`.
- **Primary:** sign-ups per 100 visits from `producthunt`. **Guardrail:** comment sentiment (counts of positive, neutral, negative).
- **Status:** idea. **Result:** no data yet.

### EXP-R1-27: LinkedIn ad offer

- **Hypothesis:** We believe sending sceptical L&D readers to "See the science" before sign-up will produce more sign-ups per £100 than sending them straight to "Get started free", because the brief says credibility is king.
- **Variable:** offer (destination and call to action). Same audience, ad copy (`PROOF`), budget and dates.
- **Control (A):** `SIGNUP`. **Variant (B):** `SCIENCE`.
- **Primary:** sign-ups per £100 (within 7 days of the click). **Guardrail:** visits that reach the sign-up page.
- **Minimum:** as EXP-R1-21. Round 2 candidate (budget).
- **Status:** idea. **Result:** no data yet.

### EXP-R1-28: LinkedIn ad market, UK vs US

- **Hypothesis:** We believe the same ad will cost less per sign-up in the UK than in the US, because prices are in pounds and copy is in British English (both open questions in the brief).
- **Variable:** audience (market). Same ad, audience role, budget and dates. US copy stays British English and pounds until the brief says otherwise.
- **Control (A):** `UK`. **Variant (B):** `US`.
- **Primary:** sign-ups per £100. **Guardrail:** sign-up rate (landing-page fit); bounce rate.
- **Minimum:** as EXP-R1-21. **Confounder:** time zones; set both to run in local working hours.
- **Status:** idea. **Result:** no data yet. Useful evidence for Dave's open question on US prices and spelling, but never a reason to change them without the brief.
