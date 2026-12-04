Purpose: Confirm a waitlist sign-up and get people to the live launch onboarding session
Audience: CEO, MD or senior leader; Head of L&D (anyone who joins the waitlist)
Channel / placement: Postmark, stream `embed-waiting-list`, sent by the Bubble app from the introducing_embed waitlist form
Brief sections used: Embed at a glance, Pricing, Messaging, Voice and style, Names, links and company details
Research used: none
Experiment: none
Launch timing: pre-launch
Status: ready for human (copy written and approved by Dave in chat, 4 Dec 2026; live in Postmark, wired on Bubble branch `waitlist-emails`, not deployed)

# Embed waitlist emails

The launch date and the live session came from Dave in chat on 4 Dec 2026. They aren't in the brief yet; see `marketing/flags.md`.

Where Dave's draft differed from the brief, the brief's wording is used, as he agreed: "about 20 minutes" (not "within 30" or "under 30"), and "The first 25 places are free" (from the brief's Pricing section).

Postmark templates use the `learnt.ai_embed` layout. `waitlist-emails-build.py` builds the HTML and text bodies and the calendar links. Change the copy there, then update the templates in Postmark.

| # | Postmark alias | Sent | Subject |
|---|---|---|---|
| 1 | `embed-waitlist-welcome` | On joining | You're in: join us live on 12 January |
| 2 | `embed-waitlist-reminder-day-before` | 11 Jan 2027, 2:30pm GMT (skipped if they join later) | Tomorrow at 2:30pm: Embed goes live |
| 3 | `embed-waitlist-reminder-hour-before` | 12 Jan 2027, 1:30pm GMT (skipped if they join later) | Today's the day: we start at 2:30pm |

## 1. Welcome

We're so excited about 12 January, and you'll be one of the first in.

On launch day you'll get free access to Embed and a live link to onboard your team. You'll be up and running in about 20 minutes, building capability from the training you already have. The first 25 places are free.

**JOIN US LIVE TO GET STARTED**
Tuesday 12 January 2027
2:30pm GMT, on Zoom

*Capability that's known, not assumed.*

[Add to Google Calendar] [Add to Outlook] (calendar event 2:30 to 3:30pm GMT, with the Zoom link and meeting ID)

Looking forward to working with you then,
Aidan Brooks
Co-founder, Embed by Learnt.ai

## 2. Day before

**Tomorrow's the day. Embed goes live and your free seat will be ready.**

Join us at 2:30pm UK on Tuesday 12 January and we'll onboard your team together. It takes about 20 minutes.

[Join the Zoom]

See you tomorrow,
Aidan

Meeting ID 837 2271 6303

## 3. Hour before

**Today's the day. Embed is live and your free seat is ready.**

Join us at 2:30pm UK and we'll onboard your team together. It takes about 20 minutes.

[Join the Zoom]

See you shortly,
Aidan

Meeting ID 837 2271 6303

## Notes

- The Zoom link has HubSpot's per-contact tracking codes removed.
- The Outlook button opens Outlook on the web for work and school accounts (outlook.office.com).
- Every email has a Postmark unsubscribe link and a link to https://learnt.ai/embed-privacy.
- The meeting ID is shown as given. The passcode is only inside the link, so anyone typing the ID by hand will be asked for it.
