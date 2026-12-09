Review of: `marketing/press/follow-ups.md`
Reviewer: brand-reviewer
Date: Sun 6 Dec 2026
Round: first review
Needed: Dave approves the follow-up template by Tue 15 Dec, and waves 2 and 3 by Fri 8 Jan. Q&A is needed before the first briefing (from 14 Dec).

# Verdict: Ready with edits

The plan is one follow-up, then stop. There is no chasing in the dead zone and none to titles that reply only if interested. "Re:" is used only in real threads. Opt-outs are recorded as counts only, with names kept out of the repository. The embargo reminder goes only to journalists holding the release. The Q&A takes its answers from the brief, and every open question is answered `[HUMAN: answer]` (delivery route, walkthrough film, VAT, monthly free 25, US prices, customers, subprocessors). The answer about AI replacing people follows "What we believe" and is optimistic, not fearful. Before L, Book a demo is the only action. The pricing answers use annual payment only, in line with the ruling in `press-release.md` review.

## Issues

### 1. Certifications attributed too broadly (brief, Security and data; check 4)
- Text: "Certifications such as SOC 2 and ISO/IEC 27001 belong to our suppliers (Bubble, AWS, OpenAI, OpenRouter), not to Learnt.ai."
- Problem: this is the same problem as the kit. The brief doesn't say Bubble or OpenRouter holds ISO/IEC 27001. Spoken to a journalist, it becomes a quotable error.
- Fix: answer from the suppliers table, one supplier at a time. Bubble complies with SOC 2 Type II. AWS holds ISO/IEC 27001 and SOC 2. OpenAI's API services are covered by an independent SOC 2 Type 2 examination and ISO/IEC 27001 and 27701 certifications. OpenRouter has a SOC 2 Type II control framework. Then add: "Learnt.ai doesn't hold these itself."

### 2. Template 2c assumes the spokesperson and his willingness (check 17; open flag on spokesperson)
- Text: "David Law, our Founder, spent eight years at a sector skills body ... He's happy to brief you or write for your readers."
- Problem: Dave hasn't chosen a spokesperson. "He's happy to" states a commitment that no one has given yet.
- Fix: keep the background sentence. Replace the second sentence with "`[HUMAN: spokesperson]` can brief you or write for your readers."

### 3. Kerfoot is shortened, which drops the comparison (check 2)
- Text: "95 clinicians were split into two groups; inappropriate screening was 7.8% in the group that practised and 13.1% in the group that didn't (Kerfoot and colleagues, 2010)."
- Problem: science claims must be quoted word for word. The cut removes what each group received ("One got short clinical scenarios ... The other got nothing"), and that is the context for the numbers.
- Fix: quote the brief's full headline-proof paragraph, then "These were clinicians in a trial, not Embed customers."

## Conditions

- **Strategist: add to `marketing/flags.md`:** "Press access to a demo account before launch?" (`[HUMAN: answer]` in the Q&A). I haven't written to flags.md, because teammates are editing it at the same time.
- The `{publication}` / `{byline title}` merge fields are filled from `media-list.md` and `bylines.md` only.

---

# Re-review, 6 Dec

Round: second review (resubmission of 6 Dec). Needed: the Q&A before the first briefing (Mon 14 Dec, if wave 0 goes ahead). Resubmit by Thu 10 Dec.

## Verdict: Ready with edits

All three round-1 fixes are in. Certifications are now given one supplier at a time, word for word, followed by "Learnt.ai doesn't hold these itself." Template 2c uses `[HUMAN: spokesperson]`. Kerfoot is quoted in full, with "clinicians in a trial, not Embed customers".

I re-checked every line from the start. The schedule matches `strategy.md` and `media-list.md`, including Infosecurity's single op-ed approach from Thu 21 Jan. There are no sends in the dead zone or on MLK Day. "Re:" is used only in real threads. The embargo reminder and the lift note go to holders only. Opt-outs are counts, with no names. Every Q&A answer is in the brief's wording, or marked `[HUMAN: answer]` where it touches an open question. The prices are annual only, and the security answers match the short version and the suppliers table.

The issues below are in order of severity.

### 1. The Kerfoot answer implies a delivery route (check 11; brand review ruling on CO-09, `marketing/flags.md`, 6 Dec)
- Text: "What's the strongest piece of research?" ... "One got short clinical scenarios by email, each with immediate feedback, spaced over 36 weeks."
- Problem: this is the same ruling as for CO-09 and the press kit. Given as "the strongest" research behind Embed, "by email" invites a reader to assume that is how Embed reaches people, which is an open question in the brief. Your full quotation fixed the round-1 issue correctly; the CO-09 ruling is the reason it now needs a gate. The internal note helps the speaker, but it doesn't stop a journalist writing it up.
- Fix: wrap the answer in `[HUMAN: use only if Dave overrules the CO-09 ruling on "by email"]`. Add a default answer above it: "A 2024 review of 23 studies with health professionals found that spacing online learning over time improved knowledge more than delivering it all at once, and improved clinical behaviour in the studies that measured it. (Martinengo and colleagues, 2024) That research is about the method Embed uses, not a study of Embed."

### 2. "Every source" depends on the science page (check 17)
- Text: "There are no Embed customer results or testimonials to share yet. Every source: [Science link]"
- Problem: this is the same dependency as the release and the kit. The line isn't true until the live science page lists every source.
- Fix: add `[VERIFY: the live science page lists every source; if not, say "A summary of the research: [Science link]"]`.

### 3. Template 2b doesn't disclose Learnt.ai (Rule 4, "Always disclose"; check 14)
- Text: the sign-off "[HUMAN: author name]".
- Problem: templates 2a and 2c sign off ", Learnt.ai", but 2b refers only to "our product". A follow-up can be forwarded out of its thread.
- Fix: "[HUMAN: author name], Learnt.ai".

### Conditions (no change needed)
- The date in templates 3 and 4 and in "When is it available?" depends on Dave's flag about naming the date under embargo.
- Not blocking, for growth-lead: the Book a demo and Pricing answer links use the angle `ease`, which the taxonomy marks "post-launch only". The same note is in the kit review.
