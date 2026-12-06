Purpose: Make sure anyone who asks not to be contacted is marked "Do not contact" in HubSpot and removed from Waalaxy and any email list, whichever tool they asked through.
Audience: Internal (Dave, building in Zapier and HubSpot)
Channel / placement: HubSpot, Zapier, Waalaxy, Microsoft Teams; the email tool once chosen
Brief sections used: Security and data (roles, rights)
Research used: none. `marketing/research/outreach-tools.md` doesn't exist yet, so every Zapier trigger and action is `[VERIFY]`
Experiment: none
Launch timing: both
Status: draft

# Zap 01: opt-out from any source

**Builder and owner:** `[HUMAN: Dave, or whoever he names]`. Built first, before any other zap is switched on.

## The rule

**HubSpot's `embed_do_not_contact` checkbox is the master switch.** Every opt-out, from any route, ends with that box ticked. Zap 01A then spreads it to the other tools. Nothing ever unticks it automatically.

## Where opt-outs arrive, and who ticks the box

| Route | What the person does | Who ticks `embed_do_not_contact` | Also, straight away |
|---|---|---|---|
| LinkedIn reply to Dave's Waalaxy outreach | Says "not interested", "stop", or similar | Dave, by hand | Dave adds them to Waalaxy's do-not-contact list himself, at the same moment. Don't wait for the zap |
| Email to hello@learnt.ai | Asks not to be contacted | Whoever reads hello@ | Reply to confirm, if appropriate |
| On a demo call or by phone | Asks not to be contacted | The person on the call | |
| HubSpot marketing email | Clicks unsubscribe | **Zap 01B**, automatically | |
| The email tool, once chosen `[HUMAN: which tool]` | Clicks unsubscribe | **Zap 01C** (to build when the tool is chosen) | |
| Any other route | | Whoever hears it | |

Set `embed_opt_out_source` at the same time when ticking by hand (LinkedIn, Email, Call, Other).

**Erasure requests** ("delete my data") are not opt-outs. They're handled by hand in every tool, and belong in `marketing/automation/data-protection.md` (not yet written). Until then, forward any such request to Dave `[HUMAN: who handles data-subject requests]`.

---

## Zap 01A: spread "Do not contact" to every tool

| | |
|---|---|
| **Trigger** | HubSpot → **New contact property change** (or the nearest equivalent), watching `embed_do_not_contact` `[VERIFY: trigger name, and that it can watch a custom property]` |
| **Filter** | Continue only if `embed_do_not_contact` is `true` |

| Step | App → action | Field mapping |
|---|---|---|
| 1 | HubSpot → **Find contact** by record ID `[VERIFY]` | ID from the trigger. Returns the current `embed_opt_out_date`, `embed_opt_out_source`, contact owner |
| 2 | Formatter → Text → Default value | Input: existing `embed_opt_out_date`. Default: today's date (Zapier's "now" value `[VERIFY: name of the built-in time field]`) |
| 3 | Formatter → Text → Default value | Input: existing `embed_opt_out_source`. Default: `Other` |
| 4 | HubSpot → **Update contact** | `embed_opt_out_date` ← step 2. `embed_opt_out_source` ← step 3. `embed_outreach_status` ← `Negative` only if the source is LinkedIn (skip otherwise) |
| 5 | **Waalaxy** → add to do-not-contact list `[VERIFY: does Waalaxy's Zapier app have any action at all? Waalaxy's own API describes one do-not-contact list per account (seen 5 Dec 2026), but whether Zapier can reach it is unconfirmed]` | If the action exists: match on the LinkedIn profile URL, which HubSpot doesn't hold by default `[HUMAN: add a LinkedIn URL property, or keep this step manual]`. **If not, skip step 5** and rely on step 7 |
| 6 | HubSpot → **Create task** for the contact owner `[VERIFY: action name]` | Title: "Complete opt-out: Waalaxy do-not-contact list, HubSpot email unsubscribe, email tool". Due: today |
| 7 | Microsoft Teams → **Send channel message** `[VERIFY]` to the leads channel `[HUMAN: channel name]` | Text below |
| 8 | Email tool → unsubscribe or suppress `[HUMAN: tool not chosen]` | Add when the tool is chosen. If the email tool is HubSpot itself, see step 6 |

**Teams message (no names or emails in Teams):**

> Opt-out recorded ({step 3 source}). Finish it today in Waalaxy and HubSpot email. Record: {HubSpot contact link}

The HubSpot contact link is `https://app.hubspot.com/contacts/{portal ID}/record/0-1/{contact ID}` `[VERIFY: link format in your account]`.

**Why the HubSpot email unsubscribe is a manual task:** a contact's email subscription status may not be settable through Zapier `[VERIFY: Zapier HubSpot actions]`. If it is, add it to step 4 and drop it from the task.

**How fast:** `[HUMAN: set the target, for example the same working day]`. The task and alert make it visible; Dave's daily check of open tasks makes it happen.

---

## Zap 01B: HubSpot email unsubscribe → tick the box

| | |
|---|---|
| **Trigger** | HubSpot → New contact property change, watching **Unsubscribed from all email** (`hs_email_optout`) `[VERIFY: whether Zapier can watch this built-in property]` |
| **Filter** | Continue only if the value is `true` **and** `embed_do_not_contact` is not already `true` |
| **Step 1** | HubSpot → Update contact: `embed_do_not_contact` ← `true`; `embed_opt_out_source` ← `Email` |

Ticking the box fires zap 01A, which does the rest.

**If Zapier can't watch that property,** use this instead: in HubSpot, build a saved contact list "Unsubscribed but not marked" (Unsubscribed from all email is true **and** Do not contact is not true). Each working day, bulk-edit everyone in it to tick Do not contact. The list should be empty after each check.

---

## The guard in every other zap

Every zap that could lead to marketing or outreach checks `embed_do_not_contact` first and stops the marketing steps if it's ticked. Booking and sign-up zaps still record the event (the person asked for it), but their alert says so; see zap 02, step 8. Unticking the box is a human decision, recorded with a reason (for example new, written consent).

## Error handling

- Zapier error notifications: on, sent to Dave immediately `[VERIFY: Zapier notification settings]`.
- If step 5 fails, the zap must still reach steps 6 and 7. Put step 5 **after** step 7 if Zapier halts on errors `[VERIFY: whether your plan has error-handling paths]`.
- Backstop: HubSpot dashboard report 6 ("Do not contact is true", count) should only ever grow. A drop means someone unticked a box; ask why.

## Test plan (dummy records only)

Use a test contact: first name `Test`, last name `Optout R0`, email `[HUMAN: a test inbox you control]`, First-touch experiment `EXP-R0-00`.

| # | Do | Expect |
|---|---|---|
| 1 | Tick Do not contact by hand, leave source blank | Opt-out date = today, source = Other, task created, Teams message with a link and no name |
| 2 | Untick, change the date to yesterday, tick again | Date stays yesterday (not overwritten); a second task and alert arrive |
| 3 | Untick | Nothing happens (filter stops it) |
| 4 | Set source = LinkedIn, then tick | Outreach status = Negative |
| 5 | Mark the test contact "Unsubscribed from all email" in HubSpot | Zap 01B ticks Do not contact with source Email, then 01A runs. If using the saved list instead, the contact appears in it |
| 6 | Waalaxy step (only if it exists) | Test only with a LinkedIn profile Dave owns. Never a real prospect |
| 7 | Clean up | Delete the test contact and its tasks |
