# MCP servers: how established platforms handle data protection

> **Internal product research. Not for marketing copy. Platform names must not appear in any customer-facing copy.**

Requested for: internal product decision on an MCP server for Embed (admins reading practice answers and capability scores, and managing users).
Checked: 2026-11-29. Researcher: market-researcher.

## Read this first: how far these facts are verified

On 2026-11-29 this session could **not open any page directly**. Fetches to `modelcontextprotocol.io` and `support.atlassian.com` failed because the hosts aren't in the session's allowed network domains, so no further sites were tried. Everything below comes from **web search results**: the URL is the official page the search returned, but the wording is the search tool's summary or snippet, **not text read from the page itself**.

So:
- **Every row and note carries `[VERIFY]`.** Treat this file as a map of where the answers are and what they probably say, not as confirmed fact.
- **Nothing in quotation marks is confirmed as word for word.** Quotes are marked "snippet". Re-quote them from the page before relying on them.
- To finish this, allow the domains listed at the end in the session's network settings and re-run the check.

Platforms chosen: Atlassian (Rovo MCP server), Notion (Notion MCP), Stripe (Stripe MCP), HubSpot (remote HubSpot MCP server), Linear (Linear MCP). Linear's evidence is the thinnest.

## Comparison table

All cells: `[VERIFY]` against the official page cited in the per-platform notes. "Not found" means the search didn't surface it. It doesn't mean the platform lacks it.

| Point | Atlassian | Notion | Stripe | HubSpot | Linear |
|---|---|---|---|---|---|
| Sign-in method | OAuth. API token also possible, and admins can turn it off | OAuth per member | OAuth (recommended for interactive clients), or restricted "agent" API key | OAuth 2.1 with PKCE | OAuth 2.1 with dynamic client registration (third-party sources only) |
| Inherits the person's permissions | Yes: only data the user can already view | Yes: whatever content the user can access | OAuth: the user's account. Key: the permissions set on the key | Yes: only records the user can already access | Not found |
| Org-wide on/off switch | Admin can block or allow user OAuth connections, and set read, write and search scope | Enterprise owners can turn off Notion AI. An MCP-specific switch wasn't confirmed | Yes: admins turn MCP on or off for the team, separately for live and sandbox | Super Admin enables it. Reportedly **can't be disabled globally** once on for all users (Claude connector page) | Yes: admins enable or disable MCP connectors (Linear Agent connector page) |
| Off by default | Not found | Not found (new tools from external MCP servers start disabled, but that's a different feature) | Not found | Not found | Not found |
| Allowlist of AI clients | Yes: domain allowlist (e.g. claude.ai) | Yes: "Manage workspace clients", restricting clients needs Enterprise | Not found | Not found | Yes: restrict to specific connectors |
| Read-only vs read-write | Admin sets read, write and search permissions | Not found as a scope. Advises confirming write actions | Per resource: None, Read or Write on the key | Mixed. Some objects read-only. Super Admin sets data permissions | Separate read-only endpoint `/mcp/readonly` (third-party sources only) |
| Revoke sessions | Not found | Yes: Admin API revokes a member's client tokens. A separate "deny" setting blocks reconnecting | Yes: "OAuth sessions" list, revoke one or all. Administrator role needed to revoke others' sessions | Reportedly admins **can't revoke** users' connector permissions once connected (Claude connector page) | Admins can remove connectors |
| Who's responsible for data in the customer's AI provider | Customer. Data leaving via a third-party MCP is outside Atlassian's customer agreement and privacy commitments | Says a client "may send content … to systems outside Notion". Subprocessor status not found | Not found | Customer's terms with the third-party tool govern it | Not found |
| Audit logging of MCP activity | Yes: every MCP tool call in the org audit log (tool, action, user). API-usage logging needs Guard Premium | First enterprise-managed connection logged. Per-call MCP events not confirmed | MCP tool-call logs in Workbench (third-party claim only) | Connections and reconnections logged. Create and update actions attributed to user plus connector | Not found |
| Write or destructive safeguards | Not found | Advises turning on confirmation for actions that change content | Advises turning on the client's tool-approval setting | Not found | Not found |
| Prompt-injection guidance | Not found (a DLP gap is discussed on community pages only) | Yes: treat tool output as untrusted, review actions | Yes: be careful combining it with other MCP servers | Not found | Not found |
| DPIA, data-flow or compliance material | AI trust page exists (contents not checked) | Trust page with an "AI governance and security" section | Not found | "Configure AI connector access to sensitive data" page | Not found |

## Per-platform notes

### Atlassian: Rovo MCP server

- **Sign-in and permissions.** The server authenticates through OAuth. Users "only see data that you already have permission to view in Atlassian Cloud" (snippet). If admins turn off API-token authentication, clients must use OAuth 2.1. The search found no official page naming OAuth 2.1 as the primary method. `[VERIFY: auth method and OAuth version on developer.atlassian.com/cloud/rovo-mcp/guides/authentication-and-authorization/ and support.atlassian.com/security-and-access-policies/docs/understand-atlassian-rovo-mcp-server/]` (source: https://developer.atlassian.com/cloud/rovo-mcp/guides/authentication-and-authorization/, checked 2026-11-29)
- **Admin controls.** Admins set which data the server can read, write and search, and changes take effect immediately. They can block or allow user OAuth connections. Domain settings control which AI tools and domains can connect: the admin adds a domain such as claude.ai. A community post (secondary) says the default either allows Atlassian-supported domains or uses an explicit allowlist. `[VERIFY: default state and allowlist behaviour on support.atlassian.com/security-and-access-policies/docs/configure-atlassian-mcp-server-permissions/]` (source: https://support.atlassian.com/security-and-access-policies/docs/configure-atlassian-mcp-server-permissions/, checked 2026-11-29)
- **Data responsibility.** Snippet from the third-party MCP agents usage guidelines: "The customer is responsible for reviewing the content of the third-party MCP server and determining applicable compliance requirements". Data leaving Atlassian through a third-party MCP falls outside Atlassian's customer agreement and privacy commitments. Note that this page covers *Rovo calling third-party MCP servers*, the opposite direction from an external assistant calling Atlassian. `[VERIFY: exact wording, and whether equivalent wording exists for external clients using the Rovo MCP server]` (source: https://support.atlassian.com/security-and-access-policies/docs/rovo-out-of-the-box-third-party-mcp-agents-usage-guidelines/, checked 2026-11-29)
- **Audit logging.** Every MCP tool call is recorded in the organisation audit log (Insights > Audit log), filterable to Rovo MCP user actions, with tool name, action and user. API-usage logging needs Atlassian Guard Premium. Logging the first install of a new OAuth app needs Guard Standard. One summary also says that when more users authorise the app, they don't appear in the audit log. `[VERIFY: all of this on the monitor page]` (source: https://support.atlassian.com/security-and-access-policies/docs/monitor-atlassian-mcp-server-activity/, checked 2026-11-29)
- **Write safeguards and prompt injection.** Not found. A community thread (not official) says sensitive data can still reach third-party clients despite DLP rules, and that a dedicated MCP rule is being built. `[VERIFY: on official pages]` (source: https://community.atlassian.com/forums/Atlassian-Remote-MCP-Server/Restricting-sensitive-data-from-surfacing-via-Rovo-MCP-Server/td-p/3263638, checked 2026-11-29)
- **Compliance material.** An AI trust page exists. Its contents weren't checked. `[VERIFY]` (source: https://www.atlassian.com/trust/ai, checked 2026-11-29)

### Notion: Notion MCP

- **Sign-in and permissions.** A connected client can use Notion MCP to reach whatever content the user can access. Notion advises reviewing the permissions of every client and tool. `[VERIFY]` (source: https://developers.notion.com/guides/mcp/mcp-security-best-practices, checked 2026-11-29)
- **Admin controls.** Workspace owners manage clients in Settings > Notion MCP > Manage workspace clients. Restricting which clients members can connect needs the Enterprise plan. Organisation owners can use the Admin API to revoke a member's tokens for a client. Revoking doesn't stop the member reconnecting. To block that, set enterprise-managed access to "denied". Enterprise owners can also turn off Notion AI features entirely. That is a wider AI switch, not MCP-specific. `[VERIFY: help page and Admin API reference. Admin API pages reportedly versioned Notion-Version 2026-06-01]` (sources: https://www.notion.com/en-gb/help/set-up-enterprise-managed-connections-for-notion-mcp, https://developers.notion.com/reference/admin/revoke-mcp-client-connection, checked 2026-11-29)
- **Data responsibility.** Snippet: "Notion MCP operates within your workspace, but a connected client may send content returned by Notion MCP to systems outside Notion." No statement found on whether the client's AI provider is Notion's subprocessor or the customer's processor. `[VERIFY: exact wording. Check Notion's DPA and subprocessor list]` (source: https://developers.notion.com/guides/mcp/mcp-security-best-practices, checked 2026-11-29)
- **Audit logging.** The audit-log event list exists. Each member's first enterprise-managed connection is logged and can be streamed to security tools. No per-tool-call MCP event was confirmed. `[VERIFY]` (sources: https://developers.notion.com/compliance/audit-log-events, https://www.notion.com/en-gb/help/set-up-enterprise-managed-connections-for-notion-mcp, checked 2026-11-29)
- **Write safeguards and prompt injection.** Notion recommends turning on confirmation for actions that change content. It warns that malicious instructions placed in content the client reads could lead to disclosure or unintended changes, and advises treating tool output as untrusted and reviewing proposed actions. Separately, Notion's own custom agents reportedly ask for human confirmation for non-read-only tools by default. `[VERIFY]` (sources: https://developers.notion.com/guides/mcp/mcp-security-best-practices, https://www.notion.com/sv/help/how-notion-protects-against-prompt-injection-risks, checked 2026-11-29)
- **Compliance material.** Trust page with an AI governance and security section. One summary says Enterprise owners can disable AI, "immediately preventing data from being sent to AI subprocessors" (snippet). That describes Notion's own AI, not external MCP clients. `[VERIFY]` (source: https://trust.notion.com/, checked 2026-11-29)

### Stripe: Stripe MCP

- **Sign-in and permissions.** OAuth is recommended for interactive clients, so a client can be authorised and revoked without sharing an API key. Clients without OAuth can use a restricted API key as a Bearer token. Stripe strongly recommends restricted keys for least privilege. An "agent API key" is a restricted key where each resource is set to None, Read or Write, marked with an Agent badge. **Reported deadline:** from December 2026, Stripe MCP stops accepting full-access secret keys and restricted keys without the Agent tag (migrate by 30 November 2026). `[VERIFY: all of this, especially the deadline, on docs.stripe.com/mcp]` (source: https://docs.stripe.com/mcp, checked 2026-11-29)
- **Admin controls.** Administrators can turn MCP access on or off for the whole team, configured separately for live mode and sandbox. Authorised clients appear under "OAuth sessions" in user settings, where you revoke one with "Revoke access" or end all sessions. Viewing or revoking another team member's sessions needs the Administrator role. Default state: not found. Client allowlist: not found. `[VERIFY]` (source: https://docs.stripe.com/mcp, checked 2026-11-29)
- **Data responsibility.** Not found.
- **Audit logging.** A third-party write-up says the MCP page points to MCP tool-call logs in Stripe Workbench. Not confirmed on an official page. `[VERIFY: on docs.stripe.com/mcp]`
- **Write safeguards and prompt injection.** Turn on the MCP client's tool-approval setting to review tool calls before they run, and "exercise caution when using the Stripe MCP with other servers to avoid prompt injection attacks" (snippet). `[VERIFY: exact wording]` (source: https://docs.stripe.com/mcp, checked 2026-11-29)
- **Compliance material.** Not found.

### HubSpot: remote HubSpot MCP server

- **Sign-in and permissions.** The server is at mcp.hubspot.com and uses OAuth 2.1 with PKCE. It respects the signed-in user's existing permissions. Connector scopes are derived from the server's tools and the permissions the user grants. Read and write: the GA changelog mentions expanded read and write capabilities with some objects still read-only, but other official pages describe read-only access. `[VERIFY: current tool and scope list]` (sources: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/integrate-with-the-remote-hubspot-mcp-server, https://developers.hubspot.com/changelog/remote-hubspot-mcp-server-is-now-generally-available, checked 2026-11-29)
- **Admin controls.** On the Claude connector page (one specific connector, not necessarily the generic MCP server), snippets say: "Once a Super Admin turns on access for all users, their access can't be turned off globally" and "Once users connect, Super Admins cannot revoke these permissions." Widening data permissions means each user has to reconnect. Super Admins can give AI connectors, including the Remote MCP server, access to Sensitive Data at install or reauthorisation. Highly Sensitive Data stays restricted. `[VERIFY: exact wording, and whether it applies to the remote MCP server as well]` (sources: https://knowledge.hubspot.com/integrations/set-up-and-use-the-hubspot-connector-for-claude, https://knowledge.hubspot.com/account-security/configure-ai-connector-access-sensitive-data, checked 2026-11-29)
- **Data responsibility.** Snippet: "When our connectors are enabled by third party tools, the terms you have with those third party tools will govern where and how your data is processed in that tool." `[VERIFY: exact wording and page. Reported from the connector pages]` (source: https://knowledge.hubspot.com/integrations/connect-your-hubspot-account-to-chatgpt, checked 2026-11-29)
- **Audit logging.** Super Admins can see in audit logs who connected or reconnected the connector, and when. Create and update actions are attributed in the account Audit Log to both the user and the connector. A developer blog post says user-plus-app attribution ships with the 2026.09 release, starting with core CRM APIs. `[VERIFY]` (sources: https://knowledge.hubspot.com/integrations/set-up-and-use-the-hubspot-connector-for-claude, https://developers.hubspot.com/blog/build-with-confidence-app-governance, checked 2026-11-29)
- **Write safeguards, prompt injection and compliance material.** Not found.

### Linear: Linear MCP

- **Sign-in.** The official page confirms only that the server follows the authenticated remote MCP spec and is centrally hosted. OAuth 2.1 with dynamic client registration at https://mcp.linear.app/mcp, and a read-only endpoint `/mcp/readonly`, come from third-party guides only. `[VERIFY: on linear.app/docs/mcp]` (source: https://linear.app/docs/mcp, checked 2026-11-29)
- **Admin controls.** Workspace owners or admins can enable or disable MCP connectors, restrict usage to specific connectors and remove connectors (Settings > Administration > MCP connectors). Reportedly this page covers Linear Agent connectors, meaning Linear calling *other* MCP servers, not external assistants calling Linear. `[VERIFY: scope of this control]` (source: https://linear.app/docs/connect-mcp-servers, checked 2026-11-29)
- **Inherited permissions, data responsibility, audit logging, write safeguards, prompt injection and compliance material.** Not found.

## MCP specification (modelcontextprotocol.io)

The site couldn't be opened, so all points are `[VERIFY]`. Spec versions found: 2025-06-18, 2025-11-25, 2026-07-28 and draft. Requirements differ between versions.

- **Authorisation.** MCP servers act as OAuth 2.1 resource servers and must validate access tokens (OAuth 2.1 section 5.2). Servers must implement OAuth 2.0 Protected Resource Metadata (RFC 9728) so clients can find the authorisation server. From 2025-11-25 the metadata must include `authorization_servers` with at least one entry. On a 401, the server can point to the metadata URL in the `WWW-Authenticate` header. Resource Indicators (RFC 8707) bind tokens to their intended audience. The draft spec requires clients to implement them. Dynamic client registration status varies by version. `[VERIFY: exact MUST/SHOULD wording and current version, at https://modelcontextprotocol.io/specification/latest/basic/authorization]` (source: https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization, checked 2026-11-29)
- **Tool annotations.** Reported defaults: `readOnlyHint` false, `destructiveHint` true, `idempotentHint` false, `openWorldHint` true. `destructiveHint` and `idempotentHint` are reportedly only meaningful when `readOnlyHint` is false. Clients must treat annotations from untrusted servers as untrusted: they are hints, not enforcement. These come from the MCP blog and SDK docs, not the spec schema. `[VERIFY: exact definitions in the schema at https://modelcontextprotocol.io/specification/latest/schema]` (source: https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/, checked 2026-11-29)
- **Human in the loop.** Not retrieved. `[VERIFY: security considerations in the tools section of the spec]`

## UK ICO guidance (relevant, not specific to MCP)

The search found no ICO guidance on MCP or on connecting AI assistants to employee data. The relevant general guidance:

- **When a DPIA is needed.** A DPIA is required before processing likely to result in high risk. The page reportedly says it's under review after the Data (Use and Access) Act 2025. `[VERIFY]` (source: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/when-do-we-need-to-do-a-dpia, checked 2026-11-29)
- **High-risk examples.** These include innovative technology or novel use of existing technology, including AI. The ICO says the list isn't definitive. `[VERIFY]` (source: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/examples-of-processing-likely-to-result-in-high-risk, checked 2026-11-29)
- **AI accountability.** Where an organisation decides an AI use isn't high risk, it should still document how it reached that conclusion. `[VERIFY]` (source: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/what-are-the-accountability-and-governance-implications-of-ai/, checked 2026-11-29)
- **Monitoring workers (October 2023).** This covers systematic monitoring of workers, including software that monitors performance. A DPIA is expected for high-risk monitoring, and the ICO recommends involving workers. Consent is unlikely to be an appropriate lawful basis at work. Whether Embed's capability scores count as "monitoring" in the ICO's sense is a judgement for Learnt.ai's adviser, not something the guidance settles. `[VERIFY]` (sources: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/, https://ico.org.uk/media/for-organisations/uk-gdpr-guidance-and-resources/employment-information/employment-practices-and-data-protection-monitoring-workers-1-0.pdf, checked 2026-11-29)

## Common patterns (out of 5, all provisional pending `[VERIFY]`)

- **OAuth as the person:** 5 of 5 offer OAuth, though Linear's evidence is third-party only. 2 of 5 also allow keys or tokens (Atlassian, Stripe). Stripe pushes keys towards restricted, agent-tagged keys.
- **Inherits the user's permissions:** 3 of 5 say so (Atlassian, Notion, HubSpot). Stripe's is scoped by the user's account or the key. Linear: not found.
- **Org-wide switch:** 3 of 5 have an MCP-level control (Atlassian, Stripe, Linear, though Linear's may only cover outbound connectors). Notion has a wider AI switch. HubSpot reportedly can't switch it off globally once enabled for all.
- **Off by default:** 0 of 5 confirmed.
- **Client allowlist:** 3 of 5 (Atlassian, Notion on Enterprise, Linear with the same caveat).
- **Read vs write control:** 4 of 5 in some form (Atlassian scopes, Stripe per-resource key permissions, HubSpot object and data permissions, Linear read-only endpoint per third parties).
- **Revoke sessions:** 3 of 5 confirmed (Notion, Stripe, Linear remove). HubSpot reportedly can't revoke. Atlassian: not found.
- **Customer responsible for data in its own AI tool:** 2 of 5 say so outright (Atlassian, HubSpot). Notion notes data leaves its control. **None of the 5 was found calling the customer's AI provider its own subprocessor.**
- **Audit logging of MCP activity:** 3 of 5 confirmed (Atlassian per tool call, HubSpot connections and writes, Notion first connection only). Stripe's is unconfirmed.
- **Advice to confirm write actions:** 2 of 5 (Notion, Stripe).
- **Prompt-injection guidance:** 2 of 5 (Notion, Stripe).
- **MCP-specific DPIA or data-flow pack:** 0 of 5 found.

## To complete this research

Allow these domains in the session's network settings, then re-check every `[VERIFY]` and replace the snippets with word-for-word quotes: modelcontextprotocol.io, blog.modelcontextprotocol.io, support.atlassian.com, developer.atlassian.com, www.atlassian.com, developers.notion.com, www.notion.com, trust.notion.com, docs.stripe.com, developers.hubspot.com, knowledge.hubspot.com, linear.app and ico.org.uk.
