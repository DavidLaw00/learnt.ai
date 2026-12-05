Purpose: How every visit, demo booking and sign-up is traced back to its channel and experiment ID: UTM rules and examples for every channel, how the tags reach TidyCal, the Bubble sign-up and HubSpot, the conversion events, what each channel needs, the analytics question, and the pre-launch tests.
Audience: internal (Dave, growth-lead, automation-architect, paid-media-manager and every teammate who builds a link)
Channel / placement: all channels; website (learnt.ai), Book a demo page (app.learnt.ai), TidyCal, Bubble, Zapier, HubSpot
Brief sections used: Calls to action (including "Before launch"), Key links, Getting started (four steps), Pricing (25 free), Security and data (controller and processor roles), Use cases
Research used: `marketing/research/launch-sites.md`, `communities.md`, `ad-platforms.md` (all checked 2026-12-05). None of them covers tracking tags, pixels or consent rules, so those items are `[VERIFY]`.
Experiment: none (measurement backbone for EXP-R1-20 to EXP-R1-28 and Dave's EXP-R1-01 to -19)
Launch timing: both
Status: draft

# Tracking plan

Owner: `seo-conversion-specialist`. Written Saturday 5 December 2026. Due for Dave: Tuesday 8 December.

**One scheme only.** This plan uses `marketing/growth/taxonomy.md` exactly: the same codes, the same nine slots, the same source and medium table. It does not define a second naming scheme. Where it needs something the taxonomy doesn't yet have (community and site slugs, retargeting, page variants), it proposes an addition for `growth-lead` to accept into the taxonomy (section 9). Until growth-lead accepts, those additions are not in use.

Stage names and rates come from `marketing/growth/funnel.md`. HubSpot fields come from `marketing/automation/hubspot-properties.md`. Bubble events come from `marketing/automation/bubble-to-zapier.md`.

---

## 1. The UTM rules (from the taxonomy, restated so nobody has to cross-reference)

Full name, nine slots, always in this order:

```
EXP _ CH _ MKT _ AUD _ UC _ ANGLE _ OFFER _ VAR _ VOICE
```

| Parameter | Holds | Rule | Example |
|---|---|---|---|
| `utm_source` | The platform | Lower case, from the source table below | `linkedin` |
| `utm_medium` | Type of traffic | Lower case, from the source table below | `paid-social` |
| `utm_campaign` | Slots 1 to 3: `exp_ch_mkt` | Experiment ID (or `base`), channel code, market code | `exp-r1-21_li-paid_uk` |
| `utm_content` | Slots 4 to 9: `aud_uc_angle_offer_var_voice` | All six, every time | `lnd_gen_compl_signup_a_co` |
| `utm_term` | Google Ads keyword only | `{keyword}` (Google fills it in `[VERIFY: ValueTrack parameter name in Google Ads help]`); leave out everywhere else | `{keyword}` |

1. **Lower case**, no spaces; only letters, numbers, `-` and `_`. `_` separates slots; `-` only appears inside a code (`exp-r1-21`, `li-paid`, `fear-ai`).
2. **UTMs are public.** Never put names, emails, company names, outlet journalists' names, notes or any date (including the launch date) in a tag.
3. **One link per placement.** Build it once, record it in the piece's file (or `buffer-queue.csv`), reuse it.
4. **Offer must match timing.** `demo` and Book a demo before Tue 12 Jan 2027; `signup` and Get started free from 12 Jan. Pre-launch links never point at https://learnt.ai/signup.
5. **Only links from the brief's Key links and Calls to action tables.** Pages without a link in the brief (About, press page, security page) get a URL only once a human adds one `[HUMAN: URLs for About, press and security pages]`.
6. **Never tag internal links** (a learnt.ai page linking to another learnt.ai page or to app.learnt.ai). On-site traffic is `WEB`. Forwarding a visitor's *stored* first-touch tags from the website to the sign-up or booking page is not tagging, and is required (section 4).
7. **Never tag the AI Community of Practice link** (learnt.ai/join-the-community).
8. **Spoken or printed addresses** (podcasts, slides, a journalist reading a URL aloud) use the plain address, no tags. Those visits show as `WEB` or `REFERRAL` and in the "How did you hear about us?" answer.

### Source and medium by channel (taxonomy section 3, unchanged)

| Channel code | `utm_source` | `utm_medium` |
|---|---|---|
| `PRESS` | `press-release`, or the outlet slug (section 9) for a link given to one outlet | `press` |
| `PH` | `producthunt` | `launch-site` |
| `LS` | site slug (section 9) | `launch-site` |
| `COMM` | community slug (section 9) | `community` |
| `LI-ORG` posts (company page and founders) | `linkedin` | `social` |
| `LI-ORG` founder profiles | `linkedin` | `profile` |
| `LI-PAID` | `linkedin` | `paid-social` |
| `G-PAID` | `google` | `cpc` |
| `EMAIL` | email tool slug `[HUMAN: tool not chosen]`, or `newsletter` | `email` |
| `LI-OUT` (Dave's Waalaxy) | `linkedin` | `outreach` |
| `EM-OUT` | parked, don't use | |

Other social networks get a code only when Dave approves the channel and the brief has its handle (`[HUMAN: official handle]`). Until then there are no examples for them, deliberately.

---

## 2. Examples for every channel

Experiment IDs are the registered ones from `marketing/growth/experiments.md` where a test exists, and `base` for always-on links. Everything in `{braces}` is filled from the list in section 9. All examples are illustrations of the format; each real link is built when its piece is drafted.

### Press (`PRESS`)

| Placement | When | Link |
|---|---|---|
| Press release, on our site and any wire | From L (release is public only once the embargo lifts) | `https://learnt.ai/signup?utm_source=press-release&utm_medium=press&utm_campaign=base_press_all&utm_content=all_gen_story_signup_x_co` |
| Press release, secondary link to the science | From L | `https://learnt.ai/embed-science?utm_source=press-release&utm_medium=press&utm_campaign=base_press_all&utm_content=all_gen_proof_science_x_co` |
| Embargoed pitch, version A (`STORY`), UK outlet | Pitches from about Wed 16 Dec | `https://learnt.ai/?utm_source={outlet-slug}&utm_medium=press&utm_campaign=exp-r1-25_press_uk&utm_content=all_gen_story_site_a_co` |
| Embargoed pitch, version B (`FADE`), US outlet | Same | `https://learnt.ai/embed-science?utm_source={outlet-slug}&utm_medium=press&utm_campaign=exp-r1-25_press_us&utm_content=all_gen_fade_science_b_co` |
| Bylined article, author bio link (David) | From L, when published | `https://learnt.ai/embed-science?utm_source={outlet-slug}&utm_medium=press&utm_campaign=base_press_uk&utm_content=lnd_gen_fade_science_x_dl` |
| Link to the press page in a pitch | From about 16 Dec | `{press-page-url}?utm_source={outlet-slug}&utm_medium=press&utm_campaign=exp-r1-25_press_uk&utm_content=all_gen_story_site_a_co` `[HUMAN: press page URL]` |

Notes: pitches never link to sign-up (it isn't open before L) and never to Book a demo (journalists aren't prospects). Coverage often drops links or tags (`funnel.md`, section 4): press numbers are a floor. Whether wire services keep query strings is `[VERIFY with pr-manager if a wire is chosen]`.

### Paid: LinkedIn ads (`LI-PAID`)

| Placement | When | Link |
|---|---|---|
| EXP-R1-21, control A (`COMPL`), heads of L&D, UK | From L | `https://learnt.ai/signup?utm_source=linkedin&utm_medium=paid-social&utm_campaign=exp-r1-21_li-paid_uk&utm_content=lnd_gen_compl_signup_a_co` |
| EXP-R1-21, variant B (`FADE`) | From L | `...&utm_campaign=exp-r1-21_li-paid_uk&utm_content=lnd_gen_fade_signup_b_co` |
| EXP-R1-22, variant B (`CEO`, same ad) | From L | `https://learnt.ai/signup?utm_source=linkedin&utm_medium=paid-social&utm_campaign=exp-r1-22_li-paid_uk&utm_content=ceo_gen_compl_signup_b_co` (angle = the control or winner of EXP-R1-21) |
| EXP-R1-28, variant B (US) | From L, if run | `...&utm_campaign=exp-r1-28_li-paid_us&utm_content=lnd_gen_compl_signup_b_co` |
| Optional pre-launch demo ad (Dave hasn't decided) | 5 to 11 Jan only | `https://app.learnt.ai/book-a-demo?utm_source=linkedin&utm_medium=paid-social&utm_campaign=exp-r1-{nn}_li-paid_uk&utm_content=lnd_gen_compl_demo_a_co` (`{nn}` from growth-lead's registry; no ID allocated yet) |
| Retargeting | From L | **Gap:** the taxonomy has no way to mark retargeting. Proposal in section 9. |

Campaign Manager names follow taxonomy section 4 (campaign group `R1_LI-PAID_UK`; ad = full upper-case name).

### Paid: Google Ads (`G-PAID`)

| Placement | When | Link |
|---|---|---|
| EXP-R1-23, control A (`PROOF`), compliance ad group | From L | `https://learnt.ai/embed-compliance?utm_source=google&utm_medium=cpc&utm_campaign=exp-r1-23_g-paid_uk&utm_content=risk_comp_proof_signup_a_co&utm_term={keyword}` |
| EXP-R1-23, variant B (`EASE`) | From L | `...&utm_content=risk_comp_ease_signup_b_co&utm_term={keyword}` |
| Always-on health and safety ad group (if funded) | From L | `https://learnt.ai/embed-health-and-safety?utm_source=google&utm_medium=cpc&utm_campaign=base_g-paid_uk&utm_content=ops_hs_fade_signup_x_co&utm_term={keyword}` |

Put the tags in the ad's final URL suffix or tracking template so they apply to every ad in a group `[VERIFY: where paid-media-manager sets them, Google Ads help]`. Google's own click ID (auto-tagging) can sit alongside the UTMs; keep both (taxonomy rule 5). Whether the chosen analytics tool prefers the click ID over the UTMs is `[VERIFY once the tool is chosen]`.

### Organic social: LinkedIn (`LI-ORG`)

| Placement | When | Link |
|---|---|---|
| Founder post, EXP-R1-24 control A (`STORY`), David | Pre-launch | `https://app.learnt.ai/book-a-demo?utm_source=linkedin&utm_medium=social&utm_campaign=exp-r1-24_li-org_all&utm_content=all_gen_story_demo_a_dl` |
| Founder post, EXP-R1-24 variant B (`FEAR-AI`), Aidan | Pre-launch | `https://app.learnt.ai/book-a-demo?utm_source=linkedin&utm_medium=social&utm_campaign=exp-r1-24_li-org_all&utm_content=all_gen_fear-ai_demo_b_ab` |
| Founder launch post | From L | `https://learnt.ai/signup?utm_source=linkedin&utm_medium=social&utm_campaign=base_li-org_all&utm_content=all_gen_story_signup_x_dl` |
| Company page post | From L | `https://learnt.ai/signup?utm_source=linkedin&utm_medium=social&utm_campaign=base_li-org_all&utm_content=all_gen_ease_signup_x_co` |
| Company page post, use case | From L | `https://learnt.ai/embed-cyber-security?utm_source=linkedin&utm_medium=social&utm_campaign=base_li-org_all&utm_content=risk_cyber_fade_site_x_co` |
| Founder profiles (website, Featured, button) | Both | Exactly as taxonomy section 3, "Founder profiles" table. Don't use them until Dave confirms the profiles are live. |

Buffer: the post tag is `EXP_VAR_VOICE` (for example `EXP-R1-24_A_DL`) and `buffer-queue.csv` holds the full link (taxonomy section 4). Whether LinkedIn shortens long links in posts is `[VERIFY: research]`; never use a third-party shortener, which hides the destination.

### Product Hunt (`PH`)

| Placement | When | Link |
|---|---|---|
| Listing website link | L | `https://learnt.ai/signup?utm_source=producthunt&utm_medium=launch-site&utm_campaign=exp-r1-26_ph_all&utm_content=all_gen_ease_signup_a_co` |
| Link in the maker comment (David) | L | `https://learnt.ai/embed-science?utm_source=producthunt&utm_medium=launch-site&utm_campaign=exp-r1-26_ph_all&utm_content=all_gen_proof_science_a_dl` |

EXP-R1-26 is a decision measured on the day, not a split, so variant is `a` throughout. Whether Product Hunt's website field keeps query strings, and whether it adds its own referral parameter, is `[VERIFY: launch-sites.md gap; check the submission form]`. If it strips them, Product Hunt visits arrive as referral traffic from producthunt.com and the "How did you hear" answer `PH`.

### Other launch and review sites (`LS`)

| Placement | When | Link |
|---|---|---|
| Review-site profile website link (example: G2) | From L, only if Dave lists Embed there | `https://learnt.ai/signup?utm_source=g2&utm_medium=launch-site&utm_campaign=base_ls_all&utm_content=all_gen_ease_signup_x_co` |
| Same pattern for each site research recommends | From L | replace `g2` with the slug from section 9 |

Research recommends against Show HN, BetaList and AI tool directories for this launch (`launch-sites.md`). No links are built for them.

### Communities (`COMM`)

Only where a human has read the group's current rules and they allow a link (CLAUDE.md, Rule 4). Several researched groups ban selling or vendors outright (`communities.md`); for those, **no link at all**. Every post discloses Learnt.ai.

| Placement | When | Link |
|---|---|---|
| Value post where links are allowed, Aidan | From L | `https://learnt.ai/embed-science?utm_source={community-slug}&utm_medium=community&utm_campaign=base_comm_all&utm_content=lnd_gen_proof_science_x_ab` |
| Example with a slug filled in | From L | `https://learnt.ai/embed-science?utm_source=r-instructionaldesign&utm_medium=community&utm_campaign=base_comm_all&utm_content=lnd_gen_proof_science_x_ab` (only if the subreddit's mods approve, per its reported rule `[VERIFY]`) |

Community links point to the science page, not sign-up: it gives value first.

### Email (`EMAIL`)

| Placement | When | Link |
|---|---|---|
| Launch email, main button | From L, consented contacts only | `https://learnt.ai/signup?utm_source=newsletter&utm_medium=email&utm_campaign=base_email_all&utm_content=all_gen_vision_signup_x_co` |
| Launch email, science link | From L | `https://learnt.ai/embed-science?utm_source=newsletter&utm_medium=email&utm_campaign=base_email_all&utm_content=all_gen_proof_science_x_co` |

Replace `newsletter` with the tool's slug once Dave picks the tool `[HUMAN]`. Check the email tool doesn't add its own UTMs over ours `[VERIFY when chosen]`.

### Waalaxy outreach (`LI-OUT`, Dave's, outside this team)

The team supplies the rule only. Dave's IDs are `EXP-R1-01` to `-19`.

| Placement | When | Link |
|---|---|---|
| Waalaxy message | Pre-launch | `https://app.learnt.ai/book-a-demo?utm_source=linkedin&utm_medium=outreach&utm_campaign=exp-r1-03_li-out_uk&utm_content=lnd_comp_fade_demo_a_dl` |
| Waalaxy message | From L | `https://learnt.ai/signup?utm_source=linkedin&utm_medium=outreach&utm_campaign=exp-r1-03_li-out_uk&utm_content=lnd_comp_fade_signup_a_dl` |

Waalaxy campaign name = the full upper-case name (`EXP-R1-03_LI-OUT_UK_LND_COMP_FADE_DEMO_A_DL`).

### TidyCal booking link

- **Always** https://app.learnt.ai/book-a-demo, carrying the tags of whatever placement sends the person there (all examples above). Never link straight to a tidycal.com address; it isn't in the brief and would skip the tag pass-through.
- **Links inside TidyCal confirmation and reminder emails:** leave untagged. The person is already attributed; a tag here would only add a misleading latest touch.
- **Follow-ups after a demo** (a human sends the sign-up link): use the plain https://learnt.ai/signup. HubSpot already holds the first touch from the booking, matched on email (see gap G10).

---

## 3. How tags travel: website → booking or sign-up → HubSpot

```
Ad / post / pitch link with UTMs
        │
        ▼
learnt.ai page ──(store first-touch tags in a cookie on .learnt.ai)──┐
        │ visitor clicks Book a demo or Get started free             │
        ▼                                                            │
app.learnt.ai/book-a-demo  or  learnt.ai/signup  ◄── tags forwarded ─┘
        │                              │
        ▼                              ▼
TidyCal booking                  Bubble account created
(tags if passed, plus            (tags saved on the account, only if empty;
 "How did you hear about us?")    sent with account_created)
        │                              │
        └────────► Zapier ◄────────────┘
                     │  split and upper-case the tags (Formatter)
                     ▼
               HubSpot contact, company, deal
               (first-touch fields only if empty)
```

### 3a. Demo bookings (pre-launch main action; secondary from L)

| Step | What happens | Owner | Status |
|---|---|---|---|
| 1 | Visitor lands with tags. The site stores them on arrival, first touch only, in a cookie readable on both learnt.ai and app.learnt.ai (domain `.learnt.ai`). | `[HUMAN: web owner]` | `[VERIFY: is learnt.ai the same Bubble app as app.learnt.ai? Bubble spec, "Things to confirm"]` |
| 2 | Book a demo buttons on learnt.ai go to app.learnt.ai/book-a-demo **with the stored tags forwarded** (not new tags). | `[HUMAN: web owner]` | not built |
| 3 | The Book a demo page passes the tags into TidyCal. Option A: TidyCal keeps query parameters on the booking and in its Zapier data. Option B: tags pre-fill a booking question. | `[HUMAN]`, test below | `[VERIFY: does TidyCal keep URL parameters or pre-fill questions? Is book-a-demo a Bubble page embedding TidyCal, or a redirect?]` |
| 4 | Required booking question "How did you hear about us?" with the fixed options in taxonomy section 3. Always on, whatever step 3 finds. | `[HUMAN: TidyCal owner]` | not built |
| 5 | Zap: TidyCal new booking → HubSpot create or update contact (match on email) → set Demo status = Booked, Demo date, How heard, Lawful basis = Consent, Launch timing, Round → write first-touch fields only if empty → create deal at **Demo booked** with Source experiment copied from the contact → Teams alert. | `automation-architect` drafts, `[HUMAN]` builds | **No spec exists yet (gap G1)** |
| 6 | Zaps for cancelled and rescheduled bookings → Demo status Cancelled or Rebooked. | `automation-architect` | No spec yet (G1) |
| 7 | After the call, a human sets Demo status = Held and moves the deal to **Demo held**. | `[HUMAN]` | as hubspot-properties.md |

If neither tags nor a "How did you hear" answer exist, the taxonomy sets First-touch channel to `WEB`. What goes in First-touch experiment then is undefined (gap G9).

### 3b. Sign-ups (from L)

As `bubble-to-zapier.md`, steps 4 and 5, with these clarifications:

| Step | What happens | Owner | Status |
|---|---|---|---|
| 1 | Same first-touch storage as 3a, step 1. | `[HUMAN: web owner]` | not built |
| 2 | Get started free buttons forward the stored tags to https://learnt.ai/signup (forwarding, not tagging: taxonomy rule 6 still holds). | `[HUMAN]` | not built |
| 3 | Bubble saves the four tags on the account, only if empty, and sends them with `account_created`. | `[HUMAN: Bubble]` | spec exists |
| 4 | Zapier splits and upper-cases them (3c) and writes HubSpot. | `automation-architect`, `[HUMAN]` | **split step not specced (G4)** |
| 5 | A pre-launch booker who signs up after L keeps their December first touch, provided they use the same email (G10). | | |

### 3c. The Zapier mapping (to add to the automation specs)

| HubSpot property | Rule | Example in → out |
|---|---|---|
| `embed_utm_source`, `_medium`, `_campaign`, `_content` | Raw, lower case as received. Only if empty. | `exp-r1-21_li-paid_uk` → same |
| `embed_first_experiment` | `utm_campaign` split on `_`, part 1, upper case. Only if empty. | `exp-r1-21_li-paid_uk` → `EXP-R1-21`; `base_press_all` → `BASE` |
| `embed_first_channel` | Part 2, upper case. Only if empty. If no tags: the "How did you hear" code. If neither: `WEB`. | → `LI-PAID` |
| `embed_market` (proposed, not yet created) | Part 3, upper case | → `UK` |
| `embed_latest_experiment` | Part 1, upper case, every touch | → `EXP-R1-21` |
| `embed_audience` | `utm_content` part 1, upper case; `ALL` → leave blank | `lnd_gen_...` → `LND` |
| `embed_use_cases` | `utm_content` part 2, upper case; skip `GEN`; add, don't replace | `risk_comp_...` → add `COMP` |
| `embed_round` | The `R{n}` inside part 1; for `BASE`, the round by date | → `R1` |
| Deal `embed_deal_experiment` | Copied from `embed_first_experiment` when the deal is created | → `EXP-R1-21` |

"Only if empty" needs a HubSpot lookup step before the update, because "Create or update contact" overwrites whatever it is given `[VERIFY: Zapier HubSpot action behaviour]`.

---

## 4. Conversion events

Every event below is a proposal. None is confirmed as existing. Bubble events are those in `bubble-to-zapier.md`; analytics events depend on the tool Dave picks.

| # | Event | Funnel stage (`funnel.md`) | Fires when | Recorded in | When used | Confirmation |
|---|---|---|---|---|---|---|
| 1 | `page_view` (with UTMs) | 3 Visits | Any learnt.ai or app.learnt.ai page loads | Analytics | Both | `[HUMAN: confirm event exists in product/analytics]` |
| 2 | `demo_cta_click` | between 3 and 4a | A Book a demo button is clicked (record which page) | Analytics | Both | `[HUMAN: confirm event exists in product/analytics]` |
| 3 | `demo_booked` | 4a Demo booked | TidyCal booking confirmed | TidyCal → Zapier → HubSpot; analytics via a confirmation page (G8) | Both | `[HUMAN: confirm event exists in product/analytics]` |
| 4 | `signup_cta_click` | between 3 and 4b | A Get started free button is clicked | Analytics | From L | `[HUMAN: confirm event exists in product/analytics]` |
| 5 | `signup_started` | between 3 and 4b | The sign-up form is opened or first field completed | Analytics (no Bubble event exists, G6) | From L | `[HUMAN: confirm event exists in product/analytics]` |
| 6 | `account_created` | 4b Signed up | A new Embed account and owner are created | Bubble → Zapier → HubSpot; analytics via a confirmation page (G8) | From L | `[HUMAN: confirm event exists in product/analytics]` |
| 7 | `users_added` (first person added beyond the owner) | Activation step 1 | The account's user count first reaches 2 | Bubble (proposed milestone, G5) | From L | `[HUMAN: confirm event exists in product/analytics]` |
| 8 | `users_milestone` (5, 20, 25, 26) | Activation; 25 = free allowance used; 26 = paid band | As Bubble spec | Bubble → HubSpot | From L | `[HUMAN: confirm event exists in product/analytics]` |
| 9 | `content_generated` | Activation step 2 | First content set generated | Bubble → HubSpot | From L | `[HUMAN: confirm event exists in product/analytics]` |
| 10 | `content_assigned` | Activation step 3 | First content set assigned to a group | Bubble → HubSpot | From L | `[HUMAN: confirm event exists in product/analytics]` |
| 11 | `went_live` | 6 Live (step 4, go live) | First person answers their first practice question | Bubble → HubSpot | From L | `[HUMAN: confirm event exists in product/analytics]` |
| 12 | `plan_changed` | 7 Paid | Free to paid, or billing changes | Bubble → HubSpot | From L | `[HUMAN: confirm event exists in product/analytics]` |
| 13 | `science_click` | supporting | A See the science link is clicked from another page | Analytics | Both | `[HUMAN: confirm event exists in product/analytics]` |

Rules: events 7 to 12 carry counts and the account owner only, never the people the customer adds (Bubble spec, rule one). The main conversion for ads is event 6 from L, and event 3 before L.

---

## 5. What each channel needs

`paid-media-manager` hasn't written requests yet (`marketing/paid/` is empty). This is the expected list; it is replaced by their request when it arrives.

| Channel | Needs on the site | Conversions to report back to the platform | Notes |
|---|---|---|---|
| `LI-PAID` | LinkedIn's site tag (Insight Tag) on learnt.ai and app.learnt.ai `[VERIFY: name and install, LinkedIn Help]` | `demo_booked` (pre-launch test, if run), `account_created` | Needed for retargeting (budget line in `launch-plan.md`, section 8) and for cost per sign-up in Campaign Manager. Requires consent handling (G11). |
| `G-PAID` | Google tag with Google Ads conversion tracking `[VERIFY: Google Ads help]`; auto-tagging on | `account_created`; `demo_booked` as secondary | Same consent point. |
| `PH` | Nothing on site beyond analytics | none | Check whether the listing link keeps tags (section 2). |
| `LS` (review sites) | Nothing on site | none | One tagged link per profile. |
| `PRESS` | Press page URL `[HUMAN]`; analytics on it | none | Referral visits by outlet domain are the main measure. |
| `COMM` | Nothing | none | Many communities allow no links: rely on "How did you hear". |
| `LI-ORG`, `EMAIL`, `LI-OUT` | Nothing beyond analytics and first-touch storage | none | |

Both ad pixels fire in the browser. Bubble's sign-up event fires from the back end, so the pixels need **a page the person lands on after signing up, and one after booking**, to fire on (G8).

---

## 6. Analytics stack

`[HUMAN: which analytics tool]`. Needed by Thu 10 Dec, because pre-launch pages are due live on Mon 14 Dec and pitches go about Wed 16 Dec. Without it, December visits can't be counted by source.

What the tool must do (requirements, not a recommendation of any product):

1. Report visits by `utm_campaign` and `utm_content`, as counts, exportable weekly (`funnel.md`, section 3).
2. Track visitors across learnt.ai and app.learnt.ai as one visit `[VERIFY: cross-subdomain set-up for the chosen tool]`.
3. Record the custom events in section 4 (at least 2, 4, 5 and 13; 3 and 6 via confirmation pages).
4. Work with a cookie-consent banner if one is required (G11).
5. Support the split test for EXP-R1-20, or sit alongside the tool that does (already flagged).

Options a human might weigh: HubSpot's own tracking code (already in the stack; fills HubSpot's built-in Original source), a general web analytics tool, or a privacy-focused one. What each does, and its cost, is `[VERIFY: research, once Dave shortlists]`.

---

## 7. Gaps against the existing automation specs

For `automation-architect` (bounded task, as `launch-plan.md` section 9 allows) and `growth-lead`. Each is also in `marketing/flags.md` where a human must decide.

| # | Gap | Where | Proposed fix | Owner |
|---|---|---|---|---|
| G1 | No TidyCal → HubSpot zap spec exists. `hubspot-properties.md` refers to "TidyCal zaps" but none is written: new booking, cancellation, reschedule. | `marketing/automation/` | Spec as section 3a, steps 5 and 6. | `automation-architect` |
| G2 | Unknown whether app.learnt.ai/book-a-demo passes tags to TidyCal and whether TidyCal keeps them. | Taxonomy; flags | Test in section 8 by Fri 11 Dec. | `[HUMAN]` |
| G3 | Tags must survive the move from learnt.ai to app.learnt.ai and to /signup. The Bubble spec stores them in custom states or a cookie, but not across subdomains. | `bubble-to-zapier.md`, step 4 | Cookie on `.learnt.ai`; buttons forward stored tags. Depends on whether the website is the same Bubble app. | `[HUMAN: web owner]`, `automation-architect` |
| G4 | Splitting `utm_campaign` and `utm_content` into HubSpot fields, upper-casing, and "only if empty" aren't in any zap spec. | `bubble-to-zapier.md`, step 5 | Formatter steps and a lookup, per section 3c. | `automation-architect` |
| G5 | Brief step 1 is "Add users… It can be just you to begin with." The first `users_milestone` is 5, so a team that adds one or two people shows no activation step 1. | `bubble-to-zapier.md` | Add a milestone at 2 (first person beyond the owner). | `[HUMAN]` decides; `automation-architect` |
| G6 | No `signup_started` event, so drop-off on the sign-up form can't be seen. | Bubble spec | Analytics event on the sign-up page (no data leaves to HubSpot). | `[HUMAN]` |
| G7 | EXP-R1-20 (headline test) runs on `WEB` traffic, which carries no tag, so the variant a sign-up saw isn't recorded. | Experiments; Bubble spec | Store `page_variant` (A, B, C) with the first-touch tags and send it with `account_created`; HubSpot P2 property `embed_page_variant` (proposal). Or use the split tool's own reporting. | `growth-lead`, `automation-architect` |
| G8 | Ad pixels and analytics need a browser page after sign-up and after booking. | Site, TidyCal | A "you're signed up" page in Bubble and a "booking confirmed" page that TidyCal redirects to `[VERIFY: TidyCal redirect option]`. | `[HUMAN: web owner]` |
| G9 | When there are no tags and no "How did you hear" answer, First-touch experiment has no rule. | Taxonomy section 5 | Leave blank and report as "no experiment" (a line on the dashboard). Growth-lead to confirm. | `growth-lead` |
| G10 | Bookings and sign-ups match in HubSpot on email. If someone books with one email and signs up with another, the December first touch is lost. | Bubble and TidyCal zaps | Accept as a known limit; the human taking the demo can merge contacts. | `[HUMAN]` |
| G11 | Ad tags and most analytics set non-essential cookies. UK rules on cookie consent (PECR) may require a consent banner before they load. | Site | `[VERIFY: research on PECR and ICO cookie guidance]`; `[HUMAN: legal decision and banner]`. | `market-researcher`, `[HUMAN]` |
| G12 | `utm_term` (Google keyword) isn't in the Bubble payload or HubSpot. | Bubble spec; HubSpot | Optional P3 `embed_utm_term`. Useful to feed real search terms back into `keyword-map.md`. | `automation-architect` |
| G13 | HubSpot channel dropdown lacks `LS`; audience lacks `ALL` handling; no Market property. | `hubspot-properties.md` | Already flagged by growth-lead; this plan depends on it. | `[HUMAN]` |

---

## 8. Pre-launch test checklist

Use test IDs `EXP-R0-00` only, and delete the test records afterwards (taxonomy, R0).

**By Fri 11 Dec (before pre-launch pages go live on Mon 14 Dec)**

- [ ] Analytics tool chosen and installed on learnt.ai and app.learnt.ai `[HUMAN]`
- [ ] Open `https://learnt.ai/?utm_source=test&utm_medium=test&utm_campaign=exp-r0-00_web_all&utm_content=all_gen_story_site_x_co`; the visit appears in analytics with those tags
- [ ] Click Book a demo from that page; the tags are still on (or forwarded to) app.learnt.ai/book-a-demo
- [ ] Make a test booking; check whether the tags appear on the TidyCal booking and in the Zapier test data (closes G2)
- [ ] "How did you hear about us?" is required and shows the taxonomy's options
- [ ] The HubSpot test contact has Demo status = Booked, Demo date, How heard, First-touch experiment `EXP-R0-00`, First-touch channel, and a deal at Demo booked with Source experiment
- [ ] A second booking from the same email with different tags leaves the first-touch fields unchanged and updates Latest experiment
- [ ] Cancel the booking; Demo status = Cancelled
- [ ] Teams alert arrives in the internal channel only
- [ ] Delete the test contact, company, deal and booking

**By Fri 18 Dec (before the break), if sign-up can be opened in a test mode**

- [ ] Sign up a test account via `https://learnt.ai/signup?utm_source=test&utm_medium=test&utm_campaign=exp-r0-00_web_all&utm_content=all_gen_ease_signup_x_co`; `account_created` reaches HubSpot with the split fields
- [ ] Land on the home page with tags, browse two pages, then sign up; the first-touch tags survive
- [ ] Add 25 test people; milestones fire once each, and **no test person's name or email reaches Zapier**
- [ ] Generate, assign, answer one question; `content_generated`, `content_assigned` and `went_live` fire once each
- [ ] Confirmation pages fire analytics and, once installed, the ad tags

**Mon 11 Jan (day before L)**

- [ ] Every link recorded in an approved piece is clicked once; tags survive to the landing page (taxonomy checklist)
- [ ] Every launch-day link uses `signup`, every pre-launch link still live uses `demo`
- [ ] No link contains a name, a date or upper case
- [ ] LinkedIn and Google conversions show as active in each platform `[HUMAN: ad account owner]`
- [ ] Repeat the end-to-end sign-up test on the live sign-up route, then delete the test records

---

## 9. Proposed additions for growth-lead to accept into the taxonomy

Nothing here is used until growth-lead adds it to `marketing/growth/taxonomy.md`.

1. **Slug rule:** lower case, words joined by `-`, the organisation's or site's own name, never a person's name. Reddit groups as `r-{name}`.
2. **Launch-site slugs** (from `launch-sites.md`): `g2`, `capterra`, `trustradius`, `elearningindustry`, `saashub`, `alternativeto`. Only for sites Dave approves.
3. **Community slugs** (from `communities.md`): `ld-shakers`, `cipd-community`, `shrm`, `hacking-hr`, `linked-hr`, `r-humanresources`, `r-instructionaldesign`, `r-sales`, `r-cybersecurity`, `iosh`, `irm`. A slug existing doesn't mean posting is allowed: several of these ban selling.
4. **Outlet slugs:** built by `pr-manager` from the media list using rule 1 (for example the publication's name), recorded next to each outlet in `marketing/press/`.
5. **Retargeting:** give each retargeting campaign its own experiment ID in the registry (or a `BASE` line), and keep `AUD` as `ALL`. The alternative, a new slot, would break the nine-slot rule, so it isn't proposed.
6. **No-attribution rule** for First-touch experiment (G9).
7. **Page variant** for EXP-R1-20 (G7).
8. **Test channel:** the examples in section 8 use `web` as the channel in an `exp-r0-00` link purely for testing. `WEB` must never appear on a real link (taxonomy rule 6).
