# Hand-off: two admin emails for Embed billing (Postmark templates and Bubble wiring)

Written 29 November 2026 for a new Claude Code session.

**Status: done on 30 November 2026 (SP-020).** See `bubble-changelog.md`. One change from step 4A: the place-limit trigger is a separate workflow, `billing_place_limit_check`, scheduled alongside `9A`. Putting it inside `9A` wouldn't work, because `9A` refuses in its event condition and then runs no actions at all.

## Before you start (the person running the session)

1. In the environment settings (Learnt_Cloud1, then Edit, then Network secrets), add:
   - Host: `api.postmarkapp.com`
   - Header: `X-Postmark-Server-Token`
   - Value: the server token of the Postmark server the Bubble app already sends from. It's the server that owns the template `embed-intervention-notification` and the message stream `embed_transactional`.
2. Start a **new** session on branch `claude/great-volta-1t3ipu`. The Postmark MCP (`postmark` in `.mcp.json`) loads at start.
3. Say: "Follow `marketing/automation/postmark-admin-emails-handoff.md`."

## Rules for the session

- CLAUDE.md has the full Postmark rule: **templates only.**
  - Allowed: `listTemplates`, `getTemplate`, `createTemplate`, `editTemplate` and `validateTemplate`.
  - Never: send email, delete templates, or touch suppressions, bounces or webhooks.
- Show David each template's subject and body, and get his approval, **before** calling `createTemplate` or `editTemplate`.
- **Bubble:** branch `paddle-test` (`13psj`) only. Take a savepoint first and log it in `marketing/automation/bubble-changelog.md`. The next number is **SP-020**.
- Follow house style: British English, no exclamation marks, "your people" not "learners". Name no delivery route (no "email", "Slack" and so on for how people receive Embed). Use the brief's taxes wording if prices come up.
- Use no personal data in the repository. The Bubble Postmark call's sample "to" address is a real person; don't copy it into any file.

## Step 1: check what exists

`listTemplates`. Confirm `embed-intervention-notification` exists, and check whether a Layout template is in use; if one is, bind the new templates to the same layout. Read it with `getTemplate` and match its look.

## Step 2: create two templates (after David approves the text)

Draft text below. David may change it.

### Template A: `embed-place-limit-reached`

- **Subject:** Some people couldn't be added to Embed
- **Model:** `name`, `limit`, `billing_url`
- **Body:**

  > Hello {{name}},
  >
  > Your organisation has reached its Embed place limit of {{limit}}, so some people from your live audiences haven't been added yet.
  >
  > To add them, raise or remove the place limit on the Billing tab in Settings, or unassign people who no longer need Embed.
  >
  > [Go to Billing]({{billing_url}})
  >
  > Embed checks every day, so they'll be added automatically once there's room.
  >
  > Learnt.ai

### Template B: `embed-plan-ended`

- **Subject:** Your Embed plan has ended
- **Model:** `name`, `pause_date`, `billing_url`
- **Body:**

  > Hello {{name}},
  >
  > Your paid Embed plan has ended. Everything keeps working for now.
  >
  > From {{pause_date}}, only the 25 people assigned first will keep practising with Embed. Everyone else will be paused. Nothing is deleted, and you can restore them at any time from the Billing tab in Settings.
  >
  > To keep everyone, start a new plan before then.
  >
  > [Go to Billing]({{billing_url}})
  >
  > Learnt.ai

Run `validateTemplate` on each before creating it. Give both an HTML body and a text body.

## Step 3: Bubble calls

In the API Connector collection "Postmark" (`bTJjY0`), add two calls modelled on `Embed_Intervention_Notification` (`bVIeb`):
- POST `https://api.postmarkapp.com/email/withTemplate`, used as an action.
- Same headers.
- Body fields: `From` (noreply@learnt.ai), `To`, `TemplateAlias`, `MessageStream` (`embed_transactional`), and `TemplateModel` with the fields above.
- Use a placeholder sample "to". Don't initialise the call, because initialising sends a real email. If Bubble insists on initialising, ask David for a test inbox first.

**Recipients:** every admin in the organisation, meaning a search for Users where Organisation = org, Embed_Role = admin and email is not empty. Send to each one using "Schedule API workflow on a list" with a small backend workflow `billing_send_admin_email(user, kind, org)`, so each admin gets their own email with their own `name`.

**Billing URL:** the Website home URL plus `embed_admin_billing`. On test this includes `/version-…` automatically.

## Step 4: when each email is sent

### A: place limit reached

The refusal happens in the event condition of `9A wf_upsert_live_content_set_assignment` (`bVOxW`). When a condition fails, no actions run, so nothing can be recorded there. Do this instead:

1. Add a field `Organisation.billing_limit_email_sent_at` (date).
2. In `9A`, add a **first** action that runs only when the organisation is paying, has a place limit, the person isn't already billable, and the count is at or over the limit. That action schedules `billing_send_admin_email` with kind "limit" for all admins, **only if** `billing_limit_email_sent_at` is empty or older than 24 hours. It then sets `billing_limit_email_sent_at` to now.
3. Leave the existing gate as it is. Manual assignments already show the refusal pop-up, so only automatic audiences need the email.

### B: plan ended

In `paddle_webhook`, step `bVZID` sets `billing_plan_ended_at` on `subscription.canceled`. After it, add an action that schedules `billing_send_admin_email` with kind "ended" for all admins, with `pause_date` = event date + 14 days. Send it only when the organisation has more than 25 billable people, because otherwise nobody will be paused.

## Step 5: record and report

- Add the SP-020 entry to the change log.
- Update "Still to do before live" in `marketing/automation/paddle-billing-spec.md`: admin emails done, with the template aliases.
- Commit and push.
- Tell David:
  - the template aliases created
  - how to send himself a test from Postmark's dashboard, which the agent must not do
  - that he can test A by setting a low place limit on a paying sandbox organisation with a live audience
