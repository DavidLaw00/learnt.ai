Purpose: Product spec for an Embed MCP server that lets a customer's admins do everything they can do in the Embed app from their own AI assistant.
Audience: Internal (Learnt.ai founders and whoever builds the Bubble side and the MCP server)
Status: draft, for human decision. Not for marketing use.

# Embed MCP server: spec (draft)

> **Not for launch copy.** Integrations are an open question in `docs/embed-brief.md`. Nothing in this file may appear in marketing until a human answers that question and adds the answer to the brief.
>
> Supporting research: `marketing/research/mcp-data-protection-patterns.md` (how other platforms with MCP servers handle data protection, with sources).

## 1. Goal

An admin can do everything they can do in the Embed app from Claude, ChatGPT or another assistant that supports MCP, for example "Turn this policy into a content set for the finance team, show me the questions, then assign it." The assistant is another way into Embed. It doesn't replace the app, and it never sees more than the admin could see in the app.

**The value stays in Embed's engine:** spacing, adaptation, capability state, drift and risk, and the evidence trail. The assistant may write questions, but everything enters through the same checks and the same human review as content made in the app.

## 2. Principles

1. **Signs in as the person.** OAuth sign-in as the admin, with exactly their permissions. No all-access service account and no shared API keys.
2. **Off until the customer switches it on.** A customer's account owner enables it, chooses the level of access, and can revoke it.
3. **No new rules, only a new route in.** Bubble privacy rules and the separation between customers are still applied on every call. The MCP server holds no customer data of its own.
4. **Human review can't be skipped.** Every question is reviewed by a person before anyone sees it, whoever wrote it.
5. **Confirmation before anything that can't be undone.** Going live, deleting and removing people need explicit confirmation.
6. **Return only what the question needs.** Team-level answers by default. Named people only when asked for and allowed.
7. **Everything is logged.** Every call goes into Embed's audit records.

## 3. Architecture

```
Admin's AI assistant (Claude, ChatGPT, ...)
        │  MCP over HTTPS (remote server), OAuth access token
        ▼
Embed MCP server (thin: checks the token, applies limits, translates calls, logs)
        │  calls Bubble backend API workflows as the signed-in admin
        ▼
Embed (Bubble on AWS): privacy rules, customer separation, engine, audit records
```

- **MCP server:** small, stateless service built with the official MCP SDK (TypeScript or Python). Remote HTTP transport, so it works with web and desktop assistants. `[HUMAN: where to host it. Its hosting location and supplier need adding to the subprocessor list if they handle customer data in transit.]`
- **Auth:** follow the MCP specification's authorisation section (OAuth-based; `[VERIFY: current spec version and requirements at modelcontextprotocol.io, see research file]`). The MCP server either acts as the OAuth authorisation server or puts one in front of Bubble's own login. `[HUMAN: decide after a short technical test. Bubble's own support for acting as an OAuth provider needs checking.]`
- **Tokens:** short-lived access tokens, refresh tokens that can be revoked, scopes for each access level (section 4). Tokens map to one Embed user in one customer account.
- **Bubble side:** one backend API workflow per tool, running "as the user" so privacy rules apply. No workflow ignores privacy rules. `[VERIFY: which Bubble plan backend workflows need, and the workload unit cost per call, on Learnt.ai's plan]`

## 4. Customer controls (Embed settings, account owner only)

| Setting | Options | Default |
|---|---|---|
| AI assistant access | Off / On | **Off** |
| Access level | Read only / Read and write | Read only |
| Named people | Team summaries only / Named people allowed | Team summaries only |
| User management (add, change, remove people) | Off / On | Off |
| Going live from the assistant | Off (finish in the app) / On (with confirmation) | Off |
| Which admins | All admins / chosen admins | Chosen admins |
| Connected sessions | List, with who, which assistant, last used, and Revoke | n/a |

The settings page should say plainly: *"If your admins connect their own AI assistant, it can see whatever that admin can see in Embed. That data is then handled under your organisation's agreement with that AI provider."* `[HUMAN: approve final wording and add it to the brief's Security and data section]`

## 5. Tools

Full admin parity means every admin action in the app. The list below covers the admin functions described in the brief. `[HUMAN: complete list of admin actions in the app (roles, groups, billing, settings, exports) so each can be mapped to a tool or deliberately left out]`

Each tool sets the MCP tool annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`) so assistants can ask the person before acting. `[VERIFY: exact annotation meanings in the research file]`

### Read (scope: `read`)

| Tool | Returns | Notes |
|---|---|---|
| `get_overview` | Capability across teams, skills needing attention first | Team level |
| `get_capability_state(team or skill)` | Confidence, evidence strength, freshness, risk | Team level by default |
| `get_drift_and_risk(team or skill)` | Skills fading, and where | Team level by default |
| `get_person_capability(person)` | One person's capability state | Needs **Named people allowed** |
| `get_evidence_trail(person or skill, dates)` | Dated evidence | Named people only if allowed |
| `list_groups`, `get_group(group)` | Groups and how many people are in each | Names of people only if allowed |
| `list_content_sets`, `get_content_set(id)` | Content sets, status, capabilities, questions | |
| `get_generation_status(id)` | Progress of Embed's own content builder | |
| `search_help(query)` | Answers from product help content | No customer data. Can be available to everyone. |

### Content (scope: `write`)

| Tool | Does | Notes |
|---|---|---|
| `create_content_set(title, description)` | Creates an empty draft set | |
| `propose_capabilities(set, capabilities)` | Adds draft capabilities | Must be approved before questions can be added |
| `approve_capabilities(set, ids)` | Person approves capabilities | |
| `submit_questions(set, questions)` | Adds questions written by the assistant | Checked against section 6. Returns errors item by item. |
| `generate_from_source(set, text or upload link)` | Uses Embed's own content builder | Large files go through a single-use, short-lived upload link |
| `list_draft_questions(set)` | Every question in full, with its source passage | |
| `edit_question`, `approve_question`, `reject_question` | Review, one question at a time | Section 7 |
| `archive_content_set(set)` | Archives a set | `destructiveHint`, confirmation needed |

### Assign and go live (scope: `write`)

| Tool | Does | Notes |
|---|---|---|
| `assign_content_set(set, group)` | Assigns to a group | Returns the exact group name and how many people are in it, for the person to check |
| `preview_go_live(set)` | Summary: questions approved, group, number of people, start | Read only |
| `go_live(set, confirmation_token)` | Starts nudges | Needs **Going live from the assistant** switched on. Token from `preview_go_live`, valid for a few minutes. Refuses if any question is unreviewed. |
| `pause_content_set(set)` | Pauses nudges | |

### People (scope: `users`, needs **User management** switched on)

| Tool | Does | Notes |
|---|---|---|
| `add_people(list)` | Adds people | Sends names and emails through the assistant: off by default. CSV upload in the app stays the recommended route. |
| `update_person`, `move_person(group)` | Changes details or group | |
| `remove_person(person)` | Removes access | `destructiveHint`, confirmation needed |

## 6. Questions written by the assistant: what Embed accepts

Embed rejects any item that doesn't match the format, with a clear reason, so the assistant can fix it and send it again. `[HUMAN: confirm against the engine's real data model: the field names below are a proposal]`

| Field | Rule |
|---|---|
| `capability_id` | Required. An approved capability in the same set. |
| `type` | `recall` or `scenario` |
| `stem` | Required. Length limits `[HUMAN: set]` |
| `options` | 3 to 5 options `[HUMAN: confirm]`, exactly one correct |
| `feedback` | Required for every option, so adaptive feedback works |
| `source_reference` | Required. The passage or section of the source it is based on, so it stays grounded and explainable |
| `difficulty` or other engine inputs | `[HUMAN: whatever the engine uses for spacing and the four measures]` |

Automatic checks (no AI): one correct answer, no duplicate or near-duplicate questions, feedback present, lengths within limits, capability exists and is approved. Questions that pass go in as **drafts**. Passing the checks never approves a question.

## 7. Human review and going live

- Every question, from any source, starts as a draft.
- `approve_question` works on **one question at a time**. There is no bulk approve. The assistant's instructions (tool descriptions) tell it to show each question in full before asking for approval.
- Approval records: who approved, when, through which route (app or assistant, and which client), and the version approved. A later edit puts the question back to draft.
- `go_live` refuses while any question in the set is a draft or rejected.
- Default: going live happens in the app. The assistant ends with "Ready to go live. Open it in Embed to switch it on", plus a link.

## 8. Data protection

- **Roles.** Learnt.ai remains the Data Processor for Embed. The AI provider the customer connects acts for the customer under the customer's own agreement with that provider, not as Learnt.ai's subprocessor. `[HUMAN: confirm with legal advice. Compare with how other platforms word this in the research file.]`
- **Brief wording.** The brief's "What the AI sees" line is about Embed's own AI services and stays true. It needs a clear addition about assistants connected by customers (section 4). `[HUMAN: brief change, only a human edits the brief]`
- **Minimisation.** Team summaries by default; named people and user management are separate switches; tools return only the fields needed.
- **Customer pack.** One page for customers' data protection impact assessments (DPIAs): data flow, what each setting exposes, controls, logging, and a recommendation to use business AI plans that don't train on their data. `[HUMAN: decide whether to produce this, and legal review]`
- **The MCP server itself** stores no customer data. It logs metadata only (who, which tool, when, result) to Embed's audit records, with no question content or personal data in its own logs.

### What other platforms do (provisional, all `[VERIFY]`)

From `marketing/research/mcp-data-protection-patterns.md` (five platforms with MCP servers, checked 29 Nov 2026 from search results only, so not yet confirmed against the pages themselves):

- **Who is responsible for data in the customer's AI tool:** two of five say outright that the customer is. None was found calling the customer's AI provider its own subprocessor. This supports the approach in "Roles" above.
- **Sign-in:** all five offer OAuth. Three say the assistant inherits the person's permissions. This matches principle 1.
- **Off by default:** none of the five was confirmed as off by default, and one reportedly can't be switched off or revoked once enabled. Embed's defaults in section 4 are stricter than the norm. That's deliberate and could be a selling point for an assurance product.
- **Audit logging:** three of five log MCP activity, but some only log the first connection. Embed logs every call.
- **DPIA pack:** none of the five offers one specific to MCP. This is a chance to stand out.
- **ICO:** guidance on when a DPIA is needed and on monitoring workers is relevant. Whether capability scores count as "monitoring" is for Learnt.ai's adviser. `[HUMAN: get advice]`

## 9. Security

- **Hidden instructions in content.** Uploaded documents and question text are data. The server treats tool inputs as untrusted, never follows instructions found in content, and relies on confirmation tokens and scopes so that injected text can't trigger going live or deletion.
- **Limits.** Limits per user and per customer to protect Bubble capacity and workload units. `[HUMAN: set after load testing]`
- **Separation between customers.** Every Bubble workflow checks the customer account from the token, never from a tool argument.
- **Testing.** Before any customer uses it: privacy-rule tests across two test customers, an attempt to approve or go live without review, an injection test using a document that contains instructions, and token revocation.

## 10. Phases

| Phase | Scope | Why first |
|---|---|---|
| 1 | Auth, customer controls, audit logging, `search_help`, read tools at team level | Proves sign-in, controls and logging with the least risk |
| 2 | Content tools, the format and automatic checks, review in the assistant, assignment, preview of going live | Most of the value: building content from the assistant |
| 3 | Named people, going live from the assistant, archive and pause | Needs the customer switches and wording in place |
| 4 | User management | Most sensitive. Only if customers ask for it. |

## 11. Decisions needed

- [ ] Build it at all, and when (before or after launch)?
- [ ] Where to host the MCP server, and whether that adds a subprocessor.
- [ ] Auth approach (MCP server as authorisation server, or another option), after a technical test.
- [ ] Full list of admin actions to cover.
- [ ] Question format confirmed against the engine.
- [ ] Wording for the brief's Security and data section and the settings page, after legal review.
- [ ] Whether to produce a DPIA pack for customers.
- [ ] Defaults in section 4 confirmed.
