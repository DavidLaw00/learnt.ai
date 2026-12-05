Purpose: The funnel for the PR and marketing channels: each stage, how conversion is measured, where each number comes from and who exports it.
Audience: Internal (Dave and the team)
Channel / placement: All PR and marketing channels; Dave's outreach for reference
Brief sections used: Calls to action (including "Before launch"), Getting started (four steps), Pricing (places)
Research used: none yet. What each platform reports is [VERIFY]
Experiment: none (measurement backbone)
Launch timing: both
Status: draft (for Dave's approval in the daily review)

# The Embed funnel

Codes come from `marketing/growth/taxonomy.md`. Every number is a **count by experiment ID and variant**, never a list of people.

## 1. The shared stages

| # | Stage | Definition | Main source |
|---|---|---|---|
| 1 | **Reach** | People who saw it: impressions, views, recipients, coverage pieces | The channel's own tool (table 2) |
| 2 | **Clicks** | Clicks on a tracked link, where the platform reports them | The channel's own tool |
| 3 | **Visits** | Sessions landing on learnt.ai or app.learnt.ai with that experiment's UTMs | Analytics `[HUMAN: tool not chosen; flagged]` |
| 4a | **Demo booked** (pre-launch, to Mon 11 Jan) | A TidyCal booking | TidyCal, then HubSpot (Demo status = Booked; deal at "Demo booked") |
| 4b | **Signed up** (from Tue 12 Jan) | A new Embed account (`account_created`) | Bubble → HubSpot (deal at "Signed up") |
| 5 | **Demo held** | The call happened | HubSpot, set by hand after the call |
| 6 | **Live** | The account's first person answers a first practice question (`went_live`) | Bubble → HubSpot (deal at "Live") |
| 7 | **Paid** | A paid plan starts (`plan_changed`), with paid places | Bubble → HubSpot (deal at "Paid (won)") |

From 12 January there are two routes, and HubSpot shows both: **demo first** (4a → 5 → 4b → 6 → 7) and **straight to sign-up** (4b → 6 → 7). Pre-launch bookings that sign up after launch keep their first-touch experiment, so the December work gets credit.

### Conversion rates (the same everywhere)

| Rate | Formula | Why it matters |
|---|---|---|
| Click-through | clicks ÷ reach | Did the message earn attention? |
| Booking rate | demos booked ÷ 100 visits | Pre-launch: did the page and offer convert? |
| Sign-up rate | sign-ups ÷ 100 visits | Post-launch: the main conversion |
| Show rate | demos held ÷ demos booked | Were bookings qualified and committed? |
| Activation | live ÷ sign-ups | Did they get through the four set-up steps? |
| Paid conversion | paid ÷ live | Revenue, after launch |
| Cost per booking / sign-up / live | spend ÷ that count | Paid channels only |

For decisions, look at the **furthest stage with enough numbers**. A variant that wins clicks but loses sign-ups has lost.

## 2. By channel

| Channel | Reach and clicks (stages 1–2) | Visits on (stage 3) | Main conversion | Export from | Who exports |
|---|---|---|---|---|---|
| `PRESS` | Pitches sent, journalist replies, pieces of coverage (counts by pitch version), logged by whoever sends them | Referral visits from coverage, plus `press` UTMs where the outlet keeps the link | 4a pre-launch is unlikely (embargo); 4b from L | Pitch log (counts only), analytics, HubSpot | `[HUMAN: who sends pitches]` |
| `PH` | Listing visits, upvotes, comments, rank, as Product Hunt shows them `[VERIFY: what PH reports to makers]` | `producthunt` UTMs, plus referral | 4b | Product Hunt dashboard, analytics, HubSpot | `[HUMAN]` |
| `LS` | Whatever each site reports `[VERIFY per site]` | Site UTMs, plus referral | 4b | Each site, analytics, HubSpot | `[HUMAN]` |
| `COMM` | Posts made, comments, replies (counts) | Community UTMs where links are allowed; often only "How did you hear" | 4a or 4b | Post log (counts), analytics, TidyCal question | `[HUMAN: who posts]` |
| `LI-ORG` | Impressions, clicks, reactions, comments per post | `linkedin` / `social` and `profile` UTMs | 4a pre-launch, 4b from L | Buffer or LinkedIn post analytics `[VERIFY what Buffer reports for LinkedIn personal profiles]`, analytics | `[HUMAN]` |
| `LI-PAID` | Impressions, clicks, spend, frequency | `paid-social` UTMs | 4b (ads go live at L) | LinkedIn Campaign Manager, analytics, HubSpot | `[HUMAN]` |
| `G-PAID` | Impressions, clicks, spend, search terms | `cpc` UTMs | 4b | Google Ads, analytics, HubSpot | `[HUMAN]` |
| `EMAIL` | Sent, delivered, clicks, unsubscribes. Opens are unreliable; don't decide on them | `email` UTMs | 4a or 4b | Email tool `[HUMAN: not chosen]`, HubSpot | `[HUMAN]` |
| `WEB` | n/a | Organic search and direct | 4a or 4b | Analytics, HubSpot | `[HUMAN]` |
| `LI-OUT` (Dave) | Profiles visited, requests sent, accepted, replied, positive replies | `outreach` UTMs | 4a | Waalaxy, HubSpot | Dave |

Stages 4 to 7 always come from **TidyCal and HubSpot** (fed by Bubble through Zapier), whatever the channel. HubSpot's "Embed Pipeline" dashboard, report 1 (deals by stage and source experiment), is the main growth report.

## 3. Where numbers come from, and the export

| Tool | What it gives | Exported how | Who `[HUMAN]` |
|---|---|---|---|
| HubSpot | Bookings, held, sign-ups, live, paid, by first-touch experiment and channel | Weekly-numbers zap, or dashboard report 1 as counts | `[HUMAN]` |
| TidyCal | Bookings, cancellations, no-shows, "How did you hear" answers | Counts by answer and by UTM, if TidyCal keeps UTMs `[VERIFY]` | `[HUMAN]` |
| Analytics | Visits by `utm_campaign` and `utm_content` | Campaign report, counts | `[HUMAN]` |
| Buffer / LinkedIn | Impressions and clicks per post | Post report, by Buffer tag | `[HUMAN]` |
| LinkedIn Campaign Manager | Impressions, clicks, spend, by ad name | Ad performance export, counts only | `[HUMAN]` |
| Google Ads | Impressions, clicks, spend, by ad group and ad | Ad report, counts only | `[HUMAN]` |
| Product Hunt | Listing stats on launch day | Screenshot or numbers typed in | `[HUMAN]` |
| Email tool | Sends, clicks, unsubscribes | Campaign report, counts only | `[HUMAN]` |

**Cadence:** weekly in each round (Monday), plus launch day and launch day + 2. `[HUMAN: confirm]`

**Format:** paste into the round file, or save as `marketing/growth/data/R1-wk{n}.csv` with these columns only:

```
period_start,period_end,experiment_id,variant,channel,market,metric,count,source
2027-01-12,2027-01-18,EXP-R1-21,B,LI-PAID,UK,clicks,0,linkedin-campaign-manager
```

The `0` is a format example, not a result. **No names, emails, profile links, company names or free-text answers.** If a raw export with personal data is shared, the growth lead takes the counts only, and the file must be deleted.

## 4. Known measurement limits

- **Launch day mixes everything.** Press, Product Hunt, posts and ads all start on 12 January, so comparing channels that day is confounded. Rely on UTMs and "How did you hear", and compare variants within a channel, not channels against each other.
- **Press links get stripped.** Coverage often has no link or drops UTMs. Press shows up as referral visits and "How did you hear" answers; treat press numbers as a floor.
- **Untracked sharing.** People forward links and type the address. These land as `WEB` or `REFERRAL`. Expect a large unattributed share.
- **Small numbers.** Most Round 1 results will be directional only (see minimum samples in `experiments.md`).
- **Results are not claims.** Funnel numbers never go into marketing copy unless Dave approves them and adds them to the brief.
