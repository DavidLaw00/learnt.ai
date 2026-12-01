Purpose: How Embed billing works in Paddle Billing, and what the Bubble app must do to keep it right.
Audience: Internal (Learnt.ai team building the Bubble app and Paddle setup)
Channel / placement: Paddle Billing (sandbox first), Bubble app back end
Brief sections used: Pricing (bands, worked examples, monthly 25% uplift)
Research used: none
Experiment: none
Launch timing: both
Status: draft

# Embed billing in Paddle

## Decisions taken (by David Law, in chat, 27 November 2026)

- Prices **exclude** tax. Paddle is merchant of record and adds sales tax or VAT where it applies.
- The first 25 places are free on **both** annual and monthly payment.
- An organisation can import as many people as it likes. It pays only for **people with one or more active capabilities assigned** ("billable places").
- Monthly payment is charged as **one calculated total** (option A), so it matches the brief to the penny. Annual payment uses catalogue band prices.
- When billable places go up mid-term, the difference is **charged straight away, pro rata** (`proration_billing_mode: prorated_immediately`).
- When billable places go down, the decrease **applies at renewal**: no credit or refund mid-term.
- The app updates Paddle **once a day**, not on every change.
- An organisation has a Paddle subscription **only when it pays**: 25 or fewer billable places means no subscription. At 26 places it pays £48 a year (annual) or £5.00 a month (monthly).
- Embed is sold **in every currency Paddle supports**. Buyers see prices in their local currency. The Bubble site shows the local price too (to be built later).

[HUMAN: the first two decisions answer two of the brief's "Open questions" (VAT; monthly payment and the free 25). Move the answers into `docs/embed-brief.md` so marketing copy can use them.]

## Sandbox catalogue (built 27 November 2026)

Product: **Embed** `pro_01m8eewgcv6etnh0t1gcezq44p`, tax category `saas`.

| Price | ID | Unit price | Cycle | Quantity range | Tax mode |
|---|---|---|---|---|---|
| Places 26 to 250, annual | `pri_01m8eewge0946hf2kef2evgkx8` | £48.00 | yearly | 1 to 225 | external (excl. tax) |
| Places 251 to 500, annual | `pri_01m8eewgez4wqyk5rs2s9vese6` | £42.00 | yearly | 1 to 250 | external (excl. tax) |
| Places 501 to 1,000, annual | `pri_01m8eewgg0mtpsmae3hsd259hx` | £36.00 | yearly | 1 to 500 | external (excl. tax) |

There is no monthly catalogue price. Monthly subscriptions carry one non-catalogue price created per organisation (see below). Over 1,000 places is a custom price agreed per deal, so it has no catalogue price either.

These are **sandbox** IDs. Live IDs will differ once the catalogue is copied to production.

## How the app works out the bill

Let `n` = billable places (people with one or more active capabilities).

Places in each band:

- band 26–250: `max(0, min(n, 250) − 25)`
- band 251–500: `max(0, min(n, 500) − 250)`
- band 501–1,000: `max(0, min(n, 1000) − 500)`
- `n` over 1,000: stop and route to sales for a custom price.

**Annual:** one subscription item per band with a quantity above 0, each using that band's price ID above. Drop an item when its band quantity reaches 0.

**Monthly:** itemised by band, so checkout and invoices show how the total is made up. Each line is quantity 1 with a non-catalogue price (billing cycle monthly, tax mode `external`, product Embed):

| Line name shown to the customer (300 people, GBP) | Amount |
|---|---|
| Places 1 to 25: free | £0.00 |
| Places 26 to 250: 225 at £5.00 a month | £1,125.00 |
| Places 251 to 300: 50 at £4.375 a month | £218.75 |
| **Subtotal** | **£1,343.75** |

- Each line amount = places in band × monthly band price, rounded to the smallest currency unit.
- Show only the bands that have places in them, and always show the free line.
- In GBP the total is identical to rounding the whole total, because only the 251–500 line can have a half penny. In other currencies, rounding each line can differ from the whole-total rounding by one smallest unit at most.
- Checked in a sandbox preview (27 November 2026): £1,343.75 + £268.75 UK VAT = £1,612.50.
- When the number of people changes, the app replaces **only the lines whose amount changed**. An unchanged line keeps its price ID, so the pro-rata bill and email show only what actually changed.
- **Put the breakdown in the product name, not the price name.** Paddle's receipt emails show the product name and the billing cycle ("Monthly"), not the price name. Each line therefore uses a non-catalogue product named, for example, "Embed: places 26 to 250 (225 × £5.00)", with the price name "Monthly". Emails show amounts including tax.

### Sandbox test results (27 November 2026)

- 300 people, monthly: checkout paid with Paddle's test card on the Bubble `paddle-test` branch page (`/pay`). Paddle charged £1,343.75 + £268.75 VAT = £1,612.50 and created an active monthly subscription with the three lines and `org_id` in its custom data. The next renewal is 27 December 2026.
- Lesson: the first receipt email showed "Embed / Monthly" on every line, so the breakdown wasn't visible. Fixed by using product names as described above.
- Increase from 300 to 320 people on day 1: Paddle charged £87.49 + £17.50 VAT = £104.99 pro rata straight away. The next renewal is £1,431.25 + £286.25 VAT = £1,717.50.

**When `n` = 25 or fewer:** no Paddle subscription. The organisation is created in Paddle only when it first needs to pay.

## Currencies: local pricing strategy

Asked for by David Law, 27 November 2026: rounded local prices in every currency, on the same principle as the UK.

### The rule (same in every currency)

1. **Headline:** a round local "per person a month, paid annually" figure, the equivalent of the UK's £4. It's set from Paddle's exchange rate for £4 (27 November 2026), rounded to a natural price point (5, 7.50, 10, 35, 500, 800, and so on). If that would be more than 8% away from the exchange rate, it's rounded to two significant figures instead (for example 1,800 or 17).
2. **Annual band prices** keep the UK ratios exactly:
   - places 26–250: headline × 12 (UK £48)
   - places 251–500: 87.5% of band 1 (UK £42)
   - places 501–1,000: 75% of band 1 (UK £36)
3. **The same rules everywhere:**
   - the first 25 places are free
   - each rate applies only to the places in its band
   - monthly payment is 25% above the annual monthly equivalent, so paying annually saves 20%
   - monthly totals are rounded to the currency's smallest unit
   - over 1,000 is a custom price.
4. **Review** the table every six months, or sooner if an exchange rate moves more than 15% from the rate used here. Existing subscriptions keep their price until renewal.

### Price table (annual, per place per year, excluding tax)

The last column shows how far band 1 is from a straight currency conversion of £48.

| Currency | Headline a month | 26–250 | 251–500 | 501–1,000 | vs exchange rate |
|---|---|---|---|---|---|
| GBP (base) | 4.00 | 48.00 | 42.00 | 36.00 | — |
| USD | 5.00 | 60.00 | 52.50 | 45.00 | −4.8% |
| EUR | 5.00 | 60.00 | 52.50 | 45.00 | +4.4% |
| AUD | 8.00 | 96.00 | 84.00 | 72.00 | +1.6% |
| CAD | 7.50 | 90.00 | 78.75 | 67.50 | +0.2% |
| NZD | 10.00 | 120.00 | 105.00 | 90.00 | +4.4% |
| CHF | 4.50 | 54.00 | 47.25 | 40.50 | +2.7% |
| SEK | 50.00 | 600.00 | 525.00 | 450.00 | −6.8% |
| NOK | 50.00 | 600.00 | 525.00 | 450.00 | −2.2% |
| DKK | 35.00 | 420.00 | 367.50 | 315.00 | −2.2% |
| PLN | 20.00 | 240.00 | 210.00 | 180.00 | −6.6% |
| CZK | 120.00 | 1,440.00 | 1,260.00 | 1,080.00 | +2.5% |
| HUF | 1,800.00 | 21,600.00 | 18,900.00 | 16,200.00 | +1.5% |
| UAH | 250.00 | 3,000.00 | 2,625.00 | 2,250.00 | +5.6% |
| ILS | 17.00 | 204.00 | 178.50 | 153.00 | −2.3% |
| ZAR | 90.00 | 1,080.00 | 945.00 | 810.00 | −1.1% |
| INR | 500.00 | 6,000.00 | 5,250.00 | 4,500.00 | +2.5% |
| SGD | 7.00 | 84.00 | 73.50 | 63.00 | +3.3% |
| HKD | 40.00 | 480.00 | 420.00 | 360.00 | −2.7% |
| CNY | 35.00 | 420.00 | 367.50 | 315.00 | +0.1% |
| TWD | 170.00 | 2,040.00 | 1,785.00 | 1,530.00 | −1.9% |
| THB | 180.00 | 2,160.00 | 1,890.00 | 1,620.00 | +1.0% |
| JPY | 800 | 9,600 | 8,400 | 7,200 | −4.5% |
| KRW | 7,000 | 84,000 | 73,500 | 63,000 | −0.2% |
| VND | 125,000 | 1,500,000 | 1,312,500 | 1,125,000 | −7.9% |
| BRL | 30.00 | 360.00 | 315.00 | 270.00 | +2.0% |
| MXN | 100.00 | 1,200.00 | 1,050.00 | 900.00 | −2.5% |
| CLP | 5,400 | 64,800 | 56,700 | 48,600 | −0.8% |
| COP | 20,000.00 | 240,000.00 | 210,000.00 | 180,000.00 | +7.1% |
| PEN | 18.00 | 216.00 | 189.00 | 162.00 | −1.1% |

**Left on automatic conversion:**
- ARS and TRY, because high inflation would make fixed prices out of date within weeks. [HUMAN: confirm.]
- RUB, because Paddle doesn't sell to any country in RUB.

### How it's set up in Paddle (sandbox, 27 November 2026)

- Each annual band price carries **country price overrides** for the 29 currencies above. Paddle assigns each country to its currency; for example, 127 countries use USD and 47 use EUR. Automatic conversion stays switched on as the fallback for ARS and TRY.
- Checked by preview:
  - US: $60.00 / $52.50 / $45.00
  - Germany: €60.00 / €52.50 / €45.00
  - Japan: ¥9,600 / ¥8,400 / ¥7,200
  - Australia: A$96 / A$84 / A$72
  - India: ₹6,000 / ₹5,250 / ₹4,500
  - UK: £48 / £42 / £36
- **Monthly (non-catalogue price):** the app creates the price in the organisation's own currency, using:
  - total = `round(band1 × B1 × 1.25 / 12 + band2 × B2 × 1.25 / 12 + band3 × B3 × 1.25 / 12)`, to the currency's smallest unit
  - B1, B2 and B3 are that currency's annual band prices from the table.

  Example: 300 people in USD = 225 × $6.25 + 50 × $5.46875 = $1,679.69 a month.
- **A subscription's currency is fixed** when it's created. If an organisation moves country, it keeps its currency until someone changes it by hand.
- **Showing prices on the Bubble site:** ask Paddle for a pricing preview with the visitor's country (Paddle.js `PricePreview`, or `pricing-preview` from the back end). It returns these local prices.

[HUMAN: the brief only states GBP prices. Add the local headline figures to `docs/embed-brief.md` before any marketing copy quotes a non-GBP price.]

[HUMAN: the Paddle balance and payouts are in USD in the sandbox. Confirm which currency Learnt.ai wants payouts in on the live account (GBP, for example).]

## Checked totals (sandbox previews, GB address, 27 November 2026)

| Billable places | Annual, excl. tax | Monthly, excl. tax | Brief says |
|---|---|---|---|
| 100 | £3,600.00 | £375.00 | £3,600 / £375.00 |
| 300 | £12,900.00 | £1,343.75 | £12,900 / £1,343.75 |
| 1,000 | £39,300.00 | £4,093.75 | £39,300 / £4,093.75 |

Paddle added UK VAT at 20% on top for a GB buyer with no VAT number. Tax for other buyers is Paddle's job.

## Organisations

| Embed (Bubble app) | Paddle |
|---|---|
| Organisation | Customer (billing contact's email) + Business (organisation name, VAT or tax number, if any) + Address |
| Organisation ID | `custom_data.org_id` on the customer and on the subscription |
| Billable places | Subscription item quantities (annual) or the calculated monthly price |

1. **Upgrade (first paid place):** the app creates or finds the Paddle customer, then opens Paddle checkout with the items worked out above. The organisation ID goes in `custom_data.org_id`.
2. **Daily sync (once a day, per paying organisation):** recalculate `n` and compare it with what's billed.
   - **Up:** update the subscription items with `proration_billing_mode: prorated_immediately`. Paddle charges the pro-rata difference straight away.
   - **Down:** update the items with `proration_billing_mode: do_not_bill`. No credit is given, and the next renewal bills at the lower number.
   - **Down to 25 or fewer:** cancel with `effective_from: next_billing_period`, so the organisation keeps what it paid for until renewal and then has no subscription. If it climbs back above 25 before then, remove the scheduled cancellation.
   - **No change:** do nothing.
   - Always preview the update first (`subscriptions.preview`) and log the amount against the organisation.
3. **Webhooks:** listen for `subscription.created`, `subscription.updated`, `subscription.canceled`, `transaction.completed` and `transaction.payment_failed`, and store the subscription status on the organisation.
4. **Billing self-service:** use Paddle's customer portal (one portal session per request) for invoices, payment method and cancellation.

## Webhook (built and tested on Bubble branch `paddle-test`, 27 November 2026)

**Where:** Bubble app `learntai`, branch `paddle-test` (version `13psj`), backend workflow `paddle_webhook`. Sandbox URL: `https://learnt.ai/version-13psj/api/1.1/wf/paddle_webhook`. Paddle sandbox notification destination `ntfset_01m8egspqwjah2dxxcmvrxmzbj`.

**Events sent:** `subscription.created`, `.updated`, `.activated`, `.canceled`, `.past_due`, `.paused`, `.resumed`, `transaction.completed` and `transaction.payment_failed`. Only `subscription.*` events change data. The others are logged only.

**Security: verify by fetching back.** Bubble can't check Paddle's signature. So the workflow uses only the `notification_id` it receives, then fetches that notification from Paddle's API using a private sandbox API key, held in the Bubble API Connector collection "Paddle Billing (sandbox)". Only data returned by Paddle is trusted. Tested: a forged "cancelled" call with a made-up notification ID failed at the Paddle lookup and changed nothing.

**Steps:**
1. Log the event (`Embed_PaddleEvent`: event ID, type, notification ID, processed = no).
2. Stop if it isn't a `subscription.*` event.
3. Stop if this event ID has already been processed. Paddle retries, so the same event can arrive twice.
4. Fetch the notification from Paddle (`get_notification`).
5. Stop if no Organisation matches `custom_data.org_id` (the Organisation's unique ID).
6. Update the Organisation, but only if this event is newer than `billing_synced_at`, because events can arrive out of order. Fields updated:
   - `paddle_customer_id`, `paddle_subscription_id`
   - `billing_status` (active / past_due / paused / canceled)
   - `billing_cycle` (month / year), `billing_currency`
   - `billed_places` (from `custom_data.billable_people`)
   - `billing_next_billed_at`, `billing_period_ends_at`, `billing_scheduled_change`
   - `billing_synced_at`.
7. Mark the log row processed and link it to the Organisation.

**Privacy:** `Embed_PaddleEvent` is visible only to Embed owners. Organisation admins can see their own organisation's billing fields through the existing "Admin — own organisation" rule. Members can't see them.

**Tested end to end (27 November 2026):** changing the sandbox subscription's `org_id` to a test Organisation produced a `subscription.updated` event. The workflow filled in all the billing fields: active, month, GBP, 320, next bill 27 December 2026.

**Known gaps:**
- Fixed 29 November 2026: `get_notification` re-initialised with a real cancellation event, so the scheduled change's action and date are read.
- The checkout flow must put the Organisation's unique ID in `custom_data.org_id` and the billable count in `custom_data.billable_people` on every subscription it creates or updates.
- [HUMAN: before going live, create a live API key with minimum permissions (Notifications read, Subscriptions read and write, Customers read and write, Transactions read and write), a live collection or a switch in Bubble, and a live notification destination pointing at the live app URL.]
- [HUMAN: delete the test Organisation "Paddle Sandbox Test Organisation (delete after testing)" from the development database once testing is finished.]


### Kept apart from Paddle Classic (checked 29 November 2026)

The existing site's Paddle Classic subscriptions keep their own workflows. Embed billing doesn't read or change them.

| | Paddle Classic (existing site) | Paddle Billing (Embed) |
|---|---|---|
| Endpoint | `paddle_signup`, plus the `downgrade_to_*` and `Reset_Tokens` scheduled workflows | `paddle_webhook`, `billing_sync_org`, `billing_daily_sync` |
| How events are recognised | `alert_name` (for example `subscription_cancelled`) and `passthrough` (User ID) | `event_type` (`subscription.*`), then the event is re-fetched from the Paddle Billing API using its `notification_id` |
| What it changes | User fields (`awaiting_cancellation`, `cancellationid`, `manage_url`, tokens) | Organisation `billing_*` and `paddle_*` fields, and `Embed_PaddleEvent` |
| Paddle account | Classic vendor | Paddle Billing (sandbox now, live later) |

Guards in `paddle_webhook`:

- It stops unless `event_type` contains `subscription.`. Classic sends `alert_name` instead.
- It only acts on events it can fetch from Paddle Billing.
- It stops unless `custom_data.org_id` matches an Organisation.

When live Paddle Billing is set up, register **only** the `paddle_webhook` URL as its notification destination. Leave the Classic webhook URL as it is.

## Self-serve checkout (built on Bubble branch `paddle-test`, 27 November 2026; not yet tested by clicking)

**Decisions (David Law, 27 November 2026):**
- **Billable person:** someone with at least one active content set assignment on a **live** content set (content set `active` = yes and `archived_at` empty). Each person counts once.
- **Above 25:** the 26th person is blocked until the organisation has paid. Built as gates on the assignment and go-live workflows.
- **Currency:** Paddle picks it from the buyer's location. The admin doesn't choose.

**Page:** `embed_admin_billing`, a copy of the admin settings page, so it keeps the side menu, branding and the redirects for people who aren't logged in or aren't admins. It shows the number of people on live content sets, then one of:
- the current plan, if subscribed
- "You're using N of your 25 free places", under 25
- the upgrade message and **Pay monthly** / **Pay annually** buttons, from 25 to 1,000
- "Talk to us about a custom price", over 1,000.

**What the buttons do:**
1. A Toolbox **Server script** (on Bubble's server) builds the Paddle transaction. Places start at max(count, 26), split into bands, with lines named by band, local prices for 29 currencies as country overrides, and `custom_data` holding `org_id`, `billable_people` and `cycle`. No checkout URL is sent. Paddle's default payment link (sandbox: `https://learnt.ai/version-13psj/pay`) is only a fallback.
2. API Connector `create_transaction` (POST `/transactions`) sends it to Paddle.
3. Paddle's **overlay checkout** opens on top of the billing page: Paddle.js is in the page header, and a Toolbox "Run javascript" step calls `Paddle.Checkout.open({transactionId})`. When payment completes, the page reloads after 4 seconds to show the plan. After payment, Paddle creates the subscription, which carries the same `custom_data`, and the webhook fills in the Organisation's billing fields.

**Checked:** the script's GBP totals match the brief for 26, 100, 300 and 1,000 people, annual and monthly. Paddle previews for the UK, US and Germany use GBP, USD and EUR as expected.

**Lesson (Toolbox Server script):** dynamic values inserted into the script text make it fail, and so does "Website home URL" as an input. Keep the script text fixed and pass live values through its key/value inputs, which the script reads as `properties.keyvaluesobj`.

**Not built yet:** a "Billing" link in the admin side menu, and showing an error message if checkout can't be created. (The block at 25 and the daily update are now built.)

## Daily sync (built on Bubble branch `paddle-test`, 28 November 2026)

**Schedule:** each organisation gets a Bubble recurring event, `billing_daily_sync`, that runs once a day. The webhook starts it at 03:00 UTC the day after the first active subscription event arrives, and the flag `billing_sync_scheduled` stops it being set up twice. The event runs the backend workflow `billing_sync_org`.

**What `billing_sync_org` does:**
1. Stops if the organisation has no subscription ID.
2. Fetches the subscription from Paddle (`get_subscription_raw`).
3. Counts the billable people now (the same definition as everywhere else: unique people with an active assignment on a live content set).
4. A server script decides what to do:

   | Situation | Result | What is sent to Paddle |
   |---|---|---|
   | Subscription not active or trialing (for example, past due) | `SKIP:<status>` | Nothing |
   | Over 1,000 people | `SKIP:over_1000` | Nothing. A custom price needs a person. |
   | 25 or fewer, no cancellation scheduled | `CANCEL` | Cancel at the end of the period |
   | 25 or fewer, cancellation already scheduled | `NONE` | Nothing |
   | Same count as billed, nothing scheduled | `NONE` | Nothing |
   | More than billed | update body | New items, `prorated_immediately`: the difference is charged now |
   | Fewer than billed (still over 25), more than 3 days before renewal | `NONE` | Nothing. Paid places are kept until renewal (SP-023) |
   | Fewer than billed (still over 25), in the last 3 days before renewal | update body | New items, `do_not_bill`: the lower amount applies from renewal |
   | Back above 25 with a cancellation scheduled | update body | `scheduled_change: null` (plus new items if the count changed) |

   Every update also sets `custom_data.billable_people` to the new count, so the webhook updates `billed_places`.
5. Records the result and the time on the Organisation (`billing_sync_result`, `billing_sync_checked_at`).

**Line items:** the free line keeps its existing price. A band line whose amount hasn't changed keeps its price ID, so the pro-rata charge and the email show only what changed. A changed band line becomes a new non-catalogue price on one of the fixed band products:

| Band | Sandbox product |
|---|---|
| Places 26 to 250 | `pro_01m8gpgqy6z188ck3ppvjj4ajy` |
| Places 251 to 500 | `pro_01m8gpgr11k18b98asy8pd2ey3` |
| Places 501 to 1,000 | `pro_01m8gpgr46g9nqwaprx0avcyrq` |

The price name carries the count, for example "Monthly (5 places)". Amounts are in the subscription's own currency, from the local price table.

**Checked (Paddle preview, 28 November 2026):** Spice Ltd, monthly GBP, going from 26 to 30 people. Paddle accepted the update and would charge £19.50 + £3.91 VAT = £23.41 now: the new £25.00 line pro rata, minus the old £5.00 line pro rata. The next renewal would be £25.00 + £5.00 VAT.

**Testing:** Embed owners see "Owner only: sync this organisation with Paddle now" on the Billing page. It runs the same workflow straight away.

**Live:** band products created 29 November 2026 (see "Live catalogue"); their IDs are in `BP_LIVE` in the server script (SP-015). The live API base URL switch was done in SP-013.

**Paid places last until renewal (SP-023, 30 November 2026, decided by David Law).** Once paid for, a place stays paid until the next bill, so an admin can unassign one person and assign another without paying twice. Increases are charged when the count goes above the paid places. Decreases are applied only in the last 3 days before `next_billed_at`, which gives the daily sync three chances before the renewal. Dropping to 25 or fewer still schedules a cancellation at the end of the period straight away. `custom_data.billable_people` (and so `billed_places`) holds the paid places, not the count in use.

**Failed charge on an increase (SP-023).** Increases are sent with `on_payment_failure: apply_change`. If the card fails, Paddle applies the new places and the subscription becomes `past_due`. The past-due banner shows, the sync makes no further changes while it's past due, and Paddle's dunning retries. If dunning fails, Paddle cancels, and the plan-end pause applies 14 days later. Extra people therefore can't stay active indefinitely without payment. Assignments aren't blocked while past due (open point).

## Manage billing and the upgrade prompt (built on `paddle-test`, 28 November 2026)

- **Manage billing:** the "Payments and invoices" card on the Billing page creates a Paddle customer portal session (`create_portal_session`) each time it's clicked and opens the portal's overview link in the same tab. Paddle handles the payment card, invoices, receipts, payment history and cancellation. A cancellation made in the portal comes back through the webhook like any other.
- **Upgrade prompt at 26:** if an organisation isn't paying and an assignment would take it past 25, the pop-up asks the admin to choose a plan. The buttons are "Not now" and "Choose a plan", and "Choose a plan" goes to the Billing page. Nobody is assigned, so the admin assigns them again once the plan is active.

## In-app billing (built on `paddle-test`, 28 November 2026)

David Law asked for billing to feel part of Embed rather than a Paddle site. The "Payments and invoices" card on the Billing page now covers:
- **Invoices:** the list loads when the page opens, from Paddle's completed, billed and past-due transactions for the subscription. Each row has the date, invoice number and amount. "Download" fetches a short-lived PDF link from Paddle when clicked. For JPY, KRW, VND and CLP, which have no minor unit, the amount is shown without dividing by 100.
- **Update payment card:** opens Paddle's card form over the page, using the subscription's update-payment-method transaction.
- **Cancel plan:** a confirmation pop-up first. It cancels at the end of the period, and a notice then shows the end date with a "Keep my plan" button, which removes the scheduled cancellation.
- **More billing options:** Paddle's customer portal, kept as a fallback.

Paddle's name still appears on invoices, receipts and card statements, because Paddle is the merchant of record. The page says so.

**Cancellations and the daily sync:** the sync only removes a cancellation it made itself, when the count dropped to 25 or fewer (`billing_auto_cancelled`). A cancellation the admin made, in the app or in Paddle's portal, is left alone (`SKIP:cancel_requested`), and no increases are charged while it's pending.

**Open points:**
- **When a paid plan ends** (decided by David Law, 29 November 2026). This covers the end of a cancelled period, and Paddle cancelling after failed payments.
  - **Trigger:** only `subscription.canceled`. While a subscription is `past_due`, everyone stays active.
  - **Days 0–14:** a notice on Billing and the admin pages: "Your plan has ended. From <date>, only 25 people will keep getting nudges."
  - **Day 14, if still more than 25 billable people:**
    - The 25 people who were assigned first stay active.
    - Everyone else is paused, not unassigned. Their assignments are marked `billing_paused` = yes, with `billing_paused_at` set, and their history is kept.
  - **Restoring:**
    - When the organisation pays again, Billing offers **Restore N people** with one click.
    - If they stay on the free plan, the admin can restore people one by one up to 25.
    - Restoring clears `billing_paused`, and the normal gates and charges apply.
- **Failed payments** (agreed 29 November 2026):
  - Paddle's default dunning: up to seven retries over about 30 days, then cancel (`dunning_exhausted_action` = cancel).
  - While `past_due`, admins see a "Payment failed" banner with an **Update card** button. Access isn't limited.
  - When Paddle cancels, the plan-end rule above applies.
- **ARS and TRY:** confirmed left on automatic conversion (David Law, 29 November 2026).
- **The brief was updated at David Law's request on 29 November 2026** with the taxes wording, the free 25 on monthly, and the local price table.
- Cancellations made outside the app (Paddle's customer portal, or Paddle's dashboard) are picked up by the webhook from 29 November 2026. Paddle sends `subscription.updated` with `scheduled_change.action = cancel`. The webhook sets `billing_cancel_requested`, unless the daily sync made that cancellation (`billing_auto_cancelled`). Removing the cancellation anywhere clears it. When the period ends, Paddle sends `subscription.canceled` and `billing_status` becomes canceled.

## Approving increases: user experience (decided by David Law, 27 November 2026)

**Principle:** the admin consents once at checkout and sees the cost at the moment it changes. There's no approval step for each increase.

1. **Consent at checkout.** The billing page states, above the pay buttons: "You pay for each person on a live content set beyond the first 25. When you add people, we charge the difference straight away for the rest of your billing period. When you remove people, your bill goes down at your next renewal."
2. **Increases are charged straight away, on both monthly and annual plans** (pro rata), by the daily update.
3. **Place limit (optional, off by default).** On the billing page an admin can set a maximum number of billable places. When it's set and an assignment would exceed it, the new people are not activated, and admins are emailed to raise the limit. When it's empty, there's no limit.
4. **Organisations not yet paying** are blocked at 25 billable people until checkout is complete. Once paying, only the place limit (if set) blocks.
5. **Cost preview on the content set page.** When an admin assigns a content set or makes it live, show "This adds N billable people: about £X now, then £Y a month (or year)" before they confirm. People already counted aren't counted again. Not on the user management page, because the number of users makes no difference to the price: only people on live content sets count.
6. **Emails.** Paddle sends a receipt for every charge. The app also emails admins when the number of billed places changes. [Not built yet.]
7. **Daily update:** one update a day, so small additions don't become many tiny charges.

**Build order:** checkout wording → place limit and block at 25 → daily update → cost preview on the content set page → emails.


### Built so far (paddle-test branch, 27 November 2026)

- **Consent wording** is on the billing page above the pay buttons.
- **Place limit:** new Organisation field `billing_place_limit`. Paying admins see a "Place limit (optional)" box on the billing page. Empty means no limit.
- **Enforcement:** a check at the start of three backend workflows:
  - `wf_assign_content_set_to_user` (manual) and `9A wf_upsert_live_content_set_assignment` (automatic audiences) run only if the content set isn't live, **or** the person is already billable, **or** the organisation is paying and under any limit, **or** the organisation has fewer than 25 billable people.
  - `1. wf_go_live_content_set` runs only if everyone the set would make billable still fits: within 25 if not paying, within the limit if paying.
- People held back from automatic audiences are retried by the daily audience sync, so they're added once the limit is raised.
- **Assignment refusal (content set page):** clicking Assign first works out how many billable people there would be afterwards (page state `limit_after_count`). If it's allowed, the assignments and the "updated" message run as before. If not, nothing is assigned, there's no alert, and a pop-up ("Nobody has been assigned") explains why and has Close and Go to Billing buttons. The pop-up says one of two things: the place limit has been reached (with the limit and the new count), or the organisation isn't paying and has gone over the free 25. The backend gate still refuses anything that gets past the page.
- **Design pass (matches the admin pages):** the Billing page now uses the admin card style: a rounded card with a border and a soft shadow, a 14px bold card title and 12px body text in the primary colour. It has three cards:
  1. **An overview (an HTML element)** showing the number of places in use, a meter (the first 25 free shown striped, the place limit marked in orange), plan tiles (places billed, billing cycle, next payment, currency) and a three-step "How billing works" section. Colours come from the app's colour tokens, motion is turned off when the browser asks for reduced motion, and below 820px it drops to two columns.
  2. **Add more people:** shown only when the organisation isn't paying.
  3. **Place limit:** shown only when the organisation is paying.

  The refusal pop-up follows the go-live pop-up's pattern: a close icon, an icon and heading, 40px margins, an info box showing the limit (or the free 25) and the count after assignment, and Close / Go to Billing buttons built as groups styled like the admin buttons.
- **Limit can't go below current use:** saving a place limit lower than the number of people on live content sets is refused. The organisation isn't changed, there's no "saved" message, and a pop-up ("The limit can't go that low") shows the limit entered and the current count. It tells the admin to unassign people first, with Close and Go to Content sets buttons. An empty limit (no limit) can always be saved.
- **Paid places tile:** shows billed places minus the free 25 (never below 0), with "N in total, first 25 free" underneath. Paddle already charges only places 26 and up, so this is display only.
- **Go-live refusal (29 November 2026, SP-014):** the go-live pop-up shows a notice before anyone clicks.
  - It says the set can't go live yet, gives the count after going live and why (no plan, or over the limit), and has a Go to Billing link.
  - The Go live button is faded until the set fits.
- **Daily audience sync:** already gated. Each person is added through `9A`, one second apart, and anyone over the limit is held back and retried the next day.
- The cost preview and admin emails aren't built yet.
- Savepoints: `1795793642810` (before wording and limit).

## Live catalogue (created 29 November 2026)

Created in the live Paddle account with a single-use API key, under the CLAUDE.md exception of 29 November 2026. Each item was copied from the sandbox (name, description, tax category, type, `custom_data`, billing cycle, trial period, tax mode, quantity range, unit price and all 29 country overrides). It was then read back from live and compared field by field with the sandbox: all seven match. Before anything was created, live had no Embed products or prices (only the old "Learnt.ai | Essentials" and "Learnt.ai | Professional" products, which were left alone).

| # | Item | Sandbox ID | Live ID |
|---|---|---|---|
| 1 | Product **Embed** (tax category `saas`) | `pro_01m8eewgcv6etnh0t1gcezq44p` | `pro_01m8m0m74eddnjvedwm4fdndqg` |
| 2 | Price: places 26 to 250, annual (£48.00, qty 1–225) | `pri_01m8eewge0946hf2kef2evgkx8` | `pri_01m8m0mfyz2cvx6zfbqqctxne5` |
| 3 | Price: places 251 to 500, annual (£42.00, qty 1–250) | `pri_01m8eewgez4wqyk5rs2s9vese6` | `pri_01m8m0mg455059jrybmcdb2fk3` |
| 4 | Price: places 501 to 1,000, annual (£36.00, qty 1–500) | `pri_01m8eewgg0mtpsmae3hsd259hx` | `pri_01m8m0mg8vzn4esc3tp064thz7` |
| 5 | Band product: places 26 to 250 (`band: 1`) | `pro_01m8gpgqy6z188ck3ppvjj4ajy` | `pro_01m8m0m7baxz2qxt05xh3d0bj7` |
| 6 | Band product: places 251 to 500 (`band: 2`) | `pro_01m8gpgr11k18b98asy8pd2ey3` | `pro_01m8m0m7nh6y2qn62x189cmbdw` |
| 7 | Band product: places 501 to 1,000 (`band: 3`) | `pro_01m8gpgr46g9nqwaprx0avcyrq` | `pro_01m8m0m7wmas24xcm79m4q0r9e` |

**Country prices checked against the brief.** Before copying, the sandbox overrides on all three annual prices were checked against "Local prices" in `docs/embed-brief.md`. All 29 currencies match in every band, each country appears once, and no override exists for RU, AR or TR (ARS and TRY stay on automatic conversion).

**Price previews (live `pricing-preview`, quantity 1 of each annual price, subtotals excluding tax):**

| Country | Expected | Live result |
|---|---|---|
| GB | £48.00 / £42.00 / £36.00 | £48.00 / £42.00 / £36.00 |
| US | $60.00 / $52.50 / $45.00 | $60.00 / $52.50 / $45.00 |
| DE | €60.00 / €52.50 / €45.00 | €60.00 / €52.50 / €45.00 |
| JP | ¥9,600 / ¥8,400 / ¥7,200 | ¥9,600 / ¥8,400 / ¥7,200 |
| AU | A$96.00 / A$84.00 / A$72.00 | A$96.00 / A$84.00 / A$72.00 |
| IN | ₹6,000 / ₹5,250 / ₹4,500 | ₹6,000.00 / ₹5,250.00 / ₹4,500.00 |
| CA | C$90.00 / C$78.75 / C$67.50 | $90.00 / $78.75 / $67.50 (CAD; Paddle formats it as "$" for Canada) |

Extra checks for whole-unit currencies: VN ₫1,500,000 / ₫1,312,500 / ₫1,125,000, CL CLP 64,800 / 56,700 / 48,600, KR ₩84,000 / ₩73,500 / ₩63,000. All as the brief.

**Mismatches:** none.

**Wired into Bubble:** `BP_LIVE` in the `billing_sync_org` server script now holds the live IDs of items 5, 6 and 7 (paddle-test, SP-015). The live API key and live client-side token for Bubble are still to be added by a person.

**[HUMAN]:** revoke the single-use live API key in the Paddle dashboard and remove the `api.paddle.com` network secret from the cloud environment.

## Still to do before live (updated 29 November 2026)

**1. Build (agent, on `paddle-test`)**
- ~~Cost preview when assigning or making a content set live~~. Done 29 November 2026 (SP-019).
  - It appears under the Assign button and in the go-live pop-up, for paying organisations.
  - It's an estimate. Paddle's own pro-rata charge, made at the overnight sync, is the exact figure.
- ~~Admin emails when billed places change~~. Built 30 November 2026 (SP-020). Not yet tested end to end.
  - **Postmark templates** on the `learnt.ai_embed` layout:
    - `embed-place-limit-reached`: "Some people couldn't be added to Embed".
    - `embed-plan-ended`: "Your Embed plan has ended".
  - **Who gets them:** every admin in the organisation, each with their own first name.
  - **When the place-limit email is sent:** when the daily live audience sync can't add someone because the paying organisation is at its place limit. It's sent at most once every 24 hours (`billing_limit_email_sent_at`). Manual assignments already show the refusal pop-up, so they don't trigger it.
  - **When the plan-ended email is sent:** on `subscription.canceled`, if more than 25 people are billable. The pause date is the plan-end date + 14 days.
  - **To test:**
    - **Place limit:** on a paying sandbox organisation with a live audience, set a place limit lower than the audience size, then let the daily sync run, or run `1. trigger_live_audience_sync` from the editor.
    - **Plan ended:** use the plan-end test above, on an organisation with more than 25 billable people.
- ~~Failed-payment banner~~ and ~~plan-end pause and restore~~. Built 29 November 2026 (SP-015). Not yet tested by clicking. How it works:
  - **Restore:** there's one **Restore people** button rather than restoring people one at a time. It brings everyone back on a paid plan, and up to 25 on the free plan, because the existing assignment gate decides.
  - **Original assignment type:** people restored from an automatic audience come back as manual assignments. The daily audience sync also re-adds anyone still in an audience once there's room.
  - **To test:**
    1. In the sandbox, cancel a test subscription with **effective immediately**, so Paddle sends `subscription.canceled`.
    2. Check that `billing_plan_ended_at` is set and the "plan has ended" card shows.
    3. Run `billing_plan_end_pause` by hand from the editor, rather than waiting 14 days, and check the paused card.
    4. Press Restore people.
- ~~Local prices on the Embed pricing page~~. Built 29 November 2026 (SP-016).
  - Paddle detects the currency, and the figures come from the brief's table.
  - Monthly per-place rates that aren't in the brief are worked out by the brief's rule (+25%) and shown to up to 3 decimals, for example $5.469.
  - Not yet tested in a browser from another country. In the sandbox, a VPN or Paddle's country detection decides the currency.
- ~~"Billing" link in `Embed_SideMenu`~~. Done instead as a **Billing tab within Settings** (General | Billing), 29 November 2026 (SP-017).
- ~~Clear error message if checkout fails~~. Done 29 November 2026 (SP-018). This also covers any other Paddle step on Billing.
- ~~Refusal on the go-live path~~ (SP-014). ~~Gate the daily live audience sync~~ (it was already gated through `9A`).
- ~~Make the API connector, Paddle.js and the catalogue IDs switch between sandbox and live~~. Done 29 November 2026 (SP-013).
  - Test and branch versions use the sandbox. The live version uses live Paddle.
  - Three places to fill in at go-live:
    1. **Live API key:** in the editor's API Connector "Paddle Billing (sandbox)" key field for live. Keep the sandbox key as the development key.
    2. ~~**Live client-side token:** replace `LIVE_TOKEN_NEEDED` in the HTML header of `embed_admin_billing` and `pay`.~~ Done 30 November 2026 (SP-024), on the pricing page too.
    1a. **Live API key (30 November 2026):** the collection now uses "Private key in header". The live key is in Key value, and the sandbox key is in Development key value.
    3. ~~**Live band product IDs:** replace `LIVE_PRODUCT_NEEDED` in `BP_LIVE` in the `billing_sync_org` server script.~~ Done 29 November 2026 (SP-015).
  - **Paddle host (fixed 30 November 2026, SP-021):** it comes from the `Embed_AppConfig` record. The test database holds `sandbox-api.paddle.com`. **Don't create an `Embed_AppConfig` record in the live database.** With no record, live falls back to `api.paddle.com`.
  - Also set the **default payment link** in the live Paddle dashboard to the live `/pay` page. The checkout opens as an overlay and passes no return link of its own.

- **Admin emails** (decided by David Law, 29 November 2026): two only, both from noreply@learnt.ai via Postmark, sent to every admin.
  - **Place limit reached:** people from live audiences were held back. At most one a day.
  - **Plan ended:** people beyond the first 25 will be paused on the date given.
  - Paddle already sends receipts and "Subscription updated" emails to the paying contact, so there's no "places changed" email from us.
  - Hand-off: `marketing/automation/postmark-admin-emails-handoff.md`. It runs in a new session once the Postmark network secret is saved.

**2. Decisions:** all answered on 29 November 2026 (see Open points under In-app billing).

**3. Live Paddle Billing account [HUMAN]**
- Account verified, website domain approved for checkout, payout currency set.
- ~~Catalogue copied to live: the Embed annual product, the three band prices, the monthly band products and local currency prices. Send the new IDs.~~ Done 29 November 2026; see "Live catalogue" below.
- Live API key, entered in Bubble's API Connector live key field (never in chat).
- Live client-side token (`live_…`).
- Notification destination pointing at the live `paddle_webhook` URL only. The Classic webhook stays as it is.

**4. Test and release**
- Full sandbox run-through: checkout, add people (pro-rata charge), drop to 25 (scheduled cancel), cancel and keep, cancel in Paddle's dashboard, invoices, update card, place limit, upgrade pop-up.
- Clean up the test organisation, the 25 test users and the test Embed_PaddleEvent rows.
- Savepoint, merge `paddle-test` into Main, deploy to live [HUMAN].
- First live purchase with a real card, then refund it [HUMAN].

ready for human: no (draft)

## Buying from the assignment pop-up (30 November 2026, SP-031)

When assigning would take an organisation with no plan over 25:
1. The pop-up shows the plan chooser.
2. "Continue to payment" saves the admin's selection as an `Embed_PendingAssignment` and opens Paddle checkout on the same page.
3. When Paddle's `subscription.created` (active) webhook arrives, `billing-apply-pending-assignments` assigns the saved people.
4. If checkout is closed without paying, the selection is cancelled.
5. Only selections from the last 24 hours are used.

**Email prefill (30 November 2026, SP-032):**
- Each checkout attaches a Paddle customer to the transaction. It uses the organisation's saved customer, or finds or creates one from the admin's email.
- Paddle then fills in the email.
- Tested on live by David Law on 30 November 2026: it works.

## Billing roadmap (later improvements)

Not started. Each item is picked up only when David Law asks. Both items are tracked in `docs/embed-roadmap-tracker.xlsx`, as R-071 and R-072.

1. **Stop buyers changing quantities in checkout** (added 1 December 2026 at David's request)
   - **Problem:** Paddle checkout shows quantity controls on each line. A buyer could change the number of places, and the plan would then no longer match the places Embed calculated.
   - **Tried and dropped:**
     - `allowQuantity: false` in `Paddle.Checkout.open` caused "Something went wrong" on live (SP-030), so it was removed.
     - Passing `customer: {email}` there failed the same way. The email prefill now goes on the transaction instead (SP-032).
   - **Proposed approach:**
     - In the six transaction server scripts, set each line's `quantity` range to its own fixed number, `{minimum: q, maximum: q}`, instead of `{minimum: 1, maximum: 1000}`. Paddle then has nothing to change.
     - Monthly lines and the free line are always quantity 1.
     - Annual band lines use the band's place count.
   - **Also check:** do the sync and add-or-remove updates (`billing_sync_org`) still work with a fixed range? If not, give those updates their own range.
   - **Test:** first in the sandbox (test version), then on live with a refund.
   - **Savepoint first, on Main.**
2. **Optionally block new assignments while a payment is past due**
   - Today, extra places stay in use while Paddle retries the card (`on_payment_failure: apply_change`).
   - Decide whether admins should be stopped from adding more people until the payment goes through. **[HUMAN: decide]**
