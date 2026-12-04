Purpose: How Embed waiting-list sign-ups reach HubSpot, and what is still to finish.
Audience: Internal (Dave, Bubble and HubSpot)
Channel / placement: Bubble backend workflow → HubSpot form submission
Brief sections used: Security and data (roles), Names, links and company details
Research used: marketing/research/tool-plans.md
Experiment: none (tracking backbone)
Launch timing: pre-launch
Status: ready for human

# Waiting list to HubSpot

Built 4 Dec 2026 on the Bubble branch `waitlist-emails` (version 53qcl) of the app `learntai`. Nothing is live until that branch is merged and deployed.

## Why a HubSpot form

- It needs no HubSpot token and no Zapier. HubSpot's form submission address takes only the account ID and the form ID.
- HubSpot stopped new "legacy private apps" (the usual token route) on 26 Oct 2026, and Webhooks by Zapier needs a paid Zapier plan. See `marketing/research/tool-plans.md`.
- It needs no new custom property. The waiting list is the active HubSpot segment **Embed waiting list** (list ID 31, created 4 Dec 2026): everyone who has submitted the form, updated automatically. Find it under CRM → Segments (Lists).

## What was built

| Where | What |
|---|---|
| HubSpot | Form **Embed waiting list** (made by Dave): Email field only. Form ID `7e4ec33c-c2f2-48e8-b759-31a63892536f`, account 149844720. |
| Bubble, API Connector | New collection **HubSpot Forms** (no authentication), with one call, **Embed waitlist - submit form**: `POST https://api.hsforms.com/submissions/v3/integration/submit/149844720/7e4ec33c-c2f2-48e8-b759-31a63892536f`. The body sends `email` and `lawful_basis` = `consent`, plus the page address and the name "Introducing Embed: waiting list". It's used as an action and initialised. |
| Bubble, backend workflow `embed_waitlist_join` | New last action, after the three emails are scheduled: **HubSpot Forms - Embed waitlist - submit form**, with email = the `email` parameter, trimmed and lower case. |

How it behaves:
- The workflow's first step already stops if the email is on the list. A repeat sign-up sends nothing to HubSpot.
- The HubSpot step runs last, so if HubSpot fails, the emails are already scheduled.
- Someone already in HubSpot gets the submission added to their record. Their other fields don't change.

## Tested

One real submission was sent from the Bubble editor on 4 Dec 2026, to an address Dave chose:
- HubSpot created the contact with **Record source: Form**, **Lifecycle stage: Lead** and the conversion "Introducing Embed: waiting list: Embed waiting list".
- A second submission added a second conversion to the same contact. It didn't make a duplicate.
- The first two submissions didn't save `lawful_basis`, because it wasn't on the form. After Dave added it as a hidden field, a third submission saved Consent.

### Branch preview test, 4 Dec 2026: failed, then fixed

- Dave signed up once on the branch preview. The page passed the email to `embed_waitlist_join` correctly, but every step inside read it as blank. The waiting-list record was saved with no email, the welcome went to Postmark with an empty "To" (nothing was sent), and HubSpot received an empty email (no contact was created).
- **Cause:** both waitlist backend workflows (`embed_waitlist_join` and `embed_waitlist_send_email`) read their parameters with a "current workflow item" reference. Bubble accepts it in the editor but returns blank when the workflow runs. Workflows built in the editor use an "API workflow parameter" reference instead.
- **Fix:** every parameter reference in both workflows was switched to the API workflow parameter form: the duplicate check, the new record, the three scheduled emails, the HubSpot step, and the Postmark step's to, template alias and attachments. Bubble reports no issues.
- **Re-test, 4 Dec 2026 (one sign-up): passed.** One waiting-list record was saved with the email. Postmark sent one welcome, with the calendar invite attached. The day-before and hour-before reminders were scheduled for 11 Jan 14:30 GMT and 12 Jan 13:30 GMT. HubSpot created the contact with Record source Form, Lawful basis Consent and Lifecycle stage Lead.
- The confirmation alert didn't appear. Its action ran, but it had no fade times set, and the app's Standard Alert style has a near-transparent background. Both were fixed: there's a new **Alert solid** style (solid primary colour, white text) and the fade is set to 300 ms in, 8 s hold, 300 ms out. Check it on the next test.
- **Alert seen, and duplicate check passed, 4 Dec 2026.** Dave saw the alert. The same address was then submitted twice more: both runs stopped at the first step, with no new email and no HubSpot submission. The alert style was then changed to the Secondary teal background, so it stands out from the page's dark blue. At Dave's request the text is white, at 19px bold: white on that teal (about 3:1) only meets the contrast guideline for large text.
- **Alert wording changed** (agreed with Dave), so it fits a first or a repeat sign-up: "Thank you. You're on the Embed waiting list. We've sent you an email with the details and a calendar invite. If you can't see it, check your junk folder."
- **Book a demo buttons:** both on `introducing_embed` now open https://app.learnt.ai/book-a-demo (the brief's link) in a new tab, instead of the TidyCal page directly. No UTM tags were added because there's no growth taxonomy yet.
- **Alerts now follow the app's pattern** (as on `join-the-community` and the Embed admin pages), at Dave's request. There are two alerts, **Alert Success** and **Alert Duplicate**, each shown for 5 seconds at the top of the page.
  - Alert Success uses the style **Alert success (teal)**: Secondary teal, surface-colour text, 14px semibold, no border. The text is as above.
  - Alert Duplicate uses the style **Alert duplicate (red)**: the app's red at 80%. The text is "You're already on the Embed waiting list. Look in your inbox, and your junk folder, for our email with the details and a calendar invite."
  - The Join button has two workflows. One runs when a search for the trimmed, lower-case email with role EmbedWaitingList finds nothing: it schedules `embed_waitlist_join` and shows Success. The other runs when it finds a match: it closes the popup and shows Duplicate. The backend duplicate check stays as a safety net.
  - **New privacy rule** on CommunityofPractice, **"Embed waiting list: duplicate check only"**: on waiting-list records only, a search can match on email and role, but no email can be seen. Without it, a logged-out visitor's search on email always finds nothing.
  - Trade-off, accepted by Dave: anyone can now tell whether an address is on the Embed waiting list. Emails themselves stay hidden.
  - The same gap affects the existing duplicate check on `join-the-community`, which was not changed: for community records, visitors can't search by email, so that check never fires for them.
The blank waiting-list record was deleted on 4 Dec 2026. Dave still needs to delete the two scheduled reminders the failed run left behind (Bubble editor → Logs → Scheduler).

## Sign-up form, confirmation and privacy page (4 Dec 2026)

All on the Bubble branch `waitlist-emails` (53qcl), so nothing changes on the live site until deploy.

- **Confirmation alert.** The Join button's workflow now ends by showing an alert at the top of the page (now 5 seconds; see the test notes above for the current alerts), after the popup closes: "Thank you. You're on the Embed waiting list. Look out for an email from us with the details and a calendar invite."
- **Consent text under the email field**, as Dave asked, with "recieve" corrected to "receive" and a link to https://learnt.ai/privacy: "We will not share your email with anyone. By joining the waiting list you consent to receive emails notifying you about the launch. See our privacy policy for more information."
- **Privacy page** (the existing `privacy` page, not the Embed one). A new section, **Embed waiting list and launch emails**, sits at the end of the policy. It covers what is collected (email address only), what it's used for (confirmation, reminders before the launch session, news when Embed is available), the legal basis (consent), how to withdraw (email hello@learnt.ai), that the email isn't sold or shared for anyone else's purposes, that service providers send the emails and hold the list in a CRM, and how long it's kept. It points back to the policy's existing "Data transfer to a third country" and "Your rights" sections. It names no providers and gives no fixed retention period, because neither is decided. `[HUMAN: review the privacy wording, ideally with whoever looks after data protection, before deploy]`
- The screenshot check couldn't run: the branch preview is password-protected. Check both pages on the preview.

## Still to do

- [x] **Hidden "Lawful basis" field added to the form** (Dave, 4 Dec 2026), with Consent as its default. A third test submission saved Lawful basis = Consent.
- [ ] **Dave: delete the test contact** in HubSpot, unless you want to keep it for the branch preview test. The HubSpot tools connected to Claude can't delete records.
- [ ] **Dave: test on the branch preview.** Sign up on the preview with a new address and check it appears in HubSpot once. Sign up again with the same address and check nothing new arrives in HubSpot or Postmark.
- [ ] **Re-initialise when convenient.** Bubble marks the call "should reinitialise" because the test value was reset to hello@learnt.ai. It still works as built; re-initialising sends one more submission.
- [ ] **After deploy: backfill.** People who joined before deploy aren't in HubSpot. Send them through the same form, alongside the decision on sending them the welcome email.
- [ ] **Check the form's settings:** whether it creates marketing contacts, and that its follow-up email and notifications are what you want. Postmark already sends the welcome. `[VERIFY: marketing contact billing on your HubSpot plan]`
