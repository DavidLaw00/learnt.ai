# learnt.ai: Embed launch marketing

This repository holds the marketing work for a major, multi-channel launch of **Embed**, by Learnt.ai: press, paid ads, search, social, communities, launch sites such as Product Hunt, and outbound.

**The commercial goal is a calendar full of qualified demos (booked in TidyCal), which become sign-ups after launch.** Attention matters only as far as it feeds that. Every piece of work is a tracked experiment, so each round gets better than the last.

## Rule 1: the brief is the source of truth about Embed

Read `docs/embed-brief.md` in full before writing anything. It is the only source of facts, numbers, claims and approved wording about Embed.

- Use only what is in the brief. If something you need isn't there, don't invent it: add it to `marketing/flags.md` and leave a placeholder.
- Quote numbers, prices and science claims exactly, with their sources.
- If anything else (this file, an agent definition, research, a platform) disagrees with the brief, the brief wins. Flag the conflict.
- Never edit `docs/embed-brief.md`. Only a human changes it.

## Rule 2: facts about the outside world need a source and a date

Publications, communities, launch sites, ad platforms, search volumes, character limits and platform rules change often. Any fact that isn't about Embed:

- must come from research with a source link and the date it was checked
- is marked `[VERIFY]` if it couldn't be confirmed from the source itself
- lives in `marketing/research/` so everyone uses the same version.

Never present a guess about a publication, audience size, cost or rule as fact.

## Rule 3: the team drafts, humans act

The team plans and writes. It never:

- sends an email or pitch, or contacts a journalist, community or person
- posts, publishes, submits a listing or schedules anything
- buys ads, sets budgets or commits spend
- creates accounts or signs up for anything.

Everything ends as a draft marked `ready for human`. Humans run the tools (Waalaxy, Zapier, Buffer, TidyCal, the email tool and the CRM) and switch on anything that sends or posts.

## Rule 3a: no personal data in this repository

Never write prospects' or customers' names, emails, LinkedIn URLs or other personal details into the repository. Lists of people live in Waalaxy and the CRM, not here. Data files hold aggregate counts by experiment ID only. If someone pastes raw personal data, use only the aggregates and say it should be deleted.

## Rule 4: earn attention honestly

These apply to every channel, and the brand reviewer enforces them.

- **No fake activity.** No fake accounts, sock puppets, vote rings, bought upvotes, bought reviews or "organic" posts that hide who wrote them.
- **No vote-begging.** On Product Hunt, Hacker News, Reddit and similar, ask for feedback and attention, never for upvotes. Follow each site's own rules, which the researcher records.
- **Always disclose.** Anyone posting about Embed says they're from Learnt.ai.
- **Respect community rules.** Check each group's self-promotion rules before drafting for it, and give value first: a useful post, not a pitch.
- **Ads follow the rules.** UK advertising rules (the CAP Code) require claims to be backed by evidence. The brief's approved claims are the evidence; nothing else is.
- **People's details.** Record only publicly listed, work-related contact routes such as newsdesks, submission forms and published bylines, with a source. No private or personal contact details.

## Placeholders

- `[HUMAN: what is needed and why]` means a person must supply or decide something.
- `[VERIFY: what to check, and where]` means an outside fact must be confirmed before use.

Search for both before anything goes live.

## Open questions and known gaps

**The brief's "Open questions" section is off limits.** Nothing listed there may be used, implied or worked around until a human answers it and moves the answer into the brief. The ones most likely to catch you out:

- **Taxes.** Use only the brief's wording: "Prices exclude local taxes, which are added at checkout where they apply." (Answered 29 November 2026.)
- **Local prices.** Quote a non-GBP price only from the brief's local price table, and only to an audience in that currency.
- **Integrations, and how people receive nudges.** Don't name email, Slack, Teams, an app or any LMS or HR system as a delivery route or integration.
- **Customer proof.** None exists.
- **Target size and sectors.** Not set. Plans may propose a focus, marked `[HUMAN: confirm]`, but copy must not name one.
- **Walkthrough film.** Don't describe its length or content.
- **Social handles.** Use `[HUMAN: official handle]`.
- **Sign-off.** Who approves agent-written content isn't decided. Every draft ends as `ready for human`.
- **The tool library closure.** Never announce it or give a date. Say "we've put our focus on Embed".
- **Founders' LinkedIn profiles.** They are out of date, and Aidan's says "free" and "around 30 minutes". Don't quote or link to them as a source. Any plan that sends people to the founders' profiles (founder posts, Product Hunt maker profiles, press bios) must flag that the profiles should be updated first.

**Not in the brief at all.** Use `[HUMAN: ...]`. The full list is in `marketing/flags.md`.

- Launch date, budget, KPI targets and target markets.
- Quotes from David Law or Aidan Brooks. The team may draft a suggested quote from the brief's approved lines, clearly labelled "draft quote for approval".
- Brand assets: logo, colours, fonts and screenshots.
- A media contact other than hello@learnt.ai, if one is wanted.

## The team

Teammate definitions live in `.claude/agents/` (fourteen in all). Each teammate owns one folder and doesn't write in anyone else's folder.

| Teammate | Owns | Folder |
|---|---|---|
| `launch-strategist` (lead) | Launch plan, phases, KPIs, budget proposal, assigning work, consistency, final hand-off | `marketing/launch-plan.md` |
| `market-researcher` | Facts about the outside world: publications, communities, launch sites, keywords, platform rules and specs, launch timing | `marketing/research/` |
| `copywriter` | Website, landing pages, use-case pages, pricing page | `marketing/web/` |
| `content-marketer` | Launch blog post, email sequences, bylined articles, sales one-pager, newsletter | `marketing/content/` |
| `pr-manager` | Press strategy, media list, press release, pitches, press kit, embargo plan | `marketing/press/` |
| `paid-media-manager` | Paid campaigns: structure, audiences, ad copy, budget split, testing, optimisation | `marketing/paid/` |
| `seo-conversion-specialist` | Keywords, on-page SEO, landing-page conversion, tracking and UTM plan, reporting | `marketing/seo/` |
| `social-media-manager` | Organic social from the company and founders, posting calendar | `marketing/social/` |
| `community-launch-manager` | Product Hunt and other launch sites, groups and communities, launch-day runbook | `marketing/community/` |
| `creative-director` | Visual and video briefs for every channel, ad creative specs, Product Hunt gallery, demo video script | `marketing/creative/` |
| `growth-lead` | Experiment system: taxonomy, registry, funnel, rounds, analysis, learnings | `marketing/growth/` |
| `outbound-sdr` | Target criteria, Waalaxy LinkedIn sequences, reply handling, demo playbook, follow-ups (no cold email for now) | `marketing/outbound/` |
| `automation-architect` | CRM design and Zapier specs connecting HubSpot, TidyCal, Waalaxy, Buffer, email, Microsoft Teams and the Bubble app | `marketing/automation/` |
| `brand-reviewer` | Checks every draft against the brief, these rules, ad rules and platform rules | `marketing/reviews/` |

Shared files:
- `marketing/flags.md`: the single list of everything that needs a human. Anyone adds; the strategist tidies; only a human resolves.
- `marketing/research/`: the single source for outside facts. Ask the researcher rather than searching separately.
- `marketing/growth/taxonomy.md`: the codes and naming rules every teammate uses for experiment IDs, UTMs, Waalaxy campaigns, Buffer posts and CRM sources.
- `marketing/growth/learnings.md`: what previous rounds taught. Read it before drafting anything for a new round.

## How work flows

1. The strategist plans and assigns. The researcher answers outside-fact questions.
2. Writers draft. Every draft starts with this header:
   ```
   Purpose:
   Audience: (a row from the brief's audience table)
   Channel / placement:
   Brief sections used:
   Research used: (files in marketing/research/, if any)
   Experiment: (ID from marketing/growth/experiments.md, and the variable this piece tests, or "none")
   Launch timing: pre-launch | post-launch | both
   Status: draft
   ```
3. The brand reviewer checks each draft and gives a verdict of **Ready**, **Ready with edits** or **Not ready**.
4. Writers fix and resubmit. Only **Ready** moves a draft to `ready for human`.
5. Status values: `draft`, `in review`, `changes needed`, `ready for human`.

`docs/team-playbook.md` sets out the launch phases and which teammates run in each.

## Bubble app and Paddle billing work

This is separate from the marketing team's drafting work (Rule 3 still applies to marketing). For the Bubble app `learntai` and Paddle billing:

- **Savepoint first.** Before each major change to the Bubble app (a new page, workflow, data type, API connection, or a batch of edits), create a Bubble savepoint on the branch being changed, with a message that says what is about to change. Tell the user its timestamp so it can be restored.
- **Branches, not live.** Work on a development branch (currently `manager-reporting`), never on Main or live, unless the user names one.
- **Give everything a clear name.** Every element, workflow, custom event, backend workflow, custom state, reusable and option set the agent creates gets a name that says what it is and what it does, so a person reading the editor can follow it without opening it. Never leave Bubble's defaults ("Group A", "Button B", "Text C", "Repeating Group D", "custom event 1").
  - **Elements:** element type, then purpose, in plain words, for example `Group Team summary`, `RG Team members`, `Text Member name`, `Button Export report`, `Input Date from`, `Popup Confirm cancel`. Use the same short type prefixes the page already uses.
  - **Workflows:** the trigger and what it does, for example `Button Export report clicked: build CSV`, `Page loaded: redirect if logged out`.
  - **Custom events and backend workflows:** verb and object, lower case with hyphens, for example `build-team-report`, `send-weekly-manager-summary`.
  - **Custom states:** what they hold, for example `selected_member`, `date_range_start`.
  - Rename any element or workflow the agent edits if it still has a default name, but don't rename things it isn't otherwise touching. List the new names in the change log entry.
- **Sandbox, not live.** Paddle work happens in the sandbox. Anything in the live Paddle account, and any deploy to live, is switched on by a human.
  - **One exception (allowed by David Law, 29 November 2026):** using a separate live API key that David creates and later revokes, the agent may create the live product catalogue (the Embed products and their prices, including country prices) and check it with price previews.
  - Nothing else in the live account: no verification, payout, webhook, payment link, payment recovery, customer, subscription or transaction changes.
- The billing design and its decisions are in `marketing/automation/paddle-billing-spec.md`.
- **Postmark MCP (`postmark` in `.mcp.json`): templates only** (allowed by David Law, 29 November 2026).
  - The agent may use `listTemplates`, `getTemplate`, `createTemplate`, `editTemplate` and `validateTemplate`.
  - It never sends email (`sendEmail`, `sendEmailWithTemplate`, `sendBatch`, `sendBatchWithTemplate`), and never uses `deleteTemplate`, suppression, bounce or webhook tools.
  - Show David the template text before creating or changing it.
  - The server token is a network secret for `api.postmarkapp.com` (header `X-Postmark-Server-Token`). It is never written in the repository or the chat.
  - Postmark tools stay off the auto-approve list, so every call asks first.
- **Name savepoints and keep the change log.** Name each savepoint `SP-NNN · Before: <what is about to change> · <branch>`, numbering on from the last entry in `marketing/automation/bubble-changelog.md`. After the change, add an entry at the top of that log with: the name, branch, time (UTC), timestamp, what changed (pages, elements, workflows, fields), and what restoring it would undo. Commit the log with the work.

## House style, in short

The brief's "Vision", "Our story", "Hopes and fears", "Voice and style", "Guardrails" and "Names, links and company details" sections are the full rules. The ones most often missed:

- **Names.** Write "Embed by Learnt.ai" on first mention where both are needed. Learnt.ai has a capital L and a lower-case ".ai". Embed has a capital E. Never promote Create.
- **Calls to action.** These follow the brief's calls to action, including its "Before launch" note. Before launch day, "Book a demo" (https://app.learnt.ai/book-a-demo) is the main action, and "Get started free" isn't used. From launch day, "Get started free" (https://learnt.ai/signup) comes first, and "Book a demo" is for people who want to see it first. Mark each draft `pre-launch` or `post-launch`. Use only links from the brief's tables, with UTM tags from the growth taxonomy.
- **Vision and story.** Use them for the why (About, founder posts, press, launch sites, openings of long pieces), not on product or use-case pages. Story numbers are exact: "a combined 35+ years in people development", "110 AI tools", "more than 34,000 users". Don't split the 35+ years between the founders. The only past employers that may be named are those in the brief's founders table. Never use the words "passionate" or "authentic".
- **AI fears.** Name a fear only to answer it with a hope and an action, and never end on fear. No job-loss predictions, no AI statistics or forecasts, never "AI will replace people".
- **The AI Community of Practice.** Mention it only to show Learnt.ai is part of the conversation (learnt.ai/join-the-community). Never use it, or any post in it, to sell or launch Embed.
- **Personal details.** Founders' personal phone numbers or emails are never used. Use hello@learnt.ai.
- British English. No exclamation marks, no emoji, no hype, including in ads and on launch sites.
- "You" and "your people", never "learners" or "users" outside pricing.
- Lead with human capability, performance and proof. AI sets the stakes; Embed is how people keep up. Not training.
- Embed is "capability reinforcement and assurance", never an LMS, course library or e-learning platform.
- Never say Embed is "proven", never give an Embed result as a percentage, never invent customers, quotes, testimonials or results.
- Certifications belong to Bubble, AWS, OpenAI and OpenRouter, not Learnt.ai. Hosting is in the US.
- No competitor names in any copy. Contrast with "courses", "completion records" or "your LMS". Bidding on or targeting competitor brand names is a human decision: don't propose it as part of the plan without flagging it.
- Words to avoid: revolutionary, game-changing, cutting-edge, seamless, leverage, empower, unlock, synergy, journey, best-in-class, AI-powered (as a headline), learners (outside pricing).
