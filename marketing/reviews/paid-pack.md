# Brand review: paid pack (`marketing/paid/`)

Reviewer: brand-reviewer. Date: Sun 6 Dec 2026. Checked against `docs/embed-brief.md` (23 Nov 2026), `CLAUDE.md` (scope update 6 Dec), `marketing/growth/taxonomy.md`, `marketing/growth/experiments.md`, `marketing/research/ad-platforms.md` and `marketing/research/keywords.md` (both checked 2026-12-05), `marketing/launch-plan.md` section 8 and `marketing/flags.md`.

Reviewed in the order the timeline needs them: ad copy first (needed for Dave's approval and the account build by Fri 18 Dec).

| File | Verdict |
|---|---|
| `marketing/paid/ads-linkedin.md` | **Ready with edits** |
| `marketing/paid/ads-google.md` | **Ready with edits** |
| `marketing/paid/plan.md` | **Ready with edits** |
| `marketing/paid/keywords.md` | **Ready** (status set to `ready for human`) |
| `marketing/paid/testing.md` | **Ready with edits** |
| `marketing/paid/optimisation.md` | **Ready with edits** |
| `marketing/paid/tracking-needs.md` | **Ready with edits** |

All character counts were recounted by hand. Every LinkedIn and Google count in the pack is correct, and every line is within the research limits (LinkedIn intro 150 recommended, headline 70 recommended; Google headline 30, description 90, path 15). The one exception is LinkedIn variant B, where the 269-character count is correct but goes over the 150-character display guide (ruling 1 below).

Nothing in the pack names a competitor, customer, sector, size, integration, delivery route, patent, VAT treatment, monthly terms, US-dollar price or date. The ads contain no "proven", no Embed percentage, no compliance or safety promise, no banned words, no exclamation marks and no emoji. No vision line appears as a headline.

---

## Rulings requested

### Ruling 1: LinkedIn EXP-R1-21 variant B, the 269-character `FADE` intro. **Not approved. Use B-alt.**

LinkedIn shows the first 150 characters by default (research). With B as written, the default view ends partway through the claim: "…estimated that, with no use, half of the accur… see more". The source sits behind "see more".

That breaks three things:
- **The evidence rules.** Claims go "word for word, always with the source" (brief, Proof). In the default view, readers see neither the full claim nor its source.
- **The CAP Code.** A cut-off figure about losing "half of the accuracy" is presented without its qualifiers, which risks giving a misleading impression.
- **The single variable.** A would show its full text and B would hide most of its text behind a fold. EXP-R1-21 would then test length and truncation as well as message.

The true maximum length is also unconfirmed (600 or 3,000 characters; `[VERIFY]` in research).

**Fix:** use B-alt exactly as drafted: "What people learn fades without use. Embed keeps what matters fresh. Backed by science." (87 characters). "Backed by science." is an approved line (brief, Messaging). Then:
- `growth-lead` updates EXP-R1-21 variant B in `experiments.md`, which currently asks for the Tatel & Ackerman, 2025 claim.
- `testing.md` drops the length confounder.
- The Tatel & Ackerman claim stays available for formats where it can be shown whole, with its source, inside the visible text.

### Ruling 2: Google G4, "Annual awareness doesn't last" (29) in place of "Once-a-year awareness doesn't last" (34). **Approved.**

The brief gives use-case angles as "the starting point for any piece on that topic", not as fixed approved lines. "Annual" means exactly "once a year". The change adds no number, fact or claim. The description line keeps the brief's wording word for word.

### Ruling 3: "First 25 users free" as a free offer (CAP Code). **Approved wording, with a go-live gate for Dave.**

The line is the brief's own wording (Embed at a glance; Message by job), so it is substantiated. It appears with no VAT, price or monthly terms, which is correct.

The CAP Code also expects significant conditions of a "free" offer to be clear. The brief leaves two such conditions open:
- whether the free 25 applies when paying monthly (an open question that conflicts with the brief's own pricing table; already flagged by `pr-manager`)
- whether the free allowance is ongoing (raised in the Product Hunt reply guide).

The copy cannot answer these, and must not try. **Gate:** before the ads are built (Fri 18 Dec), Dave confirms that "First 25 users free" holds with no condition a reader would need to know, such as a time limit or a payment-plan condition. If a condition exists, it goes into the brief and the ads add it in the brief's words, or the line comes out. New flag F1.

### Ruling 4: the pre-launch demo ad (P-1 / P-2, L5). **Copy approved. The campaign itself remains Dave's decision.**

The ad contains no date, "launch", "coming soon", "free" or price. Book a demo is the only action and points to https://app.learnt.ai/book-a-demo. This meets the brief's "Before launch" note.

A paid ad to a cold audience is still public, though, and CLAUDE.md's private phase says "speak privately… No public announcement before L". The draft flags this correctly (flags.md, paid-media-manager item 4). One addition for Dave: `pr-manager` should confirm that a public Embed ad from 5 Jan doesn't weaken the embargoed or first-look press story. New flag F2.

---

## `marketing/paid/ads-linkedin.md`: Ready with edits

1. **Accuracy / evidence.** Variant B's 269-character intro, as drafted. **Fix:** use B-alt (Ruling 1). Update the header, the hypothesis line ("knowing-fades message backed by research" becomes "knowing-fades message, backed by science") and the notes. Ask `growth-lead` to amend the registry.
2. **Placeholders (rule 17).** `[growth-lead: allocate a Round 2 ID]` and `[growth-lead: confirm ID for Round 2]`. These are not one of the two placeholder types, so the pre-live search for `[HUMAN` and `[VERIFY` won't find them. **Fix:** resolve them with `growth-lead` now, or write them as `[VERIFY: growth-lead to allocate the Round 2 ID in experiments.md]`. Note also that the taxonomy builds IDs as `EXP-R{round}-{nn}`, so a test run in Round 2 under `exp-r1-27` breaks the round slot. `growth-lead` decides.
3. **Tracking (rule 15).** "Image | LI-1 unchanged, renamed (LI-3)" appears for both EXP-R1-22 (L3) and EXP-R1-28 (L4). Two placements share one asset ID. **Fix:** keep LI-3 as the asset, but give each upload a distinct file name built from its ad name, so the build sheet can tell them apart. Check this against `creative/asset-list.md`.
4. **Gate (CAP).** "First 25 users free. Up and running in about 20 minutes." (headline on L1 to L4, Round 2 sets) and the retargeting R-A intro. **Fix:** none to the copy. The line runs only once Dave clears flag F1 (Ruling 3).
5. **Rule 17.** The CTA button `[VERIFY]` and the intro and headline maximums `[VERIFY]` are covered by the paid-media-manager research flag. No change.

The following lines were checked and have no issues: A, L3, L4, R-A, R-B, P-1, P-2, K-1, K-2, C-A, C-B, C-C, L-C, L-D, O-1 and O-2. Each fear line goes on to a hope and an action. L-D is exactly 150 characters, with its source inside the visible text. K-2 uses the brief's own "Instead" wording for audits. All UTMs match taxonomy section 3. All ad and campaign names match section 4.

## `marketing/paid/ads-google.md`: Ready with edits

1. **Tracking, attribution (rule 15).** The proposed sitelink tagging "(for example `risk_comp_proof_science_a_co`)" is wrong for G1. Sitelinks are shared by both EXP-R1-23 ads, so a link tagged `proof…_a_` would credit variant B's sitelink clicks to A. **Fix:** in G1, either tag sitelinks with a variant-neutral value, `[VERIFY: seo-conversion-specialist / growth-lead to set the angle and variant slots for shared assets]`, or pass the ad's own tags through a final URL suffix `[VERIFY: Google Ads Help]`. Never tag them `_a_`.
2. **Open question (US prices).** The "Sitelink | Pricing | https://learnt.ai/pricing" line is planned "for every campaign", including G9 and G10 (US). That sends US paid traffic to prices in pounds, through a link labelled "Pricing". `plan.md` itself says US audiences shouldn't see pounds as their price. **Fix:** leave the Pricing sitelink out of `BASE_G-PAID_US` until the brief answers the US question.
3. **CAP / VAT gate.** The same Pricing sitelink in UK campaigns sends paid traffic to a public price list while VAT is still open (flags.md, brand review 5 Dec: VAT is a go-live gate). **Fix:** make the UK Pricing sitelink conditional on that gate. If VAT isn't answered in the brief by 12 Jan, drop the sitelink. New flag F3.
4. **Evidence gate.** SD5, "Backed by spacing and recall research, linked to every source." This is pinned as description 1 in EXP-R1-23 variant A, and it depends on the live science page linking every source (flags.md, brand review 5 Dec). If the line has to change after launch, the test is broken. **Fix:** add to section 6, "Confirm by Fri 18 Dec, before the build, that https://learnt.ai/embed-science links every source. If not, replace SD5 with 'Backed by science.' (17) in both the pool and A's pinned description, before the test starts."
5. **Placeholders (rule 17).** `[growth-lead: confirm the code]` (G8 angle). **Fix:** write it as `[VERIFY: growth-lead to confirm angle code for CEO_CULT]`, or resolve it.
6. **Gate (CAP).** "First 25 users free" appears as a headline, a callout and in SD2. Same gate as Ruling 3 (flag F1). No copy change.

The other items were checked. "Annual" is approved (Ruling 2). EXP-R1-23 changes one variable: only H1, H2 and D1 differ, and neither angle line is in the shared unpinned pool. "Book a demo" appears only as a secondary sitelink. "Alongside your LMS" and SD6 keep Embed out of the LMS category. "Launch knowledge fades" (G6) is the brief's use-case wording and doesn't refer to Embed's launch. All UTMs and names match the taxonomy.

## `marketing/paid/plan.md`: Ready with edits

1. **Embargo / timing.** "**Brand search (G5) on at 08:00.**" sits next to "Ads never go live… before sign-up works". The non-brand ads wait for the 09:00 live test sign-up, but G5 points to the home page and says "Get started free" from 08:00, before anyone has checked that sign-up works. **Fix:** switch G5 on only after the launch-day go / no-go check confirms sign-up is open, or make G5 wait for the same live test sign-up as the other ads.
2. **Embargo risk in the build.** "builds every campaign as a draft or paused, with start dates set (L5: 5 Jan; launch campaigns: 12 Jan)". A campaign left active with a 12 Jan start date would start serving at 00:00, before the 08:00 embargo lifts and before the sign-up test. **Fix:** add "Campaigns stay paused (not active with a future start date) until a human switches each one on at the times in this table."
3. **Budget consistency.** In the Aggressive column, "**LinkedIn subtotal** … **56.2%**" and "**Google subtotal** … **31.3%**" work out at £4,496 and £2,504. The launch plan says £4,500 and £2,500. **Fix:** show pounds next to the percentages, or use 56.25% and 31.25%. The Lean and Standard columns, and the reserves (£5,000, £1,750, £0), match `launch-plan.md` section 8 exactly and stay within £10,000.
4. **Budget consistency.** "This plan comes out at 75/25 on LinkedIn". With L5 (UK) included, the standard LinkedIn split is 77.5/22.5. It is 75/25 only across L1 to L4. **Fix:** say "75/25 across the four hub campaigns (77.5/22.5 with the pre-launch campaign)". Two different splits now go to Dave: flags.md Budget asks about 70/30, and plan.md decision 3 says about 80/20 overall. The strategist should merge them into one flag. New flag F4.
5. **Tracking.** "Each LinkedIn hub campaign… about £790, about £72 a day for 11 days" is consistent within the plan. Note for the strategist (`launch-plan.md`, not this file): the launch plan's "about £320 a day" for LinkedIn doesn't take out the £350 for L5, so the real launch-window LinkedIn spend is about £286 a day.

The other items were checked. Rule 3 is respected: every build, spend, tag and switch-on step is a `[HUMAN]` action. There are no competitor terms, and the competitor decision is flagged. Targeting by size or sector stays inside the targeting layers and is `[HUMAN: confirm]`. The healthcare sector focus is matched by having no clinical claims in any ad.

## `marketing/paid/keywords.md`: Ready

No issues. Every phrase comes from `marketing/research/keywords.md`, or is a variant labelled as one. There are no competitor names, and the competitor decision goes to Dave with the default of no. "LMS alternative" and "Create" are excluded. US spellings are used as keywords only. Every `[HUMAN]` and `[VERIFY]` is already in flags.md. Status set to `ready for human`.

## `marketing/paid/testing.md`: Ready with edits

1. **Follows ruling 1.** The "Equal daily budgets; same headline…" section, and the EXP-R1-21 references, assume B carries the Tatel & Ackerman claim. **Fix:** once B-alt is adopted, record EXP-R1-21 B as "B-alt" and remove the length confounder.
2. **Outside fact without a source (rule 5).** "L1 and L2 target the same people and compete in the same auction, as they would in any message test on LinkedIn". This is a claim about how LinkedIn works, and it isn't in research. **Fix:** add `[VERIFY: LinkedIn auction behaviour for campaigns with the same audience; market-researcher]`.
3. **Placeholders not in flags.md (rule 17).** The winner thresholds (20% relative gap, 20% guardrail), `[HUMAN: confirm whether to require this]` (the significance check) and the change of primary measure from the registry ("Click-through" for Round 1 decisions in place of sign-ups per £100). **Fix:** list them for flags.md. New flag F5.

## `marketing/paid/optimisation.md`: Ready with edits

1. **Rule 17.** `[VERIFY: where reported]` (frequency) and `[VERIFY: frequency reporting]` aren't in flags.md. **Fix:** add "LinkedIn frequency reporting" to the paid-media research flag (new flag F6).
2. **Rule 17.** `[HUMAN: name the role]` (who applies the rulebook) is only partly covered by "who builds and switches on campaigns". **Fix:** name it in the same flag, or merge it into that one (F6).

The other items were checked. Every action is taken by a human, and Dave approves budget moves. Reporting is counts only. Fair criticism is never deleted. The "£3,600 a year" figure matches the brief's worked example and is used internally only.

## `marketing/paid/tracking-needs.md`: Ready with edits

1. **Test integrity.** "Excluded from L6 and, if possible, from L1 to L4" (`RT_SIGNEDUP`). If the exclusion lands on some hub campaigns and not others, the audience changes between control and variant. **Fix:** "Excluded from all of L1 to L4 or from none of them."
2. **Rule 17.** Several `[VERIFY]` items aren't in flags.md: the TidyCal redirect, counting one conversion per click (setting names), attribution windows, the Insight Tag and Google tag names and install method, and the URL rule options for retargeting. **Fix:** add them to the paid-media research flag (F6).

---

## New flags for `marketing/flags.md` (for the main session to add)

- F1. **"First 25 users free" in ads (CAP Code, free offers).** Before the ads are built on Fri 18 Dec, confirm that the free 25 has no condition a reader would need to know (a time limit, or monthly vs annual payment). If one exists, put it in the brief so ads can state it, or the line comes out of the ads. (raised by: brand-reviewer, marketing/reviews/paid-pack.md)
- F2. **Pre-launch demo ad (5 to 11 Jan) and the embargo.** `pr-manager` to confirm that a public Embed ad from 5 Jan doesn't weaken the embargoed or first-look press story. Dave to decide alongside the existing L5 flag. (raised by: brand-reviewer, marketing/reviews/paid-pack.md)
- F3. **Google "Pricing" sitelink.** Leave it out of US campaigns until the brief answers US prices. In UK campaigns, use it only if VAT is answered in the brief by 12 Jan. (raised by: brand-reviewer, marketing/reviews/paid-pack.md)
- F4. **One UK/US split question, not two.** Budget asks about 70/30; plan.md decision 3 says about 80/20 overall (75/25 on the LinkedIn hub). Strategist to merge them into one decision for Dave. (raised by: brand-reviewer, marketing/reviews/paid-pack.md)
- F5. **growth-lead / Dave.** Confirm the paid test winner thresholds in testing.md section 4 (20% relative gap; 20% guardrail; whether to require a significance check), and accept click-through as the Round 1 decision measure in place of the registry's sign-ups per £100. Also update EXP-R1-21 variant B to B-alt ("What people learn fades without use. Embed keeps what matters fresh. Backed by science."). (raised by: brand-reviewer, marketing/reviews/paid-pack.md)
- F6. **Add to the paid-media research flag:** LinkedIn frequency reporting; LinkedIn auction behaviour for campaigns with the same audience; TidyCal redirect after booking; conversion-count and attribution-window settings in both platforms; Insight Tag and Google tag names and install method; retargeting URL rule options. Also: who applies the optimisation rulebook (role). (raised by: brand-reviewer, marketing/reviews/paid-pack.md)

## Queue note for the strategist

The paid copy is on time for the Fri 18 Dec build if the writer's fixes come back by Thu 10 Dec. I can turn the re-review around the same day. The only paid items that depend on Dave are F1 (free offer) and the existing VAT and science-page gates. Together, those three decide whether "First 25 users free", the Pricing sitelink and SD5 can run.

---

## Re-review, 6 Dec

Reviewer: brand-reviewer. Date: Sun 6 Dec 2026. Each of the six resubmitted files was reviewed again from the start against all 17 checks, not only against the earlier edits. Sources were the same as in the first review, plus `marketing/flags.md` as it stands after the main session added F1 to F6 (section "Raised by brand-reviewer on the paid pack (6 Dec)"), `marketing/creative/asset-list.md` and `marketing/creative/briefs/linkedin-ads-set-1.md`.

| File | Verdict |
|---|---|
| `marketing/paid/ads-linkedin.md` | **Ready** |
| `marketing/paid/ads-google.md` | **Ready** |
| `marketing/paid/plan.md` | **Ready** |
| `marketing/paid/testing.md` | **Ready** |
| `marketing/paid/optimisation.md` | **Ready** |
| `marketing/paid/tracking-needs.md` | **Ready** |

**Ready does not clear the gates.** The copy is approved as written, but three lines still run only when Dave clears their gates before the Fri 18 Dec build:
- "First 25 users free" (F1, Ruling 3)
- SD5, "linked to every source" (science page)
- the UK Pricing sitelink (VAT).

The fallbacks for each are written into `ads-google.md` section 6 and `ads-linkedin.md`, so no further review is needed if a gate fails, **as long as the fallback is applied exactly as written**. Any other change comes back here.

### Earlier issues: all resolved

**ads-linkedin.md**
- Variant B is now B-alt. "What people learn fades without use. Embed keeps what matters fresh. Backed by science." recounts at 87. The hypothesis wording, notes and header are all updated, and the registry change is flagged (flags.md, "Test rules").
- The Round 2 placeholders now use `[VERIFY: …]`, and the round-slot point is left to `growth-lead`.
- L3 and L4 keep asset LI-3, and each upload has a distinct file name built from its ad name. This is consistent with `linkedin-ads-set-1.md` ("renamed by `paid-media-manager` with that experiment's full name").
- The free-offer gate is stated and marked `[HUMAN]`.

**ads-google.md**
- Sitelinks are now variant-neutral or tagged through a final URL suffix, never `_a_` or `_b_`.
- The Pricing sitelink never runs in US campaigns, and runs in UK campaigns only if VAT is answered in the brief.
- The SD5 gate and its pre-test fallback are in section 6, and also cover G9.
- The CEO_CULT placeholder is now `[VERIFY: …]`.
- New and correct: campaigns stay paused, not active with a future start date, and G5 is switched on with the non-brand ads, after the live test sign-up.

**plan.md**
- G5 now waits for the live test sign-up and the go / no-go check.
- The paused-not-scheduled rule is in section 8 and decision 11.
- Aggressive is now 56.25% (£4,500) and 31.25% (£2,500).
- The split is stated as 75/25 across the four hub campaigns, or 77.5/22.5 with L5, and is now one decision for Dave.
- The note about £286 a day is addressed to the strategist.
- Every percentage and pound figure in all three scenarios was recalculated, by campaign, by stage, by market and by LinkedIn split. All match, each column totals £4,000, £6,250 and £8,000, and the subtotals match `launch-plan.md` section 8.

**testing.md**
- B-alt is recorded and the length confounder is removed.
- The auction claim is replaced with a `[VERIFY]` and no assumption.
- The thresholds point to flags.md "Test rules".

**optimisation.md**
- The role placeholder and the frequency `[VERIFY]` items both point to flags.md entries that exist.

**tracking-needs.md**
- `RT_SIGNEDUP` is now excluded from all of L1 to L4 or from none of them, and is never changed mid-test.
- The header lists the `[VERIFY]` items, and flags.md now holds them.

### Full re-check: no new issues in the drafts

- **Facts and numbers (rule 1).** Checked against the brief:
  - Every ad line is the brief's wording or a marked excerpt.
  - "£3,600 a year" (`optimisation.md`) matches the 100-learner worked example and is used internally only.
  - The internal planning sums were recalculated by hand: 670 to 1,000 clicks; £4,700 to £10,000; 75 to 300 clicks; 20,000 to 25,000 impressions; £300 and £450.
- **Science (rule 2).** Only Roediger & Karpicke, 2006 appears in ad copy (L-D), word for word, with its source in the visible 150 characters. It is not framed as an Embed result. No Kerfoot, no Tatel & Ackerman in any truncated format, and no "proven" or percentages.
- **Character counts (rule 5).** All lines were recounted after the changes, including:
  - B-alt 87, R-A 87, C-B 141, L-D 150, K-1 headline 67, P-1 headline 33
  - Google: "See who still knows what to do" 30, "Behaviours leaders want to see" 30, both 90-character descriptions, and the cyber description 79.
  All are within the research limits. RSA counts are within 15 headlines and 4 descriptions, with the minimums met.
- **Research facts.** The CPC medians ($9.16 UK, $8.99 US), £2.64, $9.89, the $10 daily minimum, Google's two-times daily spend and the 50,000 audience guide all match `ad-platforms.md`, with their `[VERIFY]` marks kept.
- **Rule 3 and timing (rules 8 and 15).**
  - Every build, tag, spend, pause and switch-on step is a human action.
  - Nothing is switched on in the dead zone.
  - Every header has an experiment ID or `BASE`, and a launch timing.
  - The pre-launch ad uses only Book a demo. Post-launch ads put Get started free first, and Book a demo appears only as a secondary sitelink.
- **Voice and guardrails (rules 3, 9, 10, 11, 12).** A search of all six files found:
  - no banned words, exclamation marks, "learners" or vision headlines
  - no integration or delivery route, VAT statement, monthly terms, patent, sector or size in copy, US-dollar price, competitor, Create promotion or customer
  - "Teams" appears only as the brief's "Teams stay ready".
  - All links come from the brief's tables.
- **Personal data (rule 16).** None. Reporting is counts only, and Create exclusions are uploaded in the tool, never stored here.

### Flag coverage (rule 17): additions needed in flags.md, not in the drafts

Every gap in the six files is marked `[HUMAN: …]` or `[VERIFY: …]`, so the pre-live search finds them all. The following are not yet listed in `marketing/flags.md`. They are listed below for the main session to add (new flag F7). They don't hold the verdicts, because the fix belongs in flags.md, not in the drafts.

| Placeholder | File | Owner |
|---|---|---|
| LinkedIn intro and headline maximums (`[VERIFY: maximums on LinkedIn Help a426534…]`). The first review said this was covered, but the research flag lists only button labels, so it is not covered. | ads-linkedin.md | market-researcher |
| Round 2 IDs for R-A vs R-B, and for L-D (EXP-R1-27 round slot) | ads-linkedin.md | growth-lead |
| Angle code for `CEO_CULT` | ads-google.md, tracking-needs.md | growth-lead |
| Variant-neutral angle and variant codes for shared sitelinks | ads-google.md, tracking-needs.md | seo-conversion-specialist, growth-lead |
| Maximum cost-per-click cap for Google Round 1 (`[HUMAN: confirm cap]`) | ads-google.md | Dave |
| Google's guidance on the minimum conversions needed for automated bidding | ads-google.md | market-researcher |
| Whether the "website visits" or "website conversions" objective is available before the tag has data | plan.md | market-researcher |
| Zapier route from LinkedIn Lead Gen Forms (not used in Round 1) | plan.md | automation-architect |
| Retargeting image LI-6: A0 or a new brief | plan.md | creative-director |
| Round 2 window, Mon 25 Jan to Fri 5 Feb (`[HUMAN: confirm window]`) | testing.md | Dave, with the reserve flag |

### Notes for the strategist (not draft issues)

- **flags.md, "UK/US split: one decision"** still says "the paid plan proposes about 80/20". The plan now proposes 75/25 across the four LinkedIn hub campaigns (77.5/22.5 with L5) and about 77/23 across paid media in the standard scenario. 80/20 is the aggressive scenario. Please correct the wording when you tidy flags.md, so Dave decides on the right numbers.
- **flags.md, paid-media-manager item 1** still says "drafts or paused, with start dates set". Add "paused, not active with a future start date" so it matches the plan.
- **Creative and paid disagree on LI-4.** `creative/briefs/linkedin-ads-set-1.md` says the pre-launch demo ad "would need its own experiment ID", but the paid pack runs it as `BASE`. This is not a rule breach, because the taxonomy allows `BASE`. `growth-lead` should confirm, and `creative-director` should align the brief.

### Status

All six files are **Ready** and move to `ready for human`. They can go into the daily review for Dave together with `keywords.md`. Dave's approval is needed by Fri 18 Dec, along with gates F1, the science page and VAT.

### Queue

The resubmission came back on Sun 6 Dec, four days ahead of the Thu 10 Dec date. The paid pack is no longer on the review queue's critical path.
