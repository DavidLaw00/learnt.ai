# Embed launch: team playbook

How to run the marketing team for the public launch on **Tuesday 12 January 2027**. Updated 6 December 2026.

## What's done, and what the team does now

| Area | Status | Owner |
|---|---|---|
| Website (Bubble) | Built and approved | Dave. **Off limits to the team** |
| Outbound (Waalaxy research, LinkedIn and email) | Set up and running | Dave. **Off limits to the team** |
| HubSpot | Set up | Dave. The team may propose changes after reading the live set-up; see `CLAUDE.md` |
| **PR** | Drafted, not yet reviewed | `pr-manager` |
| **Buffer social campaign** (company and founder posts) | Not started | `social-media-manager` |
| **Paid ads** (LinkedIn and Google) | Not started | `paid-media-manager` |
| **Product Hunt, launch sites, communities** | Not started | `community-launch-manager` |
| **Content** (blog, one-pager, founders' note, customer kit) | Drafted and fixed; re-review due | `content-marketer` |
| **Creative** (images, banner, ad creative, video scripts) | Drafted; review due | `creative-director` |
| Tracking and reporting | Plan drafted | `seo-conversion-specialist`, `growth-lead`, `automation-architect` |

Every piece goes through `brand-reviewer`, then into Dave's daily review (`marketing/daily-review/`). Nothing is used until Dave approves it.

## The calendar

| When | What |
|---|---|
| **Mon 7 – Fri 11 Dec** | PR pack reviewed and to Dave (press release, pitches, media list, press kit). Content re-reviewed. Creative reviewed. Buffer campaign, paid plan and Product Hunt pack drafted. |
| **Mon 14 – Tue 15 Dec** | Dave approves the pitches. Buffer posts for the run-up to Christmas approved and queued by Dave. |
| **By Wed 16 Dec** | Embargoed pitches sent (by a human). |
| **Thu 17 – Fri 18 Dec** | Everything for January approved before the break: launch-week Buffer posts, ads (built, not live), Product Hunt listing and runbook. |
| **Sat 19 Dec – Sun 3 Jan** | Break. No pitches. |
| **Mon 4 – Mon 11 Jan** | Press follow-ups, final assets, ads checked, Product Hunt scheduled, launch-day rota confirmed. |
| **Tue 12 Jan (L)** | Embargo lifts 08:00 UK. Product Hunt (08:01 UK). Launch posts. Ads live. |
| **From Wed 13 Jan** | Two-week optimisation rounds, run by `growth-lead`. |

## Workstreams and prompts

Run three to five teammates at once. More than that costs more than it saves.

### 1. PR finish (now)
**Who:** `pr-manager`, `brand-reviewer`, with `launch-strategist` leading.
```
Using the team in .claude/agents and the rules in CLAUDE.md: pr-manager finishes and tidies the press pack in marketing/press/ (strategy, release, media list, pitches, press kit, bylines, follow-ups); brand-reviewer reviews every file; pr-manager fixes until Ready. launch-strategist writes the daily review pack.
```

### 2. Buffer, paid and Product Hunt (this week)
**Who:** `social-media-manager`, `paid-media-manager`, `community-launch-manager`, `brand-reviewer`, with `launch-strategist` leading.
```
Using the team in .claude/agents and the rules in CLAUDE.md: social-media-manager writes the Buffer campaign (calendar, company and founder posts, buffer-queue.csv) from now to 26 January; paid-media-manager writes the LinkedIn and Google plan, ad copy and budget split within the launch plan; community-launch-manager writes the Product Hunt pack, launch-site listings and value-first community posts. All link to live website pages with taxonomy UTMs. brand-reviewer checks everything. launch-strategist writes the daily review pack.
```

### 3. Creative and content close-out
**Who:** `creative-director`, `content-marketer`, `brand-reviewer`.
```
Using the team in .claude/agents and the rules in CLAUDE.md: brand-reviewer reviews the creative pack in marketing/creative/ and re-reviews the content in marketing/content/; creative-director and content-marketer fix until Ready.
```

### 4. Rounds (from 13 January, every two weeks)
**Who:** `growth-lead` (lead), `paid-media-manager`, `social-media-manager`, `brand-reviewer`.

Paste in **aggregate numbers by experiment ID** from ads, Buffer, HubSpot, TidyCal and analytics. Never paste names, emails or profile links.
```
Close Round [N] and plan Round [N+1]: growth-lead analyses these results by experiment ID [paste aggregates], records learnings and plans the next round; paid-media-manager and social-media-manager write the new variants; brand-reviewer checks them.
```

## What the team never does

- Touch Bubble or Waalaxy.
- Change HubSpot without first reading the live set-up and getting Dave's approval.
- Send, post, publish, schedule, buy or switch anything on. Dave and his team do every outward action.
- Store personal data in this repository.
- Invent facts, customers, quotes, results or statistics.
- Ask for upvotes, use fake accounts, or post without saying who it's from.
