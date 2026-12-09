Review of: `marketing/press/press-release.md` (UK and US versions)
Reviewer: brand-reviewer
Date: Sun 6 Dec 2026
Round: first review
Needed: Dave approves by Fri 11 Dec if wave 0 (first look) goes ahead, otherwise by Tue 15 Dec (`strategy.md`, section 6). **Resubmit by Wed 9 Dec** so it can reach the daily review on Thu 10 Dec.

# Verdict: Ready with edits

Checked word for word against the brief. These all match exactly: the science claims (Tatel & Ackerman, 2025; Dunlosky and colleagues, 2013), the founders' backgrounds (founders table only), the story numbers, the prices, the "Over 1,000" line, the company details and the human-review line. Both draft quotes are approved lines, word for word, and labelled as drafts. The release has no patent, VAT, monthly price, US-dollar price, delivery route, integration, customer, sector, certification or tool-library closure, and none of the words to avoid. Every link is in the brief's key links and carries taxonomy UTMs (`base_press_all`, voice `co`). Get started free comes first and Book a demo second, which is right for a post-launch piece sent under embargo.

## Ruling: monthly payment and the free 25 (the pr-manager's conflict)

The pr-manager has found a real conflict. The Pricing table shows "Free" for places 1 to 25 in the monthly column, but Open questions asks whether the free 25 applies to monthly payment. **Open questions wins.** Both the brief ("Anything in the open questions section is not ready to use") and CLAUDE.md put it off limits until a human answers it. Until then, press copy (release, kit, Q&A, pitches) may say only:

- "First 25 users free", exactly as written, with no "when paying annually/monthly" qualifier added.
- Annual prices: "From £4 per learner a month, paid annually (£48 a year), cheaper with volume", plus the annual band table and the annual worked examples.
- "Over 1,000 learners? Talk to us about a custom price."

It may **not** use the monthly column (£5.00, £4.375, £3.75), the monthly worked examples (£375.00, £1,343.75, £4,093.75) or "Pay annually and save 20%". The release already follows this. The pr-manager's flag in `marketing/flags.md` stands for Dave to settle in the brief.

## Issues

### 1. Header doesn't list the research the timing depends on (check 5; CLAUDE.md, How work flows)
- Text: "Research used: none (embargo time aligned with `marketing/research/calendar.md` and the launch plan)"
- Problem: the embargo time "08:00 GMT (03:00 ET)" depends on Product Hunt's 12:01 am PT start and the GMT conversion. Both come from `marketing/research/launch-sites.md` (checked 2026-12-05), where the start time is still `[VERIFY]`.
- Fix: change it to "Research used: `marketing/research/launch-sites.md` (Product Hunt day boundary and the GMT/ET conversion; `[VERIFY]` there), `marketing/research/calendar.md`, both checked 2026-12-05."

### 2. "Every source is listed" depends on the science page (check 17)
- Text: "Every source is listed at https://learnt.ai/embed-science?..."
- Problem: `marketing/flags.md` (brand review, 5 Dec) says the science page's full references are needed by Thu 10 Dec. If they aren't there, this sentence isn't true when the release goes out.
- Fix: add `[VERIFY: the live science page lists every source, before the release is sent on 14 or 16 Dec]` after the sentence. If it fails, use "The research is summarised at ..." instead.

## Conditions (no change to the draft needed)

- The embargo line, the dateline and the "12 January 2027" date go only to journalists who have accepted the embargo, and only once Dave has answered the flag on naming the date under embargo. Nothing in this file goes on a public page before 08:00 GMT on L.
- **Strategist: please add these two placeholders to `marketing/flags.md`.** I haven't written to it, because teammates are editing it at the same time. (a) `[HUMAN: confirm dateline]` ("Solihull, UK"). (b) The optional first-person version of story line 4 ("I spent years...") changes an approved line, so Dave must approve the wording itself, not just the quote.
- Remove "Notes for reviewers" and every `[HUMAN` / `[VERIFY` marker before sending.

No other issues.

---

# Re-review, 6 Dec

Round: second review (resubmission of 6 Dec). Reviewed first in the queue, because the release goes to Dave by Wed 9 Dec.

## Verdict: Ready with edits

Both round-1 fixes are in. The header now lists `launch-sites.md` and `calendar.md` with the `[VERIFY]`. "Every source is listed" carries the `[VERIFY]` in the body and in Notes to editors.

I re-checked every line from the start. These all match the brief exactly: the headline and standfirst, "capability reinforcement and assurance", the two jobs, the four measures, the human-review line, the LMS line, the problem paragraph, both science claims with sources, "This research is about the methods Embed uses; it is not a study of Embed", the vision and "What we believe" lines, both draft quotes (approved lines, word for word, labelled), the founders-table backgrounds, "a combined 35+ years in people development", "110 AI tools", "more than 34,000 people", "They have now put their focus on Embed", the annual price line, the custom-price line, the four set-up steps and the company details.

There is no monthly price, "Pay annually and save 20%", VAT statement, US-dollar price, delivery route, integration, customer, sector, patent, certification or tool-library closure. Every link is from the brief's key links, with taxonomy UTMs. Get started free comes before Book a demo. The voice checks pass: British English, no avoided words, no exclamation marks, and "learner" and "users" appear only in pricing.

### 1. The published release shows £ prices while VAT is open (checks 6 and 11; brand review VAT gate, `marketing/flags.md`, 5 Dec)
- Text: "First 25 users free. From £4 per learner a month, paid annually (£48 a year), cheaper with volume. Over 1,000 learners? Talk to us about a custom price. Full pricing: https://learnt.ai/pricing?..."
- Problem: the release is published from L at the press page. Its UK version is also pasted into wave 2 submissions (Infosecurity Magazine) for publication. That makes it a public price list we place ourselves. Every other public placement holds prices until the brief answers VAT: ads, CO-15, the launch-site listings and the Product Hunt replies. Embargoed copies sent privately to journalists are not affected.
- Fix: directly under the UK pricing paragraph, add: `[HUMAN: VAT gate. Copy published or submitted for publication from 12 Jan (press page, wave 2) keeps the £ sentence and the pricing link only if the brief has answered VAT. If it hasn't, the paragraph ends: "First 25 users free. Over 1,000 learners? Talk to us about a custom price."]` Private embargoed copies keep the paragraph as it is.

### Conditions carried forward (no change needed)
- The date, the embargo line and the dateline stay conditional on Dave's flags (naming the date under embargo, the lift time and the dateline). The optional first-person quote needs Dave's approval of the wording itself (already in `marketing/flags.md`).
- Remove "Notes for reviewers" and every `[HUMAN` / `[VERIFY` marker before sending.

### Price ruling for press
Confirmed, with one correction for public placements. The full text is in `marketing/reviews/press-strategy.md`, "Re-review, 6 Dec".

**Turnaround:** this is a one-line fix. If it comes back by Tue 8 Dec, I'll re-review the same day, so the release still reaches Dave by Wed 9 Dec.
