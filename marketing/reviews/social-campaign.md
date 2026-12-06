Review of: `marketing/social/calendar.md`, `marketing/social/founder-posts.md`, `marketing/social/linkedin-posts.md`, `marketing/social/buffer-queue.csv` (all 40 rows, text and link)
Reviewer: brand-reviewer
Date: Sun 6 Dec 2026
Round: first review
Needed: CO-01 and CO-02 by Tue 8 Dec; EXP-R1-24 and pre-Christmas posts (DL-01, AB-01, DL-02, AB-02, CO-03 to CO-05) by Mon 14 Dec; January rows by Fri 18 Dec. Reviewed in that order.
Not reviewed: `founder-profiles.md` (not in scope, not edited).

# Verdicts

| File | Verdict | Status |
|---|---|---|
| `linkedin-posts.md` | **Ready with edits** | stays `in review` |
| `founder-posts.md` | **Ready with edits** (AB-08 **Not ready** as drafted) | stays `in review` |
| `calendar.md` | **Ready with edits** | stays `in review` |
| `buffer-queue.csv` | **Ready with edits** (inherits every text fix below, plus its own) | stays `in review` |

No file is Ready, so no status has been changed.

## Per-post verdicts (posts with an issue only)

| Post | Verdict | Issue no. |
|---|---|---|
| CO-01 | Ready with edits | 1, 2 |
| CO-02 | Ready with edits | 1, 2, 3 |
| CO-09 | Not ready as drafted (swap the claim) | 5 |
| CO-15 | Ready with edits | 6 |
| CO-10, DL-05, AB-05 | Ready with edits | 9 |
| AB-05 | Ready with edits | 7 |
| AB-08 | Not ready | 8 |
| DL-07 | Ready with edits | 10 |
| AB-01, AB-05, DL-04, OPT-01 | Ready with edits (process) | 12, 15 |

Every other post passed every check: CO-03 to CO-08, CO-11 to CO-14, CO-16 to CO-23, DL-01 to DL-03, DL-06, DL-08, AB-02 to AB-04, AB-06, AB-07, AB-09.

What was checked and passed, so it isn't rechecked on resubmission:
- **Pre-launch rows (CO-01 to CO-09, DL-01 to DL-04, AB-01 to AB-04).** No date, no "launch", no Product Hunt, no Get started free, no prices. Links go only to Book a demo or the science page.
- **Science claims.** CO-01, CO-02, CO-04, CO-05, CO-07, CO-09 and CO-23 match the brief word for word, with the right sources.
- **Story numbers.** These are exact: "a combined 35+ years in people development", "110 AI tools" and "more than 34,000 people". The 35+ years aren't split.
- **Employers.** Only employers from the founders table are named.
- **Disclosure.** Every founder post has a line naming the founder and their role at Learnt.ai.
- **Fear posts.** Every one has a hope and an action and ends on an action.
- **Banned words and voice.** None of the words to avoid, no exclamation marks, no emoji. British spelling throughout.
- **Launch-day Product Hunt lines.** They ask people to "take a look and share feedback", never to vote, which matches `launch-sites.md`.
- **Security.** CO-16 uses the brief's short version word for word.
- **UTMs.** All 40 links follow the taxonomy: nine slots, lower case, no dates, and every destination is in the brief's link table. The CO-11 link matches `launch-blog-post.md`.
- **CSV against the drafts.** The CSV text matches the drafts row for row. The post counts and L-offsets in the calendar are correct.

---

# Issues

## Urgent: CO-01 and CO-02 (decision Tue 8 Dec)

### 1. The science page may not be live when CO-01 and CO-02 link to it (accuracy and links; checks 12 and 15)
- Text: CO-01 (Wed 9 Dec) and CO-02 (Fri 11 Dec), link `https://learnt.ai/embed-science?...`. In `calendar.md`: "Mon 14 Dec | Pre-launch pages live … | Company posts may link to the science page and Book a demo".
- Problem: the calendar contradicts itself. `launch-plan.md` (14 Dec) and `flags.md` ("The science page goes live on 14 Dec") both say the science page goes live on Mon 14 Dec. If that still holds, both posts send people to a page that isn't there. The 6 Dec scope note says the site is built and approved, but no one has confirmed the science page is live. The team can't check Bubble.
- Fix: add a go/no-go line to both posts and to the calendar: "Posts only if https://learnt.ai/embed-science is live and shows the claim quoted, `[HUMAN: Dave to confirm by Tue 8 Dec]`; otherwise dropped." Add this to `flags.md` (done by reviewer, see below). Also, the company page handle is still `[HUMAN: official handle]`. It has to be resolved by Tue 8 Dec or neither post can be queued.

### 2. Company-page posts before launch go further than the launch plan (decision for Dave and the strategist; CLAUDE.md "Private phase")
- Text: calendar weeks 1 to 3, CO-01 to CO-09, including Book a demo posts CO-03, CO-06 and CO-08.
- Problem: this isn't a copy breach, because the posts announce nothing. But `launch-plan.md` says that from 7 Dec to 11 Jan "No public announcement before L; only founder posts, the site and press briefings feed demos". CO-01 and CO-02 would be the first public posts naming "Embed by Learnt.ai". They would go out before the founders' profiles are live, before the Wave 0 first look (14 Dec) and before embargoed pitches (16 Dec).
- Fix: `[HUMAN: Dave to confirm the company page may post about Embed before 12 Jan]`. If he says no, CO-01 to CO-09 move to January after launch or are dropped. Added to `flags.md`.

### 3. CO-02's headline turns the claim into a new one (science; check 2)
- Text: "Forgetting was first measured in 1885."
- Problem: the brief's claim is that "the original forgetting curve, measured by Hermann Ebbinghaus in 1885, was replicated in 2015". "Forgetting was first measured in 1885" is a new historical claim (a "first") that the brief doesn't support. Science claims are used word for word only.
- Fix: open with brief wording instead, for example "What people learn fades without use." Then put the quotation below it, unchanged. Change the SO-6 card to match if it carries the headline.

## Pre-Christmas: approval by Mon 14 Dec

### 4. EXP-R1-24 changes one declared variable but has a confounder that isn't named (experiment rules; check 15)
- Text: `founder-posts.md`, "Confounders named: each post has a different topic; December's last week …; Fri 18 Dec is the last working day before the break."
- Problem: the layout is sound. The pairs keep founder, weekday and time; the order is balanced (two A and two B in December); every post has the same call to action and link offer; all are text only; lengths are about 78 to 114 words. But the B posts each speak to a different audience row: L&D (AB-01), risk (DL-02) and CEO (DL-03, AB-04). The A posts speak to everyone. So the audience addressed changes with the variant. That is a second variable, and the file doesn't name it. Also:
  - The registry's hypothesis names one opening per variant ("We built 110 AI tools…" and "You know what your AI can do…"), but the drafts use four openings per variant. So the test compares families of angles, not two openings.
  - If DL-04's optional `[HUMAN]` line is added, only an A post gets a personal anecdote and gets longer.
  - If the profiles aren't live by Tue 15 Dec, the December half is lost and the test is unbalanced.
- Fix: add to the "Confounders named" line: "B posts each address one audience row; A posts address all." Ask `growth-lead` to reword the EXP-R1-24 hypothesis as "angle family", not one opening. Keep DL-04's optional line to one sentence, or delete it. Add: "If the profiles aren't live by Tue 15 Dec, the whole test moves to January, not half of it."

## January rows: approval by Fri 18 Dec

### 5. CO-09: Kerfoot "by email" implies a delivery route (open question; checks 2 and 11). Ruling.
- Text: "One got short clinical scenarios by email, each with immediate feedback, spaced over 36 weeks." followed by "The research is about the methods Embed uses, spacing and recall, not a study of Embed."
- Ruling: **don't use Kerfoot in this post.** The quotation is approved wording. But the post puts "by email" right next to "the methods Embed uses", the day before launch. That reads as how Embed delivers practice, which is an open question in the brief ("How do people receive their nudges?"). The quotation can't be cut, so the claim has to change. Also, a "40%" figure on a card for an Embed post is easily read as an Embed result.
- Fix: replace CO-09 with the Martinengo claim, word for word: "A 2024 review of 23 studies with health professionals found that spacing online learning over time improved knowledge more than delivering it all at once, and improved clinical behaviour in the studies that measured it." Source: Martinengo and colleagues, 2024. Keep "The research is about the methods Embed uses … not a study of Embed." Update the SO-6 card, the CSV row and the coverage table. Kerfoot stays off social until the brief answers how nudges are delivered. Dave can overrule this through the existing flag.

### 6. CO-15 publishes prices while VAT is unanswered (advertising rules; checks 6 and 11)
- Text: "After that, from £4 per learner a month, paid annually (£48 a year), cheaper with volume." and "Pay annually and save 20%."
- Problem: the copy says nothing about VAT, which is correct. But a public promotional price with unclear VAT treatment is the CAP Code risk already raised as a go-live gate (`flags.md`, brand review 5 Dec). Paid ads (`flags.md`, "No prices in Round 1 ads until VAT is answered") and the press kit already hold prices back. Separately, `flags.md` (pr-manager, 6 Dec) records that the brief contradicts itself on free places when paying monthly. "Pay annually and save 20%", placed next to "First 25 users free", walks into that open question.
- Fix: the post goes out only once VAT is answered in the brief: `[HUMAN: VAT answered in brief]`. Until then, keep "First 25 users free.", "Over 1,000 learners? Talk to us about a custom price: hello@learnt.ai" and "Self-serve: sign up and start, no sales call needed." Drop the £ line and "Pay annually and save 20%". Change the REQ-4 card to match.

### 7. AB-05: "any organisation can start" is not brief wording (accuracy; check 1)
- Text: "From today, any organisation can start with Embed by Learnt.ai, self-serve."
- Problem: this is the same issue as the launch blog post ("now open to everyone", review of 5 Dec). Organisations with more than 1,000 places need a custom price agreed with Learnt.ai, so not every organisation can start self-serve.
- Fix: "From today, you can sign up for Embed by Learnt.ai and start. No sales call needed."

### 8. AB-08: the Employees row is used outside its stated use, and the "you" changes reader mid-post (hopes and fears; checks 9 and 13). Ruling.
- Text: "Will I be replaced, or left behind? Some of your people may be asking that … AI is changing your work. Embed helps you stay great at the parts that need you. If you lead people, you can start them on it today."
- Ruling: **not acceptable as drafted.** The brief limits the Employees row to "launch and internal comms" (taxonomy: `EMP`, "launch and internal comms only"), meaning messages that reach employees. This is a public founder post to leaders. It opens with the hardest fear ("replaced") as a headline. Its answer line is written to an employee ("your work", "you"), then the next line turns to the leader ("If you lead people"). So the reader is told "AI is changing your work" in a post that isn't addressed to them.
- Fix, either:
  - (a) swap to a leader row, as the writer offered. The Head of L&D row works: fear "My role gets sidelined as AI changes how people learn and work", hope "Leading the human side of AI, with evidence for the board", line "AI is changing the work. Make sure your people change with it, and prove it." Reusing a row is fine after launch, because no test runs. Or
  - (b) `[HUMAN: Dave to confirm the Employees row may be used in founder posts to leaders]`. If he confirms, open with the leader ("Some of your people may be asking: will I be replaced, or left behind?"), and quote the Employees line as what you can say to them, in quotation marks.
- Aidan's "more than 20 years" without the combined 35+ is fine (founders table).

### 9. CO-10, DL-05, AB-05: the Product Hunt link isn't in the brief's link table (links; check 12)
- Text: "Take a look and share feedback: [HUMAN: Product Hunt listing URL]"
- Problem: every link should come from the brief's tables, and the listing URL isn't in them. The wording itself is compliant.
- Fix: widen the existing flag for the Product Hunt URL to "Dave approves linking to the Product Hunt listing from social (not in the brief's link table) and supplies the URL". Leave it untagged: it's an outside site, and Product Hunt tracking is the community-launch-manager's.

### 10. DL-07 shrinks David's background into a different claim (accuracy; check 1)
- Text: "For eight years at Energy & Utility Skills, my work was assuring competence against employer-defined standards."
- Problem: the founders table says he was "assuring learning, assessment and competence schemes against employer-defined standards". He assured schemes, not people's competence directly.
- Fix: "For eight years at Energy & Utility Skills, latterly as Head of Quality, my work was assuring learning, assessment and competence schemes against employer-defined standards." (This is DL-06's wording.)

### 11. `buffer-queue.csv`: `experiment_id` says "none" where the taxonomy needs `BASE` (tracking; check 15)
- Text: the `experiment_id` column is `none` in 32 rows, while `buffer_tag` is `BASE_X_…` and the UTMs say `base_…`.
- Problem: the taxonomy uses `BASE` for always-on links, and results join on experiment ID. "none" breaks the join.
- Fix: set `experiment_id` to `BASE` in every non-test row. Leave `variant` as `X`.

### 12. Founder opinions aren't marked in the CSV rows (placeholders; check 17)
- Text: AB-01, "I see it differently."; AB-05, "Embed is what I think that work needs now".
- Problem: `founder-posts.md` marks both as `[HUMAN: founder to supply or approve]`, but the marker sits outside the text. The CSV rows carry no marker, so the "no `[HUMAN` in the row" check in `calendar.md` won't stop them going out unapproved.
- Fix: add an `owner_approval` column, or put the marker in the row text until the founder approves. DL-04's marker is already in its text, which is correct.

### 13. Calendar: two outside facts are firmer than the research (outside facts; check 5)
- Text: "Mon 18 Jan | US federal holiday (MLK Day)" and "CES … No effect on L&D, HR and risk readers".
- Problem: `research/calendar.md` marks MLK Day `[VERIFY on opm.gov]`, and says CES matters "much less" for HR and L&D titles, not "no effect".
- Fix: add `[VERIFY on opm.gov]` to the MLK Day row, and change the CES row to "Much less effect on HR and L&D titles (research)".

### 14. No research on LinkedIn organic post limits or Buffer posting to personal profiles (outside facts; check 5)
- Problem: `ad-platforms.md` covers ads only. The posts are short (all under about 900 characters), so this isn't a blocker. Whether Buffer can post to personal profiles is already flagged and is unverified.
- Fix: `[VERIFY: market-researcher, LinkedIn organic post character limit and "see more" cut-off]`, in the same request as the existing timing flag.

## Voice and process

### 15. OPT-01: the founder choice isn't a proper placeholder (check 17)
- Text: "I'm [David Law, founder | Aidan Brooks, co-founder and commercial lead] of Learnt.ai."
- Fix: "`[HUMAN: Dave to choose the founder; use 'David Law, founder' or 'Aidan Brooks, co-founder and commercial lead']`". It isn't queued, so this isn't urgent.

### 16. CO-16: "Learner names" and "learner data" (voice; check 10). No change needed.
- This is the brief's security short version, word for word, and the brief's own wording wins. It's already flagged by content-marketer. No change unless the brief changes.

---

# For the strategist

- **Queue.** On time. CO-01 and CO-02 can go to the Tue 8 Dec review once issue 1 has a go/no-go line, issue 3 is fixed and Dave answers issue 2. The pre-Christmas set (DL-01, AB-01, DL-02, AB-02, CO-03 to CO-05) has no copy fixes. It needs only issue 4 (confounder note), issue 12 (opinion markers) and the profiles-live gate, so it can make Mon 14 Dec if resubmitted by Thu 10 Dec.
- **Biggest risk to the pre-Christmas slots:** the founders' profiles aren't confirmed live. With no profiles by Tue 15 Dec, there are no founder posts and no December half of EXP-R1-24.
- **Flags added to `marketing/flags.md`** under "Raised by brand review (6 Dec)": issues 1, 2, 6 and 8. Issue 9 widens the existing Product Hunt URL flag.
