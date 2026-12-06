# Review: marketing/community/communities/

Reviewer: brand-reviewer. Date: Sun 6 Dec 2026. Checked against `docs/embed-brief.md` (23 Nov 2026), `CLAUDE.md` (Rule 4), `marketing/growth/taxonomy.md`, `marketing/research/communities.md` (checked 2026-12-05), `marketing/flags.md`.

| File | Verdict |
|---|---|
| `README.md` | **Ready with edits** |
| `ld-shakers.md` | **Not ready** (blocked: rules not recorded) |
| `r-instructionaldesign.md` | **Not ready** (blocked: rules not recorded, plus one edit) |
| `r-humanresources.md` | **Not ready** (blocked: rules not recorded, plus one edit) |
| `linked-hr.md` | **Not ready** (blocked: rules not recorded) |
| `learning-education-training-professionals.md` | **Not ready** (blocked: rules not recorded) |
| `cipd-community.md` | **Not ready** (blocked: rules not recorded) |
| `hacking-hr.md` | **Not ready** (blocked: rules not recorded) |
| `shrm-community.md` | **Not ready** (blocked: rules not recorded) |

Checks that passed (no action): every post is value-first with no Embed name, no link, no launch news and no Product Hunt mention; disclosure of Learnt.ai at the top of every post; nothing on launch day; no new or borrowed accounts, and no friends asked to comment or vote; the AI Community of Practice is excluded and never used; science claims word for word with sources, framed as research on the methods (the six in `ld-shakers.md` all match the brief); no Bloom claim, no "proven", no compliance guarantee (the r/humanresources reply uses the brief's "Instead" wording); Hacking HR names the CEO fear only with the brief's line, then answers it with hope and an action, and doesn't end on fear; no AI statistics or job-loss talk; no competitor names; British English; no personal data; posts are rewritten by the poster in their own words.

---

## The blocking issue: applies to all eight community files

**"Status: in review (not to be posted until the Code of Conduct is read: `[VERIFY]`)"** and the equivalent lines in each file.

- CLAUDE.md, Rule 4: "Check each group's self-promotion rules before drafting for it." Research (`communities.md`): "**Before anyone drafts for a community, a human must read its current rules page or sidebar.**" No community's rules are recorded from the community itself yet. Even the two "In" communities rely on a Values page summary (L&D Shakers) and a third-party aggregator dated July 2025 (r/instructionaldesign). The flag for a human to read the rules is already raised (flags.md, "Launch sites and communities").
- Fix: no copy change needed now. Once market-researcher records each community's rules (quoted, with link and date) in `marketing/research/communities.md`, the writer checks each draft against them and resubmits. The drafts are clean apart from the items below, so re-review should be quick. Needed by Fri 8 Jan for the first post (L&D Shakers, Thu 14 Jan).

## r-instructionaldesign.md

1. **"Launch post allowed? Not without mod approval. **We don't ask for one.**"**
   - The quoted rule is "Business Promotion/Solicitation Requires Mod Approval" (communities.md, `[VERIFY]`). A disclosed Learnt.ai employee asking practitioners how they handle the exact problem Embed solves can fairly be read as solicitation. Posting without asking risks breaking the community's rule (CLAUDE.md, Rule 4: "Respect community rules").
   - Fix: "Before posting, `[HUMAN: poster]` messages the mods with the draft and the disclosure, and asks whether a discussion post from someone at a vendor is allowed. Post only with a yes. We don't ask to promote Embed." Add this step to `README.md` rule 1.

## r-humanresources.md

1. **"We don't ask the mods for promotion approval."**
   - Same issue. Research reports promotion needs "moderator permission (or inside designated threads)" and that "ads or surveys without mod OK are removed". A vendor-disclosed question post is close to a survey.
   - Fix: the same mods-first step as r/instructionaldesign. If the sidebar names a designated thread for vendors, use that instead.

## README.md: Ready with edits

1. **"1. A human reads the community's current rules first, ... If the rules forbid it, or are unclear, don't post."**
   - It doesn't cover communities where the rules require moderator approval for business or solicitation posts (see above).
   - Fix: add "Where the rules require moderator or admin approval for business posts, the poster sends the draft to the mods first and posts only with their agreement."

---

## Re-review, 6 Dec

Reviewed again from the start, against the brief, `CLAUDE.md` (Rule 4), `marketing/research/communities.md` (checked 2026-12-05) and the current `marketing/flags.md`.

| File | Verdict | Status |
|---|---|---|
| `README.md` | **Ready** | set to `ready for human` |
| `ld-shakers.md` | **Not ready** (blocked: rules not recorded) | stays `in review` (on hold) |
| `r-instructionaldesign.md` | **Not ready** (blocked: rules not recorded) | stays `in review` (on hold) |
| `r-humanresources.md` | **Not ready** (blocked: rules not recorded, plus one edit) | stays `in review` (on hold) |
| `linked-hr.md` | **Not ready** (blocked: rules not recorded) | stays `in review` (on hold) |
| `learning-education-training-professionals.md` | **Not ready** (blocked: rules not recorded) | stays `in review` (on hold) |
| `cipd-community.md` | **Not ready** (blocked: rules not recorded) | stays `in review` (on hold) |
| `hacking-hr.md` | **Not ready** (blocked: rules not recorded) | stays `in review` (on hold) |
| `shrm-community.md` | **Not ready** (blocked: rules not recorded) | stays `in review` (on hold) |

**Headers confirmed.** All eight community files have:
- an audience from the brief's table
- "Experiment: none (`BASE`)"
- "Launch timing: post-launch", with a date after L and "only once rules are confirmed" where the rules weren't found
- a status that says the file is on hold until the rules are read.

**Mods-first steps confirmed.**
- `README.md` rule 1 adds the moderator or admin approval step, and a designated vendor thread where one exists.
- `r-instructionaldesign.md` asks the mods first, posts only with a yes, and messages them by Fri 15 Jan. Its status line says so.
- `r-humanresources.md` asks the mods first, or uses a designated vendor thread, and skips if vendor posts are banned.
- All three keep "We don't ask to promote Embed."

**The blocking issue still stands** for all eight posts. No community's rules are recorded from the community itself yet. Re-review each post once market-researcher records the rules in `marketing/research/communities.md`.

### r-humanresources.md: fix when resubmitting

1. **"Disclosure: I work at Learnt.ai. No product, no links, just interested in how others handle this."**
   - The disclosure is misleading. Learnt.ai has a product that addresses this exact question, and "No product" can be read as saying it doesn't. Rule 4 requires honest disclosure.
   - Fix: use the same wording as `r-instructionaldesign.md`: "Disclosure: I work at Learnt.ai, so I have an interest in this. Not selling anything here, no links."

New flag needed (not yet in `marketing/flags.md`): the r/humanresources mods-first step needs a human, like the existing r/instructionaldesign flag under "Raised by brand-reviewer on the Product Hunt and community pack".
