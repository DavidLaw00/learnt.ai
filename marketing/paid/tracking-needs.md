Purpose: What paid media needs from `seo-conversion-specialist` (and, through them, `automation-architect`, `growth-lead` and the web owner) before ads go live: conversion events, UTM convention, ad tags, retargeting audiences, reporting and tests. Replaces the "expected list" in `marketing/seo/tracking-plan.md` section 5.
Audience: internal (`seo-conversion-specialist`, `growth-lead`, `automation-architect`, Dave as web and ad account owner). Campaigns target the brief's CEO, Head of L&D, Risk and Operations rows.
Channel / placement: LinkedIn Ads, Google Ads; learnt.ai, app.learnt.ai, TidyCal, Bubble sign-up (Dave's), HubSpot
Brief sections used: Calls to action (including "Before launch"), Key links, Use cases, Getting started (four steps)
Research used: `marketing/research/ad-platforms.md` (checked 2026-12-05). Tag names, consent rules and platform conversion settings aren't in research, so they're `[VERIFY]`; all are in `flags.md` (brand-reviewer paid pack, items for `market-researcher`): TidyCal redirect, conversion counting, attribution windows, tag names and install method, retargeting URL rules.
Experiment: measurement for EXP-R1-21, -22, -23, -28 and `BASE` paid placements
Launch timing: both
Status: ready for human

# Tracking needs: paid media

The team doesn't touch Bubble, the website or Waalaxy (CLAUDE.md). Every site change below is a request to Dave as web owner, routed through `seo-conversion-specialist`. Every tool change is done by a human.

## 1. Conversion events

Using the event names in `tracking-plan.md` section 4. "Platform" means sent to LinkedIn and Google Ads as a conversion.

| Priority | Event | Role in paid | Platform conversion? | Needed by | Depends on |
|---|---|---|---|---|---|
| 1 | `account_created` | **Main conversion from 12 Jan** (Get started free) | Yes, primary, both platforms | Fri 8 Jan (tested), live 12 Jan | A browser page after sign-up for the tags to fire on (gap G8) |
| 2 | `demo_booked` | Main conversion for the pre-launch campaign (L5); secondary after launch | Yes: primary for L5 only; secondary everywhere else | Mon 4 Jan, if L5 runs | A "booking confirmed" page TidyCal can redirect to (G8) `[VERIFY: TidyCal redirect]` |
| 3 | `went_live` | Cost per team going live (quality) | No: reported from HubSpot by first-touch experiment | 12 Jan | Bubble event exists (spec); first touch kept on the account |
| 4 | `signup_cta_click`, `signup_started` | Sign-up rate drop-off for ad traffic | No (analytics only) | 12 Jan | Analytics tool chosen (flags) |
| 5 | `page_view` with UTMs | Visits and sign-up rate by variant | No | Before any ad runs | Analytics tool; first-touch storage across learnt.ai and app.learnt.ai (G3) |
| 6 | `science_click` | Round 2, EXP-R1-27 | No | Round 2 | Analytics |

**Requests:**
1. Count **one** conversion per click for both `account_created` and `demo_booked` `[VERIFY: setting names in each platform]`.
2. Attribution window: propose 30 days after click, 1 day after view, the same on both platforms, so they compare `[VERIFY: available windows]`. HubSpot first touch remains the number of record.
3. Pre-launch bookers who sign up after launch keep their first touch (`funnel.md`). Paid reports use HubSpot first-touch counts, not platform counts, for cost per sign-up.

## 2. UTM convention (confirm, don't redesign)

Exactly `marketing/growth/taxonomy.md` sections 3 and 4. Every ad link is written out in `ads-linkedin.md` and `ads-google.md`.

| Platform | `utm_source` | `utm_medium` | `utm_campaign` | `utm_content` | `utm_term` |
|---|---|---|---|---|---|
| LinkedIn | `linkedin` | `paid-social` | `exp-r1-21_li-paid_uk`, `exp-r1-22_li-paid_uk`, `exp-r1-28_li-paid_us`, `base_li-paid_uk`, `base_li-paid_all` | six slots, e.g. `lnd_gen_compl_signup_a_co` | none |
| Google | `google` | `cpc` | `exp-r1-23_g-paid_uk`, `base_g-paid_uk`, `base_g-paid_us` | six slots, e.g. `risk_comp_proof_signup_a_co` | `{keyword}` |

**Please confirm or decide:**
- **Retargeting:** this plan follows your proposal 5 (`tracking-plan.md` section 9): `BASE` with audience `ALL`, market `ALL` (`base_li-paid_all`, `all_gen_ease_signup_x_co`). `growth-lead` to accept into the taxonomy.
- **Shared control:** EXP-R1-22 and EXP-R1-28 use EXP-R1-21 A (L1) as their control (`testing.md`). Reports need to show L1's numbers alongside each of the three tests. `growth-lead` to accept.
- **Google:** UTMs in each ad's final URL (they differ by variant), auto-tagging on as well. Confirm whether the final URL suffix should be used instead, and that `{keyword}` is the right ValueTrack parameter `[VERIFY]`.
- **Sitelinks:** sitelinks are shared by both EXP-R1-23 ads in G1, so they must never carry a variant's tags (`_a_` or `_b_`). Preferred: untagged sitelink URLs, with each ad's UTMs passed through a final URL suffix `[VERIFY: Google Ads Help, whether an ad-level final URL suffix applies to sitelink clicks]`. Otherwise: variant-neutral angle and variant slots for shared assets `[VERIFY: seo-conversion-specialist / growth-lead to set the angle and variant slots for shared assets]` (`ads-google.md` section 4).
- **Pricing sitelink:** never in US campaigns; in UK campaigns only if VAT is answered in the brief by 12 Jan (`ads-google.md` section 4).
- **Brand ad group** uses offer `site` (https://learnt.ai/). Confirm.
- **Culture ad group** angle code `compl` (closest fit) `[VERIFY: growth-lead to confirm angle code for CEO_CULT]`.
- **`utm_term` to HubSpot** (gap G12): useful but optional. Without it, keyword-level results come from Google Ads only.

## 3. Pixels and tags (Dave's site; requests only)

| Tag | Where | Purpose | Needed by | Notes |
|---|---|---|---|---|
| LinkedIn site tag (Insight Tag) `[VERIFY: name and install method, LinkedIn Help]` | Every page on learnt.ai and app.learnt.ai, including /signup, book-a-demo and the confirmation pages | Conversions; website retargeting audience; job-title demographics of visitors | **Fri 11 Dec**, so the retargeting audience builds from December traffic | Depends on the consent decision |
| Google tag with Google Ads conversion tracking `[VERIFY: Google Ads Help]` | Same pages | Conversions | Fri 8 Jan (tested) | Same consent point |
| Conversion firing | Sign-up confirmation page; booking confirmed page (G8) | `account_created`, `demo_booked` | Fri 8 Jan | Bubble's sign-up event is server-side; the tags need a browser page |
| Cookie consent | Site-wide | UK rules (PECR) may require consent before ad tags load (G11) | **Decision by Fri 11 Dec** | `[HUMAN: legal decision and banner; market-researcher to source the rule]`. If consent is required and declined, retargeting audiences and platform conversions will undercount. HubSpot first-touch counts stay the number of record. |

## 4. Retargeting audiences (built by the account owner in Campaign Manager)

| Audience | Rule | Used by |
|---|---|---|
| `RT_EMBED_30D` | Visited any Embed page (/, /embed-*, /pricing, /signup) in the last 30 days `[VERIFY: URL rule options]` | L6 |
| `RT_SIGNEDUP` (exclusion) | Reached the sign-up confirmation page | Excluded from L6. **Excluded from all of L1 to L4 or from none of them**, never from some, because L1 is the shared control and the audience must stay the same across control and variants. If it can't be applied to all four before they start, it's applied to none, and it isn't added or removed while the tests run. |
| `RT_DEMO` (exclusion) | Reached the booking confirmed page | Excluded from L5 |

LinkedIn's minimum size for a retargeting audience is not in research `[VERIFY]`. If `RT_EMBED_30D` is too small on 12 Jan, L6 waits and its budget is held (`optimisation.md`, B5).

## 5. Reporting

| Need | From | Format | When |
|---|---|---|---|
| Spend, impressions, clicks, CTR, CPC, platform conversions by ad name | Campaign Manager, Google Ads | `funnel.md` CSV columns, counts only | Daily 13 to 15 Jan; weekly Mondays |
| Visits by `utm_campaign` and `utm_content` | Analytics | Counts | Same |
| Sign-ups, teams live, demos by first-touch experiment and variant (`utm_content` part 5) | HubSpot | Counts | Weekly |
| Share of sign-ups from primary audiences, by experiment | HubSpot job title, classified by hand | Counts only | Weekly |
| Search terms | Google Ads | Counts | Daily in launch week, then twice weekly |

**Request to `automation-architect` (via `seo-conversion-specialist`):** HubSpot report 1 (deals by stage and source experiment) needs a breakdown by **variant** as well, from `embed_utm_content`, so A and B can be compared.

## 6. Tests before spend

Add these to `tracking-plan.md` section 8:

| By | Test |
|---|---|
| Fri 11 Dec | LinkedIn site tag fires on learnt.ai and app.learnt.ai (Campaign Manager shows it active) |
| Fri 11 Dec | Demo booking from `?utm_campaign=exp-r0-00…` keeps tags to TidyCal and HubSpot (G2). **L5 doesn't run unless this passes, or the "How did you hear" question is live.** |
| Fri 18 Dec | Test sign-up fires `account_created` in analytics, HubSpot and, once installed, both ad platforms |
| Fri 18 Dec | **Does https://learnt.ai/signup load for an ad reviewer before 12 Jan?** If not, LinkedIn and Google may reject ads pointing there `[HUMAN: web owner]` |
| Mon 11 Jan | Click every ad link once (from inside each platform's preview, if available); UTMs survive to the page |
| Tue 12 Jan, before switching ads on | One live sign-up from an ad link; it appears in HubSpot with the right experiment and variant; then delete the test records. **No campaign, brand search (G5) included, is switched on until this passes** (`plan.md` section 8). |
| Fri 18 Dec, at build | Every campaign is saved **paused**, not active with a future start date |
