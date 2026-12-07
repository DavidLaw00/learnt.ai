# Tool plans and limits (HubSpot, Zapier)

Outside facts about the tools in the lead-handling set-up. Each has a source and the date checked. `[VERIFY]` means it couldn't be confirmed from the official source itself.

| Fact | Source | Checked | Status |
|---|---|---|---|
| From 26 Oct 2026, HubSpot "legacy private apps" can no longer be created. Existing ones keep working. HubSpot points developers to its newer developer platform. | [HubSpot: private apps overview (legacy)](https://developers.hubspot.com/docs/apps/legacy-apps/private-apps/overview) | 4 Dec 2026, from search results; the page itself couldn't be opened from this environment | `[VERIFY]` |
| Only a super admin can see private apps in a HubSpot account. | Same page | 4 Dec 2026, from search results | `[VERIFY]` |
| Free HubSpot accounts can create up to 10 custom properties. HubSpot's own limits page doesn't give the free figure. Check the account's own number under Settings → Data management → Data model → Limits. | [HubSpot Community: custom properties on a free account](https://community.hubspot.com/t5/CRM/Custom-Properties-with-Free-Account/m-p/427314/highlight/true); [HubSpot: track CRM data limits](https://knowledge.hubspot.com/data-management/track-crm-data-limits) | 4 Dec 2026, from search results | `[VERIFY]` (community post only) |
| Webhooks by Zapier is a Premium app. Zaps that use it can't be switched on with a free Zapier plan. | [Zapier: Webhooks by Zapier](https://zapier.com/apps/webhook); [Zapier Community, staff answer Oct 2026](https://community.zapier.com/code-webhooks-52/are-webhooks-available-in-the-free-version-31842); [Zapier Learn](https://learn.zapier.com/triggering-zaps-with-webhooks) | 4 Dec 2026, from search results | `[VERIFY on zapier.com/pricing]` |
| HubSpot's form submission address (`api.hsforms.com/submissions/v3/integration/submit/{account}/{form}`) accepts a submission with no token, for this EU-hosted account. It only saves fields that are on the form. | Tested from Bubble against the Learnt.ai account | 4 Dec 2026 | Confirmed by test |
