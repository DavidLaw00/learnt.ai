Purpose: The single set of codes and naming rules for experiment IDs, UTM tags, ad, email, Buffer and Waalaxy names, TidyCal and HubSpot sources, so every result joins up by experiment ID.
Audience: Internal (Dave, the whole team, and Dave's own outreach)
Channel / placement: All channels
Brief sections used: Audience, Use cases, Hopes and fears, The problem Embed solves, Proof, Embed at a glance, Our story, Calls to action (including "Before launch"), Key links
Research used: none yet. Tool behaviour marked [VERIFY]
Experiment: none (tracking backbone for every experiment)
Launch timing: both
Status: draft (for Dave's approval in the daily review)

# Growth taxonomy

One rule above all: **the same codes, in the same order, everywhere.** Upper case in names and HubSpot; lower case in URLs.

The message-angle codes are provisional: `marketing/launch-plan.md` and the strategist's message house don't exist yet. When they do, angles map one-to-one to its pillars and this file is updated, never the other way round.

---

## 1. Codes

### Audience (`AUD`), from the brief's audience table

| Code | Who |
|---|---|
| `CEO` | CEO, MD or senior leader (primary) |
| `LND` | Head of L&D (primary) |
| `RISK` | Risk, compliance or assurance lead |
| `OPS` | Operations leader |
| `EMP` | Employees (launch and internal comms only) |
| `ALL` | Mixed or untargeted (press, Product Hunt, founder profiles, most organic posts) |

### Use case (`UC`)

| Code | Use case | Page |
|---|---|---|
| `COMP` | Compliance | /embed-compliance |
| `HS` | Health and safety | /embed-health-and-safety |
| `CYBER` | Cyber security | /embed-cyber-security |
| `SALES` | Sales and product | /embed-sales |
| `LEAD` | Leadership | /embed-leadership |
| `CULT` | Culture and values | /embed-culture-and-values |
| `GEN` | General, no single use case | |

### Message angle (`ANGLE`), provisional until the message house exists

| Code | Angle | Brief source |
|---|---|---|
| `FEAR-AI` | Name an AI fear, answer it with hope and an action | Hopes and fears |
| `FADE` | Knowing fades | The problem: "Knowing fades"; Tatel & Ackerman, 2025 |
| `COMPL` | Completion isn't capability; your LMS records it happened, Embed shows whether it stuck | The problem; Messaging |
| `BLIND` | Leaders can't see gaps until something goes wrong | The problem: "Leaders are flying blind"; Message by job |
| `PROOF` | Backed by science | Proof: the science |
| `EASE` | About 20 minutes to set up, no more than 3 minutes a week, First 25 users free (post-launch only) | Embed at a glance |
| `STORY` | The founders: people-development people who know AI from the inside, and chose people | Our story |
| `VISION` | Human capability grows alongside AI | Vision |

### Channel (`CH`)

| Code | Channel | Run by |
|---|---|---|
| `PRESS` | Press: release, pitches, earned coverage | PR and marketing team |
| `PH` | Product Hunt | PR and marketing team |
| `LS` | Other launch sites (list from research) | PR and marketing team |
| `COMM` | Communities and groups (never the AI Community of Practice) | PR and marketing team |
| `LI-ORG` | Organic LinkedIn: company page posts, founder posts and founder profiles | PR and marketing team |
| `LI-PAID` | LinkedIn ads | PR and marketing team |
| `G-PAID` | Google Ads | PR and marketing team |
| `EMAIL` | Marketing email (newsletter, launch email; tool not chosen yet) | PR and marketing team |
| `WEB` | Own website, organic search and direct. Never put on a UTM (see rule 6) | PR and marketing team |
| `REFERRAL` | Word of mouth, untracked links from other sites | Assigned in HubSpot only |
| `LI-OUT` | LinkedIn outreach via Waalaxy | **Dave, outside this team** |
| `EM-OUT` | Cold email. **Parked: don't use** | **Dave, outside this team** |

Other social networks get a code only when a channel is approved and its handle is in the brief (`[HUMAN: official handle]`).

### Voice (`VOICE`): whose account or name it comes from

| Code | Who |
|---|---|
| `DL` | David Law |
| `AB` | Aidan Brooks |
| `CO` | Learnt.ai company (company page, ads, press release, website, Product Hunt listing) |

### Market (`MKT`)

| Code | Meaning |
|---|---|
| `UK` | Targeted at the UK |
| `US` | Targeted at the US (copy stays British English and pounds; see the brief's open questions) |
| `ALL` | Not targeted by country (organic, press release, Product Hunt) |

### Offer or call to action (`OFFER`)

| Code | Action | Link | When |
|---|---|---|---|
| `DEMO` | Book a demo | https://app.learnt.ai/book-a-demo | Main action pre-launch; secondary from 12 Jan |
| `SIGNUP` | Get started free | https://learnt.ai/signup | From 12 Jan only |
| `SCIENCE` | See the science | https://learnt.ai/embed-science | Content, sceptical readers |
| `CONTENT` | Read a piece (blog post, article) | https://learnt.ai/news/... | Content |
| `SITE` | General visit to a page (home, use-case page) | https://learnt.ai/... | Profiles, press boilerplate |

### Variant (`VAR`)

`A` = control, `B`, `C` = variants. `X` = not part of a test (always-on links).

### Round (`R1`, `R2` …) `[HUMAN: confirm windows]`

Rounds are calendar windows shared by everyone, including Dave's outreach.

| Round | Window | Notes |
|---|---|---|
| `R0` | n/a | Tests of the tracking only (for example `EXP-R0-00` in `marketing/automation/bubble-to-zapier.md`). Delete these records after testing |
| `R1` | Mon 7 Dec 2026 to Fri 22 Jan 2027, excluding the dead zone (about Sat 19 Dec to Sun 3 Jan `[VERIFY with research]`) | The launch round. Two phases: **pre-launch** (to Mon 11 Jan, Book a demo) and **launch** (Tue 12 to Fri 22 Jan, Get started free). Longer than two weeks because of the break; no experiment may span the 12 January switch, because the call to action changes |
| `R2` | Mon 25 Jan to Fri 5 Feb 2027 | Then two-week rounds `[HUMAN: confirm length; flagged]` |

### Experiment ID

`EXP-R{round}-{nn}`, for example `EXP-R1-23`. One ID per experiment, shared by all its variants (the variant is `VAR`).

- `EXP-R{n}-01` to `-19`: reserved for Dave's outreach (`LI-OUT`, `EM-OUT`), so his IDs never clash with the team's. `[HUMAN: Dave, if your Round 1 outreach already uses other IDs, tell the growth lead and they'll be logged as-is]`
- `EXP-R{n}-20` to `-99`: PR and marketing team, allocated only in `marketing/growth/experiments.md`.
- `BASE`: always-on links that aren't in a test (founder profiles, press boilerplate, website footer). Reported as their own line, so you can see the baseline.

---

## 2. The full name

Every tracked thing has one full name, built in this order:

```
EXP _ CH _ MKT _ AUD _ UC _ ANGLE _ OFFER _ VAR _ VOICE
EXP-R1-21_LI-PAID_UK_LND_GEN_FADE_SIGNUP_B_CO
```

- `_` separates slots; `-` only appears inside a code. All nine slots, every time, so tools can split it.
- The UTM tags are the same name, in lower case, split in two (below). Ads, Buffer, email and Waalaxy names use it in upper case.

## 3. UTM rules (to be agreed with `seo-conversion-specialist`)

| Parameter | Rule | Example |
|---|---|---|
| `utm_source` | The platform, lower case (table below) | `linkedin` |
| `utm_medium` | The type of traffic (table below) | `paid-social` |
| `utm_campaign` | Slots 1 to 3: `exp_ch_mkt` | `exp-r1-21_li-paid_uk` |
| `utm_content` | Slots 4 to 9: `aud_uc_angle_offer_var_voice` | `lnd_gen_fade_signup_b_co` |
| `utm_term` | Google Ads keyword only (`{keyword}`); otherwise leave out | |

1. **Lower case only**, no spaces, only letters, numbers, `-` and `_`. Analytics tools treat `LinkedIn` and `linkedin` as different sources.
2. **UTMs are public.** Anyone can read them in the address bar. Never put names, emails, company names, internal notes or dates (including the launch date) in a UTM.
3. **One link per placement.** Build it once, record it with the piece, and reuse it.
4. **Keep the first touch.** The website and sign-up must store UTMs on arrival and keep them to sign-up (see `marketing/automation/bubble-to-zapier.md`, step 4).
5. **Ads:** LinkedIn and Google may add their own click IDs too; keep the UTMs as well, so HubSpot and the sign-up see them. How each platform appends parameters is `[VERIFY with research / paid-media-manager]`.
6. **Never tag internal links** (a blog post linking to the sign-up page on the same site). It overwrites the real source. On-site traffic is `WEB`.
7. **The AI Community of Practice link (learnt.ai/join-the-community) is never tagged** as an Embed channel. It isn't a route to selling Embed.

### Source and medium by channel

| Channel | `utm_source` | `utm_medium` |
|---|---|---|
| `PRESS` | `press-release`, or the outlet's slug from `marketing/press/` for links given to one outlet (e.g. `{outlet-slug}`) | `press` |
| `PH` | `producthunt` | `launch-site` |
| `LS` | the site's slug from `marketing/research/` (e.g. `{site-slug}`) | `launch-site` |
| `COMM` | the community's slug from `marketing/research/` (e.g. `{community-slug}`) | `community` |
| `LI-ORG` posts | `linkedin` | `social` |
| `LI-ORG` founder profiles | `linkedin` | `profile` |
| `LI-PAID` | `linkedin` | `paid-social` |
| `G-PAID` | `google` | `cpc` |
| `EMAIL` | `{email-tool-slug}` `[HUMAN: tool not chosen]`, or `newsletter` | `email` |
| `LI-OUT` (Dave) | `linkedin` | `outreach` |
| `EM-OUT` (parked) | `email` | `outreach` |

How these fall into an analytics tool's default channel groups is `[VERIFY once the analytics tool is chosen; flagged]`.

### Worked examples

Pre-launch links use `DEMO`; launch links (from 12 January) use `SIGNUP`. Experiment numbers here are examples; real ones come from the registry.

| Channel | When | Full link |
|---|---|---|
| `PRESS` release | From L | `https://learnt.ai/signup?utm_source=press-release&utm_medium=press&utm_campaign=base_press_all&utm_content=all_gen_story_signup_x_co` |
| `PRESS` pitch, one outlet | Embargoed pitch | `https://learnt.ai/embed-science?utm_source={outlet-slug}&utm_medium=press&utm_campaign=exp-r1-25_press_uk&utm_content=all_gen_fade_science_b_co` |
| `PH` listing | L | `https://learnt.ai/signup?utm_source=producthunt&utm_medium=launch-site&utm_campaign=exp-r1-26_ph_all&utm_content=all_gen_ease_signup_a_co` |
| `LS` | From L | `https://learnt.ai/signup?utm_source={site-slug}&utm_medium=launch-site&utm_campaign=base_ls_all&utm_content=all_gen_ease_signup_x_co` |
| `COMM` | When rules allow a link | `https://learnt.ai/embed-science?utm_source={community-slug}&utm_medium=community&utm_campaign=base_comm_all&utm_content=lnd_gen_proof_science_x_ab` |
| `LI-ORG` founder post | Pre-launch | `https://app.learnt.ai/book-a-demo?utm_source=linkedin&utm_medium=social&utm_campaign=exp-r1-24_li-org_all&utm_content=all_gen_story_demo_a_dl` |
| `LI-ORG` company post | From L | `https://learnt.ai/signup?utm_source=linkedin&utm_medium=social&utm_campaign=base_li-org_all&utm_content=all_gen_ease_signup_x_co` |
| `LI-PAID` | From L | `https://learnt.ai/signup?utm_source=linkedin&utm_medium=paid-social&utm_campaign=exp-r1-21_li-paid_uk&utm_content=lnd_gen_fade_signup_b_co` |
| `G-PAID` | From L | `https://learnt.ai/embed-compliance?utm_source=google&utm_medium=cpc&utm_campaign=exp-r1-23_g-paid_uk&utm_content=risk_comp_proof_signup_a_co&utm_term={keyword}` |
| `EMAIL` | From L | `https://learnt.ai/signup?utm_source=newsletter&utm_medium=email&utm_campaign=base_email_all&utm_content=all_gen_vision_signup_x_co` |
| `LI-OUT` (Dave) | Pre-launch | `https://app.learnt.ai/book-a-demo?utm_source=linkedin&utm_medium=outreach&utm_campaign=exp-r1-03_li-out_uk&utm_content=lnd_comp_fade_demo_a_dl` |

### Founder profiles (replaces the tags proposed in `marketing/social/founder-profiles.md`)

The proposed `utm_campaign=founder-dl` / `founder-ab` are replaced by the scheme below, so profile traffic joins up with everything else. The voice slot (`dl` or `ab`) keeps David's and Aidan's links apart, as the original proposal intended. `social-media-manager` should update that file to match.

| Placement | Pre-launch | From Tue 12 Jan 2027 |
|---|---|---|
| Contact info: website (David) | `https://learnt.ai/?utm_source=linkedin&utm_medium=profile&utm_campaign=base_li-org_all&utm_content=all_gen_story_site_x_dl` | same |
| Contact info: website (Aidan) | same, ending `_ab` | same |
| Featured 1 (David) | `https://app.learnt.ai/book-a-demo?utm_source=linkedin&utm_medium=profile&utm_campaign=base_li-org_all&utm_content=all_gen_story_demo_x_dl` | `https://learnt.ai/signup?utm_source=linkedin&utm_medium=profile&utm_campaign=base_li-org_all&utm_content=all_gen_story_signup_x_dl` |
| Featured 1 (Aidan) | same, ending `_ab` | same, ending `_ab` |
| Featured 2, science (David) | `https://learnt.ai/embed-science?utm_source=linkedin&utm_medium=profile&utm_campaign=base_li-org_all&utm_content=all_gen_proof_science_x_dl` | same |
| Featured 2, science (Aidan) | same, ending `_ab` | same |
| About text and experience description | Plain links as written (LinkedIn may not make them clickable `[VERIFY]`), no UTM | same |
| Featured 4, AI Community of Practice (Aidan) | `https://learnt.ai/join-the-community`, untagged | same |
| Custom button, if used | the Featured 1 link for that founder | the Featured 1 link for that founder |

### TidyCal demo link and sign-up link

- **Demo:** https://app.learnt.ai/book-a-demo, plus the UTMs above. Whether that page passes query parameters through to TidyCal, and whether TidyCal keeps them on the booking and sends them to Zapier, is `[VERIFY: test a booking with ?utm_campaign=exp-r0-00 and check the TidyCal booking and the zap data]`.
- **Fallback, always on:** a required TidyCal booking question, "How did you hear about us?", with fixed options that map to channel codes. The zap writes the code to `embed_how_heard`.

| Option shown | Code |
|---|---|
| A LinkedIn post from David or Aidan | `LI-ORG` |
| A LinkedIn post from Learnt.ai | `LI-ORG` |
| A LinkedIn ad | `LI-PAID` |
| Google | `G-PAID` or `WEB` (check against UTMs) |
| A news article or publication | `PRESS` |
| Product Hunt | `PH` |
| Another launch site | `LS` |
| An online community or group | `COMM` |
| An email or newsletter from Learnt.ai | `EMAIL` |
| A message from David or Aidan | `LI-OUT` |
| Someone recommended you | `REFERRAL` |
| Other | `OTHER` |

- **Sign-up:** https://learnt.ai/signup, plus the UTMs above. The Bubble app stores them on the account (only if empty) and sends them with `account_created`.

## 4. Names in each tool

| Tool | Object | Rule | Example |
|---|---|---|---|
| LinkedIn Campaign Manager | Campaign group | `R{n}_LI-PAID_{MKT}` | `R1_LI-PAID_UK` |
| | Campaign | full name up to `OFFER` (slots 1 to 7) | `EXP-R1-21_LI-PAID_UK_LND_GEN_FADE_SIGNUP` |
| | Ad | full name | `EXP-R1-21_LI-PAID_UK_LND_GEN_FADE_SIGNUP_B_CO` |
| Google Ads | Campaign | `EXP_G-PAID_MKT` | `EXP-R1-23_G-PAID_UK` |
| | Ad group | `AUD_UC` | `RISK_COMP` |
| | Ad | `ANGLE_OFFER_VAR` | `PROOF_SIGNUP_A` |
| Buffer | Post tag `[VERIFY: Buffer tags feature and length limit]` | `EXP_VAR_VOICE` | `EXP-R1-24_A_DL` |
| | `buffer-queue.csv` | columns `experiment_id`, `variant`, `voice`, `link` (full UTM link) | |
| Email tool | Campaign or email | full name | `BASE_EMAIL_ALL_ALL_GEN_VISION_SIGNUP_X_CO` |
| Waalaxy (Dave) | Campaign | full name | `EXP-R1-03_LI-OUT_UK_LND_COMP_FADE_DEMO_A_DL` |
| Press | Pitch version in `marketing/press/` | `EXP_VAR` in the file header | `EXP-R1-25_B` |
| Drafts | Header line "Experiment:" | experiment ID, variant and the variable tested | `EXP-R1-21, variant B, message` |

## 5. HubSpot source fields

Matches `marketing/automation/hubspot-properties.md`.

| HubSpot property | Filled from | Rule |
|---|---|---|
| `embed_utm_source`, `_medium`, `_campaign`, `_content` | Bubble sign-up zap; TidyCal zap if UTMs pass `[VERIFY]` | Raw, first touch, never overwritten |
| `embed_first_experiment` | `utm_campaign`, split on `_`, first part, upper case | `EXP-R1-21` or `BASE`. Never overwritten |
| `embed_first_channel` | `utm_campaign`, second part, upper case. If no UTMs: the "How did you hear" code; if neither: `WEB` | Never overwritten |
| `embed_latest_experiment` | Same as first experiment, from the latest touch | Overwritten each time |
| `embed_audience` | `utm_content`, first part. `ALL` → leave blank and set by hand after a call | |
| `embed_use_cases` | `utm_content`, second part (skip `GEN`) | Added to, not replaced |
| `embed_round` | The `R{n}` inside the experiment ID; for `BASE`, the round by date | |
| `embed_how_heard` | TidyCal booking question | |
| Deal: `embed_deal_experiment` | Copied from `embed_first_experiment` when the deal is created | |

Gaps for `automation-architect` (flagged): add `LS` to the channel dropdown and `ALL` handling for audience; consider a P2 contact property **Market** (`embed_market`: UK, US, ALL) from `utm_campaign` part three.

## 6. Checklist before any link goes live

- [ ] Experiment ID exists in `marketing/growth/experiments.md` (or it's `BASE`)
- [ ] All nine slots filled, lower case in the URL
- [ ] Offer matches launch timing: `DEMO` before 12 Jan, `SIGNUP` from 12 Jan
- [ ] Link is from the brief's link table
- [ ] Clicked once, and the UTMs survive to the landing page
