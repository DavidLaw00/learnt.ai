Purpose: Record of the Embed password emails in Postmark, for wiring in the Bubble app
Audience: Embed account holders (transactional, not marketing)
Channel / placement: Postmark, `embed_transactional` message stream
Brief sections used: Names, links and company details
Research used: none
Experiment: none
Launch timing: both
Status: ready for human

# Embed password emails (Postmark)

Both templates use the `learnt.ai_embed` layout. Templates don't store a sender or stream: set them on each send.

- **From:** `"Learnt.ai" <noreply@learnt.ai>` (the sender already used on this stream)
- **MessageStream:** `embed_transactional`

## 1. Self-service password reset (new, 7 Dec 2026)

| | |
|---|---|
| Name | Embed — Password reset |
| Template ID | 48917800 |
| Alias | `embed-password-reset` |
| Subject | Reset your Embed password |
| Required variables | `reset_url` |

Copy:

> **Reset your Embed password**
>
> We received a request to reset your Embed password. Use the button below to choose a new password. Your current password will stay the same until you complete this step.
>
> [Reset my password] → `{{reset_url}}`
>
> If the button does not work, copy and paste this link into your browser:
> `{{reset_url}}`
>
> If this link has expired, request a new one from the Embed sign-in page. If you didn’t request this, you can ignore this email. Your password will not change.
>
> Please do not forward this email, as the password link is unique to you.

No expiry period is stated, because none has been confirmed for reset links. The plain-text version says "Use the link below" instead of "the button below", and ends "The Embed team".

## 2. Welcome / set password (updated, 7 Dec 2026)

| | |
|---|---|
| Name | Embed_Choose Password |
| Template ID | 46109462 |
| Alias | `embed-set-password` |
| Subject | Welcome to Embed - please set your password |
| Variables (unchanged) | `name`, `organisation_name`, `reset_url`, `password_setup_link` |

Added after the copyable link, in both HTML and text (nothing else changed):

> **Link expired?** Visit https://learnt.ai/embed_reset_pass and enter the email address that received this invitation to request a fresh password link. You can also ask your organisation’s Embed administrator for help.

## 3. Password updated (updated, 8 Dec 2026)

| | |
|---|---|
| Name (internal) | Embed_Password_Updated |
| Template ID | 46212812 |
| Alias | `embed-password-updated` (unchanged) |
| Subject | Learnt.ai \| Password updated (unchanged) |
| Variables | `name` |
| Layout | `learnt.ai_account` (ID 48926088), a copy of the Embed layout with the footer "Learnt.ai" |

No visible "Embed" anywhere in this email. Changes, in HTML and text:

- "Your Embed account is now ready to use." became "Your account is now ready to use."
- The button "Login" (https://learnt.ai/login) became **Sign in** (https://learnt.ai/sign-in). In the text version, "Sign in to Embed:" became "Sign in:" with the new link.
- Footer: "Learnt.ai" (from the new layout; added at the end of the text version).

The other Embed emails still use `learnt.ai_embed`, with the footer "Embed by Learnt.ai".

## Known issue (not changed)

In `embed-set-password`, the fallback link under the button points to `{{password_setup_link}}` but displays `{{reset_url}}`. If Bubble sends only `reset_url`, that fallback link opens nothing. [HUMAN: confirm which variable Bubble sends, then point both at the same one.]
