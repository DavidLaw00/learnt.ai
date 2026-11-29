# Hand-off: create the live Paddle catalogue for Embed

Written 29 November 2026 for a new Claude Code session. Status: ready to run once the live key is saved.

## Before you start (the person running the session)

1. In the live Paddle dashboard, go to **Developer tools → Authentication** and create a **new API key** used only for this job. If Paddle lets you limit its permissions, allow products and prices only.
2. In this cloud environment's settings, add a **Network secret** with these values:
   - Host: `api.paddle.com`
   - Header: `Authorization`
   - Value: `Bearer <live key>`
3. Start a **new** session on branch `claude/great-volta-1t3ipu` and say: "Follow `marketing/automation/paddle-live-catalogue-handoff.md`."
4. When the session reports back, **revoke the key** in the Paddle dashboard and remove the network secret.

## Rules for the session (from CLAUDE.md, exception dated 29 November 2026)

- **Only create products and prices** in the live account, and read them back to check them with price previews.
- **Don't touch anything else in the live account:** customers, subscriptions, transactions, notification settings (webhooks), payment links, payment recovery, payouts, verification, discounts, client-side tokens or API keys. If something seems to need one of these, stop and tell the person.
- **Never print, log or commit the key.** The network proxy adds it to requests to `api.paddle.com` automatically. Don't send an `Authorization` header yourself.
- **Create each item once.** Before creating anything, list what already exists (`GET /products?status=active`, `GET /prices?product_id=...`). If an Embed product or price is already there, reuse it rather than make a duplicate.
- **No changes to Bubble except the step in "Wire into Bubble" below**, and only on Bubble branch `paddle-test` (version `13psj`). Follow the savepoint and change-log rule in CLAUDE.md.

## What to create: copy the sandbox exactly

The sandbox is the source of truth. The sandbox key is already saved for `sandbox-api.paddle.com` in this environment. For each item below:

1. Read it from the sandbox.
2. Create the same thing in live with `POST https://api.paddle.com/...`.
3. Copy every field that matters: names, descriptions, tax category, `custom_data`, billing cycle, tax mode, quantity range, unit price and every `unit_price_overrides` entry.

| # | What | Sandbox ID | Notes |
|---|---|---|---|
| 1 | Product **Embed** | `pro_01m8eewgcv6etnh0t1gcezq44p` | Tax category `saas`. |
| 2 | Price: places 26 to 250, annual | `pri_01m8eewge0946hf2kef2evgkx8` | GBP 48.00 a year, quantity 1–225, `tax_mode: external`, plus country overrides for 29 currencies. |
| 3 | Price: places 251 to 500, annual | `pri_01m8eewgez4wqyk5rs2s9vese6` | GBP 42.00, quantity 1–250, plus overrides. |
| 4 | Price: places 501 to 1,000, annual | `pri_01m8eewgg0mtpsmae3hsd259hx` | GBP 36.00, quantity 1–500, plus overrides. |
| 5 | Band product: places 26 to 250 | `pro_01m8gpgqy6z188ck3ppvjj4ajy` | No catalogue prices. The daily sync attaches non-catalogue prices to it. Copy its name, tax category and `custom_data`. Make sure `custom_data` includes `"app": "embed"` and `"band": 1`. |
| 6 | Band product: places 251 to 500 | `pro_01m8gpgr11k18b98asy8pd2ey3` | Same, with `"band": 2`. |
| 7 | Band product: places 501 to 1,000 | `pro_01m8gpgr46g9nqwaprx0avcyrq` | Same, with `"band": 3`. |

**Don't copy:**
- Any other sandbox products or prices. Older test items exist, for example `pro_01m8esj5y...` and `pri_01m8esj6...`, made during testing.
- Anything belonging to the old site's Paddle Classic. Classic is a separate account and has nothing to do with this.

**The country prices must match the brief.** Check them against the table in `docs/embed-brief.md` under "Local prices". If the sandbox and the brief disagree, stop and report it rather than choosing one.

- ARS and TRY have no override: they stay on automatic conversion.
- RUB isn't sold.

## Check it (price previews)

Run `POST https://api.paddle.com/pricing-preview` with the three annual price IDs (quantity 1 each) and an `address.country_code` for each of these countries:

| Country | Expected 26–250 / 251–500 / 501–1,000 |
|---|---|
| GB | £48.00 / £42.00 / £36.00 |
| US | $60.00 / $52.50 / $45.00 |
| DE | €60.00 / €52.50 / €45.00 |
| JP | ¥9,600 / ¥8,400 / ¥7,200 |
| AU | A$96.00 / A$84.00 / A$72.00 |
| IN | ₹6,000 / ₹5,250 / ₹4,500 |
| CA | C$90.00 / C$78.75 / C$67.50 |

Check the subtotals, not the totals with tax. Report any mismatch.

## Wire into Bubble

In the Bubble app `learntai`, branch `paddle-test`, backend workflow `billing_sync_org`, action "Server script" (`bVZEY`):

1. Replace the three `LIVE_PRODUCT_NEEDED` values in `BP_LIVE` with the live IDs of items 5, 6 and 7, in that order.
2. Change nothing else in the script.
3. Take a savepoint first, named `SP-NNN · Before: live band product IDs in the sync script · paddle-test`, and log it in `marketing/automation/bubble-changelog.md`.

The live client-side token and the live API key that Bubble uses are **not** part of this job. The person adds those.

## Report back

Add a short section to `marketing/automation/paddle-billing-spec.md` headed "Live catalogue (created <date>)". It should include:
- a table of the live IDs for items 1 to 7
- the preview results
- anything that didn't match.

Commit and push to `claude/great-volta-1t3ipu`. Then tell the person:
- what was created
- that the sync script now has the live band product IDs
- to revoke the key.
