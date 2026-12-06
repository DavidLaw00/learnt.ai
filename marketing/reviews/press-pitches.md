Review of: every file in `marketing/press/pitches/` (14 files)
Reviewer: brand-reviewer
Date: Sun 6 Dec 2026
Round: first review
Needed: all wave 1 pitches with Dave by Mon 14 Dec. The first-look pitch needs approval by Fri 11 Dec. Waves 2 and 3 need approval by Fri 8 Jan.

# Verdicts

| File | Wave | Verdict |
|---|---|---|
| `uk-t1-first-look-story.md` | 0 | **Ready** |
| `uk-t1-news-story-A.md` | 1N | **Ready** |
| `uk-t1-news-fade-B.md` | 1N | **Ready** |
| `us-t1-news-story-A.md` | 1N | **Ready** |
| `us-t1-news-fade-B.md` | 1N | **Ready** |
| `uk-t2-news-story-A.md` | 1N | **Ready with edits** (issue 2) |
| `uk-t2-news-fade-B.md` | 1N | **Ready** |
| `us-t2-news-story-A.md` | 1N | **Ready with edits** (issue 1) |
| `us-t2-news-fade-B.md` | 1N (optional) | **Ready** |
| `uk-comment-byline.md` | 1C | **Ready** |
| `us-comment-byline.md` | 1C, 3B | **Ready** |
| `launch-day-release-note.md` | A reply, 2 | **Ready with edits** (issues 3, 4) |
| `uk-t3-sector-compl.md` | 3 | **Ready with edits** (issues 3, 5, 6) |
| `us-t3-sector-compl.md` | 3 | **Ready with edits** (issues 3, 7, 8) |

I've set the **Ready** files to `ready for human`. The 1N set is still complete for EXP-R1-25 once the two T2 A edits are made. The UK T2 B and US T2 B versions are already Ready.

**Checked across all files.** These are exact: the story numbers ("a combined 35+ years in people development", "110 AI tools", "more than 34,000 people"), the founders-table employers and roles, and the Tatel & Ackerman and Martinengo claims, word for word with their sources. Spacing is described as "timed to how long it needs to last". There is no patent, price, VAT, monthly line, delivery route, integration, customer, sector-as-market, certification or tool-library closure. No pre-launch pitch carries a date, Get started free or a sign-up link. Every UTM matches the taxonomy: `exp-r1-25_press_{uk|us}` with the right angle and variant, or `base_press_{mkt}`. The A/B content slots match the versions in `media-list.md`. No journalist names or personal addresses appear. Comment pitches disclose Learnt.ai and Embed.

**Ruling: "self-serve, about 20 minutes to set up" in embargoed pitches.** This is allowed. The one-pager ruling (5 Dec) bans sign-up wording in material aimed at prospects before launch. An embargoed pitch to a journalist is about the embargoed news, carries no sign-up action and isn't a marketing communication to the public. It must never carry a sign-up link or "Get started free" before L. None does.

## Issues

### 1. `us-t2-news-story-A.md`: a new claim about how Embed uses AI (check 1)
- Text: "Their new product, Embed by Learnt.ai, uses AI in one way: it drafts, people decide."
- Problem: "in one way" is an exclusivity claim that isn't in the brief. The brief's suppliers table also has OpenAI doing "document retrieval and vector search", so the claim could be challenged.
- Fix: use the brief's wording from What we believe: "Their new product, Embed by Learnt.ai, uses AI to strengthen people, not replace them: it drafts, people decide."

### 2. `uk-t2-news-story-A.md`: "UK team" isn't in the brief (check 1)
- Text: "Why {publication}'s readers: a UK team that knows AI from the inside, and chose people."
- Problem: the brief gives the company's registration (England and Wales), not where the team is or how big it is (team size is a `[HUMAN]` gap in `marketing/flags.md`).
- Fix: "a UK company whose founders know AI from the inside, and chose people."

### 3. Spokesperson assumed in copy (check 17; open flag "Who is the press spokesperson")
- Text: `launch-day-release-note.md` part B: "Founder David Law ... is available for comment." and "He could also write a vendor-neutral opinion piece..."; `uk-t3-sector-compl.md`: "David can brief you or write for your readers."; `us-t3-sector-compl.md`: "He can brief you or contribute a vendor-neutral piece."
- Problem: Dave hasn't chosen a spokesperson. The notes flag this, but the copy reads as settled, and a sender could send it as written.
- Fix: put the offer in a placeholder in the copy itself, for example "`[HUMAN: spokesperson]` is available for comment." Keep David's background sentence. It's a fact from the founders table.

### 4. `launch-day-release-note.md` part B: the wrong release version for the UK title (check 1)
- Text: "[Release pasted in full: US version for US titles]"
- Problem: Infosecurity Magazine (UK) is in part B, and this instruction gives no UK version.
- Fix: "[Release pasted in full: UK version for UK titles, US version for US titles]".

### 5. `uk-t3-sector-compl.md`: the healthcare claim isn't framed as research on the method (check 2)
- Text: the HSJ swap-in, which is the Martinengo claim on its own, placed straight after "launched Embed to bring that assurance to any organisation".
- Problem: in an NHS title, a clinical-behaviour finding placed straight after the product can read as an Embed result. The note says "the claim is research about the method", but the copy doesn't.
- Fix: open the swap-in with "Research on the method behind it:" and keep the claim word for word with its source.

### 6. `uk-t3-sector-compl.md`: Infosecurity Magazine gets two approaches in launch week (strategy rule)
- Text: "Infosecurity Magazine also receives the release on L (wave 2). Send this pitch to its op-ed route only, offering B6, and say so."
- Problem: `strategy.md` section 3 and `media-list.md` say "one approach per title at a time" and "No title gets a news pitch and a byline offer in the same week". The release goes on Tue 12 Jan and this offer on 13 to 15 Jan.
- Fix: send the Infosecurity op-ed offer after the wave 2 follow-up window (from Thu 21 Jan), or drop Infosecurity from wave 2. Update `media-list.md` and `strategy.md` to match.

### 7. `us-t3-sector-compl.md`: EHS Today is both in and out of this pitch (check 8; research row 38)
- Text: the table row "EHS Today (abstract only, see notes)" with a swap-in and link, against the note "Send only a one-paragraph abstract written by David himself".
- Problem: EHS Today requires contributions "not created by AI". This template was drafted by the team, so it shouldn't go to EHS Today as written.
- Fix: take EHS Today out of the swap-in table. Add one line: "EHS Today: not this template. David sends his own abstract through the contributor guidelines."

### 8. `us-t3-sector-compl.md`: Compliance Week's news route is unconfirmed (check 5)
- Text: "Compliance Week news" (header) and "pitch news" (notes).
- Problem: research gives editor@complianceweek.com only for "outside contributions from in-house CCOs and senior GRC practitioners" (`publications.md` row 34). There is no published news route.
- Fix: add `[VERIFY: Compliance Week's route for vendor news, on complianceweek.com]`. Hold the Compliance Week send until it's confirmed.

## Conditions for every pitch (no change needed)

- Every `{publication}`, `{outlet-slug}` and `[HUMAN: personalise]` slot is filled from the journalist's own published work. Nothing personal goes in.
- The route in each row is checked by a person before 16 Dec (`strategy.md` section 11). Until then, every route stays `[VERIFY]`.
- Part A of the release note and the embargo reminder carry the date. They go only to journalists who have accepted the embargo, and only after Dave answers the flag on naming the date.
- Wave 3 "this week" / "launched" lines depend on the flag "When can the launch date be mentioned in public?".
- **Strategist: add to `marketing/flags.md`:** the byline author choice (both comment pitches), and Compliance Week's news route (for market-researcher). I haven't written to flags.md, because teammates are editing it at the same time.

---

# Re-review, 6 Dec

Round: second review of the five resubmitted pitches. I re-checked each one from the start, against all 17 checks.

| File | Wave | Needed | Verdict |
|---|---|---|---|
| `uk-t2-news-story-A.md` | 1N | With Dave by Mon 14 Dec | **Ready** |
| `us-t2-news-story-A.md` | 1N | With Dave by Mon 14 Dec | **Ready** |
| `launch-day-release-note.md` | A reply, 2 | Part A by Tue 15 Dec; part B by Fri 8 Jan | **Ready** |
| `us-t3-sector-compl.md` | 3 | Fri 8 Jan | **Ready** |
| `uk-t3-sector-compl.md` | 3, 3B | Fri 8 Jan | **Ready with edits** (issue R1) |

I've set the four **Ready** files to `ready for human`. With the two T2 A pitches Ready, all 12 to 14 wave 1N pitches for EXP-R1-25 are now Ready.

**Round-1 fixes confirmed.**
- Issue 1: the US T2 A pitch now uses the brief's "uses AI to strengthen people, not replace them: it drafts, people decide".
- Issue 2: the UK T2 A pitch now says "a UK company whose founders know AI from the inside".
- Issue 3: the spokesperson is `[HUMAN]` in the copy of all three files.
- Issue 4: part B now names the UK and US release versions.
- Issue 5: the HSJ swap-in opens with "Research on the method behind it:".
- Issue 6: Infosecurity Magazine gets the release on L, then the op-ed offer from Thu 21 Jan only.
- Issue 7: EHS Today is out of the template.
- Issue 8: Compliance Week is held, with its `[VERIFY]`.

**Checked again in all five.**
- The story numbers, founders-table facts and use-case angles are exact, and the Martinengo claim is word for word.
- No pre-launch pitch has a price, date, sign-up link or "Get started free".
- Every word count is under 150 (`strategy.md` section 4).
- The UTMs fit the taxonomy.
- Each pitch discloses Learnt.ai.
- No personal data appears, and no fear is left unanswered.
- The US T3 opening uses the Risk row's fear and hope, then what Embed does.

## Issue

### R1. `uk-t3-sector-compl.md`: the Infosecurity Magazine version isn't drafted (check 17; CLAUDE.md, Daily review: Dave approves all content)
- Text: the notes "For Infosecurity Magazine (sent from Thu 21 Jan), change 'This week' to 'Last week'" and "This pitch goes to its op-ed route only, offering B6 ... Say in the email that the release was sent on 12 January."
- Problem: the body has no line that offers B6 and none that mentions the release. The sender would have to write both, so copy Dave hasn't approved would reach a journalist.
- Fix: add an "Infosecurity Magazine (3B) version" under the swap-in table. It needs "Last week" in place of "This week", plus two drafted lines: "We sent your press address our release on 12 January." and "`[HUMAN: byline author]` could write an exclusive op-ed for you: '{B6 title from `bylines.md`}'." The second line replaces "`[HUMAN: spokesperson]` can brief you or write for your readers."

## Conditions (no change needed)
- **`launch-day-release-note.md` part B** pastes the UK release for Infosecurity Magazine. That copy is submitted for publication, so it follows the VAT gate now required in the release (`press-release.md` review, "Re-review, 6 Dec", issue 1). If the brief hasn't answered VAT, use the release's gated pricing paragraph.
- **`us-t3-sector-compl.md`** says "a UK sector skills body". The brief describes Energy & Utility Skills as "the sector skills body for energy, utilities and waste", without saying it is in the UK. That is an outside fact, so market-researcher should confirm it with a source before Fri 8 Jan. If it can't be confirmed, use "a sector skills body for energy, utilities and waste". `us-comment-byline.md` (already `ready for human`) uses the same phrase, and the same condition applies.
- The conditions from round 1 still apply: personalisation from published work only, routes checked by a person, the date only to embargo holders, and "this week" depending on the public-date flag.
