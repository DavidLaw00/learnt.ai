Purpose: Brief for the founders' LinkedIn banner (one design on both profiles), aligned with marketing/social/founder-profiles.md, plus a matching company page cover once the handle exists.
Audience: CEO, MD or senior leader; Head of L&D; Risk, compliance or assurance lead (anyone checking the founders before replying or booking)
Channel / placement: LinkedIn personal profiles of David Law and Aidan Brooks (background image); later the Learnt.ai company page cover
Brief sections used: Vision (approved lines), Embed at a glance (one line), Messaging (approved lines), Voice and style, Names, Guardrails, Open questions (social handles)
Research used: none with this spec. Size 1584 x 396 px comes from marketing/social/founder-profiles.md and is [VERIFY]; not yet in marketing/research/
Experiment: none (the profiles are the landing page for outbound and founder-post experiments; keep the banner stable during a round)
Launch timing: both (no call to action on the banner, so nothing switches on 12 January)
Status: draft

# Brief: founder LinkedIn banner

Asset SO-1 (and SO-3 later) in `marketing/creative/asset-list.md`. Read `marketing/creative/visual-direction.md` first.

## Job and audience

**Job:** when a prospect opens David's or Aidan's profile (from Dave's outreach, a post, press or Product Hunt), the banner tells them in two seconds what the company does, and makes both founders read as one company. It frames the headline and the About text from `marketing/social/founder-profiles.md`; it doesn't compete with them.

**Audience:** busy leaders checking who is contacting them. They want credibility, not a sales pitch.

## Single message

**Your people, measurably better at what matters.** (Brief, Messaging: approved line. Matches the founders' headlines: "Embed: your people, measurably better at what matters".)

## On-image text (exactly as `founder-profiles.md`)

- Main line: **Your people, measurably better at what matters.**
- Smaller line: **Embed by Learnt.ai · learnt.ai**

Nothing else. No call to action, no date, no "launching soon", no prices, no "First 25 users free" (that wording is for launch day onwards, and the banner runs before and after). The URL is plain text, so no UTM tag; profile clicks are tracked through the Featured links and contact info (`marketing/growth/taxonomy.md`).

## Visual concept

"Human capability growing alongside AI, people at the centre", using the freshness line (visual direction, sections 2 and 3).

- **Left half (behind the profile photo):** quiet. Brand neutral, or a soft-focus photograph of people at work in natural light, low contrast so the founder's photo stands out. Nothing important here: the profile photo covers the lower left on desktop.
- **Across the full width:** the freshness line, low on the left (faded, partly hidden by the photo) and rising to full strength across the right half, kept solid by a few small, evenly spaced marks. No arrow, no axis, no numbers.
- **Right half:** the main line in the brand typeface, set large, right-aligned or left-aligned within the right half. The smaller line beneath it with the lockup. `[HUMAN: brand guidelines and logo files]`

Alternative if no photography is ready: brand neutral background, freshness line, text. This is fine and on-brand.

## Layout and safe areas

| Item | Spec |
|---|---|
| Canvas | 1584 x 396 px `[VERIFY: current LinkedIn profile background size; founder-profiles.md, not in research]` |
| Text zone | Right half only: x from about 820 to 1500 px; y from about 90 to 300 px. Keep at least 80 px clear of the right edge and the top. |
| Profile photo zone | Lower left: keep x 0 to about 560 px, y about 160 to 396 px free of anything important (desktop). |
| Mobile | Mobile crops the edges and places the photo differently `[VERIFY: mobile crop on LinkedIn]`. Test on a phone before going live; if the main line clips, move it towards the centre of the right half. |
| Format | PNG or JPG, under the platform's file limit `[VERIFY: not in research]`. Export at 1584 x 396 px and at 2x (3168 x 792 px) for sharpness, then use whichever LinkedIn accepts. |

These safe areas are design precautions taken from the founder-profiles brief ("keep text to the right half; the profile photo covers the lower left, and mobile crops the edges"), not published LinkedIn measurements.

## Variants

| # | Variant | Use |
|---|---|---|
| SO-1a | Main banner, photography version | Both founder profiles |
| SO-1b | Main banner, graphic-only version | Fallback if no licensed photography by 11 Dec |
| SO-3 | Company page cover, same design | When the company page is confirmed, handle `[HUMAN: official handle]`. Size `[VERIFY: not in research]`; re-lay out to that size, don't stretch. |

One design on both founder profiles. Don't make a different banner for each founder.

## Accessibility

- Main line contrast at least 4.5:1 against what's directly behind it, measured on the final file (visual direction, section 7). The main line at least 56 px tall at 1584 px wide.
- LinkedIn profile background images don't take alt text as far as we know `[VERIFY]`, so the banner must not carry any information that isn't also in the headline or About text. It doesn't: both lines repeat what's in the profile.
- Alt text for reuse elsewhere: "Your people, measurably better at what matters. Embed by Learnt.ai, learnt.ai."

## Checks before it goes live

- [ ] Wording matches exactly: "Your people, measurably better at what matters." and "Embed by Learnt.ai · learnt.ai"
- [ ] "Embed" capital E; "Learnt.ai" capital L, lower-case ".ai"
- [ ] No robots, glowing brains, classrooms or course imagery
- [ ] No people who could be mistaken for customers; generic, licensed, released `[HUMAN]`
- [ ] Viewed on desktop and phone with the real profile photo in place
- [ ] Dave approves; each founder approves it on their own profile `[HUMAN]`

## Deadlines

| Step | Date |
|---|---|
| Brief to `brand-reviewer` | Mon 7 Dec |
| Artwork draft | Thu 10 Dec |
| Dave approves | Fri 11 Dec (profiles are already `ready for human`, so the banner should be ready when they go live) |
| Uploaded by each founder | when the profiles go live `[HUMAN]` |
