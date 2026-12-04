Purpose: Confirm a waitlist sign-up and get people to the live launch and group demo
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

Postmark templates use the `learnt.ai_embed` layout, with the Embed logo at the top and the first line in larger bold. The welcome email carries an .ics calendar invite (for Apple Calendar and others) as an attachment. `waitlist-emails-build.py` builds the HTML and text bodies and the calendar links. Change the copy there, then update the templates in Postmark.

| # | Postmark alias | Sent | Subject |
|---|---|---|---|
| 1 | `embed-waitlist-welcome` | On joining | You're in: join us live on 12 January |
| 2 | `embed-waitlist-reminder-day-before` | 11 Jan 2027, 2:30pm GMT (skipped if they join later) | Tomorrow at 2:30pm: Embed goes live |
| 3 | `embed-waitlist-reminder-hour-before` | 12 Jan 2027, 1:30pm GMT (skipped if they join later) | Today's the day: we start at 2:30pm |

## 1. Welcome

We're so excited about 12 January, and you'll be one of the first in.

On launch day we'll run a live group demo for everyone on the waiting list. We'll introduce the new site and show you how Embed works. When you're ready, you'll be up and running in about 20 minutes, building capability from the training you already have. The first 25 places are free.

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

Join us at 2:30pm UK on Tuesday 12 January for a live group demo. We'll introduce the new site and show you how Embed works, so you can get started straight after.

[Join the Zoom]

See you tomorrow,
Aidan

Meeting ID 837 2271 6303

## 3. Hour before

**Today's the day. Embed is live and your free seat is ready.**

Join us at 2:30pm UK for a live group demo. We'll introduce the new site and show you how Embed works, so you can get started straight after.

[Join the Zoom]

See you shortly,
Aidan

Meeting ID 837 2271 6303

## How it's wired (Bubble branch `waitlist-emails`)

- The page workflow on "Join the waitlist" schedules the backend workflow `embed_waitlist_join` with the email, then closes the popup.
- `embed_waitlist_join` (runs with privacy rules ignored) stops if that email is already on the waiting list, so repeat sign-ups get nothing. Otherwise it saves the record (email in lower case) and schedules `embed_waitlist_send_email` three times: now, 11 Jan 14:30 GMT and 12 Jan 13:30 GMT. Reminders are skipped if their time has passed.
- `embed_waitlist_send_email` calls the API Connector call "Postmark - Embed Waitlist" with the template alias and, for the welcome, the calendar attachment.

## Calendar invite text

A group demo for everyone on the waiting list: it introduces the new site and shows how Embed works. The text leads with the problems Embed solves, taken from the brief's "The problem Embed solves", "Message by job" and "Embed at a glance". Built in `waitlist-emails-build.py` and used in the Google and Outlook links and the attached .ics.

Title: Embed by Learnt.ai: live launch and group demo

```
Embed by Learnt.ai goes live today. Join Aidan Brooks on Zoom for a group demo with everyone on the waiting list. We'll introduce the new site and show you how Embed works.

The problems Embed is built to solve:
• You can't see whether your people can actually do what matters until it goes wrong.
• What people learn fades without use, often before the moment it counts.
• A completion record shows someone sat a course. It doesn't show they can apply it on a busy Tuesday.
• Work is changing fast, and capability has to keep pace.
• Your people are already short of time, so more training isn't the answer.

We'll show how Embed keeps what matters fresh in no more than 3 minutes a week, and shows you, live, who can actually do what, where it's slipping and where the risk is.

The first 25 places are free.

Join Zoom: https://us06web.zoom.us/j/83722716303
Meeting ID: 837 2271 6303

Questions before then? Email hello@learnt.ai
```

## Notes

- The Outlook button opens Outlook on the web for work and school accounts (outlook.office.com).
- Every email has a Postmark unsubscribe link and a link to https://learnt.ai/privacy.
- The Zoom meeting has no passcode, so the link is the plain meeting link. If the Zoom details change, update the build script, rerun it, update the three Postmark templates and paste the new invite-attachments.json into the welcome schedule in `embed_waitlist_join`.
- [HUMAN: logo file URL] The header uses the Embed icon already hosted in Bubble. To use the full Embed wordmark, upload it in Bubble (Data, File manager), then set LOGO and LOGO_W/LOGO_H in the build script and update the templates.
