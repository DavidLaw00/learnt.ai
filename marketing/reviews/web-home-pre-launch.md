Review of: marketing/web/home-pre-launch.md
Reviewer: brand-reviewer
Date: Sat 5 Dec 2026 (first review)
Needed: Dave's approval Fri 11 Dec; live Mon 14 Dec

## Verdict: Ready with edits

Checked against all 17 checks. Every line of copy matches the brief. There is no "Get started free", no sign-up link, no price, no date and no "First 25 users free". It has the single Book a demo ask, the science claims word for word with their sources, and only links from the brief. Internal links are untagged correctly (taxonomy rule 6). The two issues below are about readiness for go-live, not wording errors.

## Issues

### 1. A claim that depends on another page (accuracy, CAP Code)

> Backed by spacing and recall research, linked to every source. (AL, Message by job)

- **Problem:** this is an approved line, but it is only true if https://learnt.ai/embed-science links every source when this page goes live. Right now `science.md` has `[HUMAN: full reference and link]` for all ten sources, and the brief gives author and year only. A claim that isn't true at the moment it's published is misleading (CAP Code: claims must be substantiated; CLAUDE.md rule 4, "Ads follow the rules").
- **Fix:** add a build condition: "Show this line only if the science page's source links are live. Otherwise, show the heading 'Backed by science.' alone." Make the same condition part of the science page review.

### 2. Strip the reviewer markers before build (placeholders, check 17)

> (AL) / (AL, Message by job)

- **Problem:** these are internal markers inside the copy lines. The draft's notes already say to strip them, but the builder works from the copy itself.
- **Fix:** remove them from the copy, or put a build note at the top of each section: "remove all (AL) markers".

## Confirmed, no change needed

- Leaving out "First 25 users free" before launch fits the brief's "Before launch" note and the taxonomy (EASE is post-launch only). It's flagged.
- The demo outline in section 9 is marked `[HUMAN]` and flagged (flags.md, "Website copy"). It must be confirmed before go-live. Don't publish the proposed bullets until Dave confirms them.
- Using three of the five short security lines is allowed. The two held back are flagged.
- The Kerfoot wording "by email" describes the trial, not how Embed delivers nudges. It's the brief's approved wording, so it stays word for word.
