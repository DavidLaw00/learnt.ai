# David's existing LinkedIn connections: CEO / MD and HSE / SHEQ

```
Purpose: Waalaxy-ready LinkedIn messages for David Law's existing connections, to book demos and free sign-ups before launch
Audience: CEO, MD or senior leader (primary); Risk, compliance or assurance lead (HSE / SHEQ, closest brief row)
Channel / placement: LinkedIn direct messages via Waalaxy, from David Law's account, existing 1st-degree connections only
Brief sections used: Embed at a glance, The product, Audience, Use cases (Health and safety), Messaging, Calls to action (incl. Before launch), Voice and style, Guardrails
Research used: none. Comms pack: embed-comms (signed off by Aidan Brooks, 4 Dec 2026), adapted with David, 9 Dec 2026
Experiment: none yet [HUMAN: no experiment registry or taxonomy exists; assign an ID when marketing/growth/taxonomy.md is set up]
Launch timing: pre-launch (wording must change from launch day, see "Timing")
Status: draft
```

## Who this is for

- **David's existing 1st-degree connections** who are CEOs or MDs, or lead health and safety (HSE, SHEQ). No connection request step.
- **Owner check first.** HubSpot is the single source of truth: one person, one owner, one active sequence. Aidan owns L&D, culture and early-careers contacts. Load only CEO and HSE contacts that HubSpot shows as David's, with no other active sequence.
- **Lists:** `Embed DL - CEO - [Region] - [Sector]` and `Embed DL - HSE - [Region] - [Sector]`. One campaign per region and time zone, zone in the name.

## The sequence

| Step | When | Content |
|---|---|---|
| 1. Opener | Day 0 | Message 1 below, with the tailored line |
| 2. Coming soon | About 7 days later, no reply | Message 2 |
| 3. Coming very soon | About 14 days after the opener, no reply | Message 3 |

- Never more than three messages per person. Stop at the first reply.
- Waalaxy: a messages-only sequence for existing connections, no invitation step. [VERIFY: pick the matching sequence in Waalaxy's sequence templates list]
- Links: only the free-access page and the 30-minute demo page, at most two per message.

## Tailored line (Waalaxy custom variable `m1`)

One sourced, current, positive fact per organisation, in the pattern for the audience.

| Audience | Pattern | Fallback when there's no solid fact |
|---|---|---|
| CEO / MD | "I've seen [organisation] is [driving its published goal or programme], and we feel we can help." | [HUMAN: leave blank, or approve "We'd value speaking to leaders who want to see where capability is strong across their organisation."] |
| HSE / SHEQ | "I've seen [their published safety commitment], and we'd value speaking to people who lead on health and safety." | "We'd value speaking to people who lead on health and safety." |

Signed-off CEO example: "I've seen SE is driving safety and local talent under Vision 2030, and we feel we can help."

**Research rules**
- One fact per organisation, from their own site, annual or sustainability report, gov.uk or reputable trade press.
- Open the page itself. A search snippet is not a source. Published in the last 18 months.
- Positive only. Never job cuts, incidents, fatalities, investigations, fines, legal cases, financial distress, poor results, politics or leadership departures.
- 35 words at most. Same organisation, same line.
- No solid fact: use the fallback. Never guess, never invent.
- In Waalaxy, store the line in `m1`, the source URL in `source`, and the audience code in `track` (`CEO` or `HSE`; `SKIP` for anyone outside the audience). Source URLs live in Waalaxy and HubSpot, not in this repository.

## Message 1: opener

### CEO / MD

> Hi {{firstName}},
>
> We've been connected for a while, and I wanted to reach out personally because Aidan Brooks and I have built something I think you'll find interesting. {{m1}}
>
> It's called Embed. It gives leaders a live view of capability across sites and teams, with early warning where it's slipping and short, regular practice to keep it fresh.
>
> We go live on 12 January, free for the first 25 people: https://learnt.ai/introducing_embed
> Would you be open to a quick look before launch? We would love to explore this with you, but understand if there are other priorities currently.
> David

### HSE / SHEQ

> Hi {{firstName}},
>
> We've been connected for a while, and I wanted to reach out personally because Aidan Brooks and I have built something I think you'll find interesting. {{m1|We'd value speaking to people who lead on health and safety.}}
>
> It's called Embed. It keeps safety know-how fresh long after sign-off, with short, realistic scenarios built from your own procedures, no more than 3 minutes a week, so the right call becomes second nature on the job. You can also see where it's holding and where it's starting to slip.
>
> We go live on 12 January, free for your first 25 people: https://learnt.ai/introducing_embed
> Would you be open to a quick look before launch? We would love to explore this with you, but understand if there are other priorities currently.
> David

## Message 2: coming soon (about 7 days, no reply)

The opener already carries the free-access link, so message 2 uses the demo link instead.

### CEO / MD

> {{firstName}}, coming soon: Embed goes live on 12 January. Some organisations fall short because they assume capability is there until a KPI slips. The best first step is usually for whoever leads operations, people or safety at {{company}} to take a look. Who would be the right person? Happy to show them, or both of you, in 30 minutes: https://tidycal.com/aidanbrooks/embed-30
> David

### HSE / SHEQ

> {{firstName}}, coming soon: Embed goes live on 12 January. Some organisations fall short because they rely on a sign-off matrix that is rarely revisited. Embed keeps safety know-how fresh after sign-off, built from your own procedures, and shows where it's holding. Would a 30-minute look, on one of your own procedures, be useful? https://tidycal.com/aidanbrooks/embed-30
> David

## Message 3: coming very soon (about 14 days, no reply)

### CEO / MD

> {{firstName}}, we're live very soon. Some organisations fall short because they assume capability is there until a KPI slips. For {{company}}, it means knowing where your teams are strong or exposed before an incident, audit or lost bid tells you. Your team can start with 25 people free, no risk and no obligation. Point me to the right person and I'll set it up with them: https://tidycal.com/aidanbrooks/embed-30
> David

### HSE / SHEQ

> {{firstName}}, we're live very soon. Some organisations fall short because they rely on a sign-off matrix that is rarely revisited. For {{company}}, it means your critical procedures stay fresh months after sign-off, so the right call is second nature on the job, with early warning when it starts to slip. Free for your first 25 people, no risk and no obligation. Find out more: https://learnt.ai/introducing_embed, or book 30 minutes: https://tidycal.com/aidanbrooks/embed-30
> David

## Timing

- **Send windows, recipient's local time.** UK and Europe Mon-Fri 08:30-17:00. US and Canada Mon-Fri 08:30-17:00, one campaign per time zone. Saudi Arabia, Qatar, Kuwait, Bahrain, Oman Sun-Thu 08:30-16:00. UAE Mon-Fri 08:30-16:00. Asia-Pacific Mon-Fri 08:30-17:00, one campaign per time zone. Waalaxy working hours are one setting per account, so the account runs one region's window at a time.
- **Quiet period 21 Dec to 3 Jan.** Openers sent by about 12 Dec give message 2 before 19 Dec; message 3 then waits for 4 Jan. Otherwise start on 4 Jan.
- **Launch-day wording.** Before 12 Jan: "coming soon" / "live very soon". Launch week: "live today". After launch: "now open". Update any message still queued on 12 Jan.
- **Middle East senior leaders:** formal and respectful, open with "Hello {{firstName}}". English delivery only; never promise Arabic.

## Replies

A reply stops the sequence at once. Draft the reply for David to approve, answer within the recipient's working hours, log it in HubSpot (note and stage) and set the Waalaxy state (interested, not_interested, later_interested). Use the reply lines in the embed-comms pack, section 4. Every demo books into Aidan's diary: https://tidycal.com/aidanbrooks/embed-30. Ask them to bring one procedure so the demo uses their own content.

## Rules for these messages

- Never say Embed predicts incidents, proves or certifies competence, or measures behaviour or culture. HSE copy says Embed reinforces the right call and shows where knowledge is holding, not how people behave.
- No percentages, results, customer names or pilot-site names. No "proven".
- British English, no emoji, no exclamation marks, hyphens only.
- The only negative is the fall-short line, in messages 2 and 3.

## Changes from the signed-off comms pack (tell Aidan)

1. New opener for existing connections: "We've been connected for a while, and I wanted to reach out personally…", replacing the pack's opener structure.
2. The opener carries the free-access link and the 12 January date. The pack says no link in a LinkedIn opener, and "We go live in January".
3. HSE and Compliance tailored-line endings: "we're passionate about…" becomes "we'd value speaking to people who lead on…". The brief bans "passionate".
4. HSE body rewritten around keeping safety know-how fresh on the job, not the leaders' view.
5. CEO message 2 uses the demo link, not the free-access link, as the opener now has it.
6. HSE message 3: "early warning before the incident" becomes "early warning when it starts to slip", so it can't read as predicting incidents.

## Open before sending

- [ ] [HUMAN: The brief's "Before launch" note says Book a demo is the main action until launch and free sign-up isn't used. The opener leads with "free for the first 25 people" and the free-access page. Confirm this is intended, or swap the opener link for the demo link.]
- [ ] [HUMAN: The 12 January launch date, https://learnt.ai/introducing_embed and https://tidycal.com/aidanbrooks/embed-30 come from the comms pack, not the brief. Add them to the brief so every teammate can use them.]
- [ ] [HUMAN: Recipients will look at David's LinkedIn profile. The founders' profiles are out of date (brief open question). Update David's before the campaign starts.]
- [ ] [HUMAN: CEO fallback line: blank, or the suggested line above.]
- [ ] [VERIFY: open https://learnt.ai/introducing_embed and check it explains Embed well enough to support "a quick look", not only a sign-up form.]
- [ ] Brand review by brand-reviewer, then David's yes. Nothing goes into Waalaxy until then.
