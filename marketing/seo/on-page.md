Purpose: Title tags, meta descriptions, heading structures and structured data for the pre-launch home page, the press landing page and the About page.
Audience: internal (copywriter, web owner, Dave). The pages serve: home, all four rows of the brief's audience table; About, CEO and head of L&D first; press page, journalists.
Channel / placement: learnt.ai web pages (HTML head and headings)
Brief sections used: Embed at a glance, Messaging (approved lines, message by job), Calls to action (including "Before launch"), The product, Proof, Security and data (short version), Vision, Our story, The founders, How to tell it, Names, links and company details, Voice and style, Guardrails
Research used: none. Display limits for titles and descriptions are not in research: see "Lengths" below.
Experiment: none for these tags. The home page H1 becomes EXP-R1-20 from L (post-launch version only).
Launch timing: pre-launch (home, About); press page from L (see indexing note)
Status: draft. **To be reconciled with copywriter's drafts:** no files existed in `marketing/web/` on 5 Dec 2026, so these are proposals written from the brief. When copywriter's pages land, headings here follow the copy, not the other way round.

# On-page proposals

Owner: `seo-conversion-specialist`. Written Saturday 5 December 2026.

## Lengths

Character counts include spaces. The working targets used here are about 60 characters for titles and about 155 for meta descriptions. Those are common practice, not a confirmed rule: search engines cut by pixel width and may rewrite both `[VERIFY: ask market-researcher for current Google guidance on title links and snippets]`. Check each in the CMS preview before publishing.

## Rules applied

- Brief wording only; British English; no exclamation marks, no hype, no avoided words.
- Pre-launch: Book a demo is the only call to action. No "Get started free", no "First 25 users free" (taxonomy marks `EASE` with the free allowance as post-launch only), no launch date or "coming soon".
- Vision and story go on About, not on the home page (brief: "Product and use-case pages still lead with outcomes").
- No patent, customers, results, integrations, VAT, US prices or tool-library closure.

---

## 1. Home page, pre-launch (https://learnt.ai/)

### Title tag

| Option | Text | Characters |
|---|---|---|
| **A (recommended)** | Your people, measurably better at what matters \| Embed | 54 |
| B | Embed by Learnt.ai \| Competent, not just trained | 48 |

A leads with the brief's one-line message ("Grab attention") and keeps the same title after launch, so the page's search listing doesn't churn on 12 January. B puts the full name first, for brand searches.

### Meta description

| Version | Text | Characters |
|---|---|---|
| **Pre-launch** | Embed keeps what matters fresh, and shows you who can do it. No more than 3 minutes a week, built from content you already have. Book a demo. | 141 |
| Post-launch (for reference, swap on L) | Embed keeps what matters fresh, and shows you who can do it. About 20 minutes to set up. First 25 users free. Get started free. | 127 |

### Heading structure (pre-launch)

| Level | Heading | Characters | Brief source |
|---|---|---|---|
| H1 | Your people, measurably better at what matters. | 47 | Messaging, "Grab attention" |
| Under H1 (paragraph, not a heading) | Embed turns your standards, values and know-how into everyday performance, with a living picture of capability to prove it. Button: Book a demo | | Positioning; Calls to action, "Before launch" |
| H2 | You can't see whether people can actually do what matters until it goes wrong. | 78 | Message by job, "Name the problem" |
| H2 | A few minutes a week of practice on what matters, timed so it sticks. | 69 | Message by job, "Explain how" |
| H3 | Keep it fresh | | The product, 1 |
| H3 | Prove it | | The product, 2 |
| H3 | Built from what you have, led by people | | The product, 3 |
| H2 | Your LMS records that training happened. Embed shows whether it stuck. | 70 | Approved lines |
| H2 | Backed by science. | 18 | Approved lines; proof placed here, link See the science |
| H2 | Your data, protected | | Security and data (short version only); `[HUMAN: link to security page, no URL in brief]` |
| H2 | See it for yourself | | Closing section with Book a demo. Copywriter to choose wording from the brief; what a pre-launch demo offers is open in `marketing/flags.md` (Outbound) |

One H1 only. Section headings describe what follows; none is written just to carry a keyword.

### Structured data (home)

**Organization** (JSON-LD), fields from the brief only:

| Field | Value | Source |
|---|---|---|
| `@type` | Organization | |
| `name` | Learnt.ai | Names |
| `legalName` | Nimbus Learning Ltd | Company details |
| `url` | https://learnt.ai/ | Key links |
| `email` | hello@learnt.ai | Company details |
| `address` | 203 Tanworth Lane, Shirley, Solihull, B90 4DB; country GB | Company details |
| `identifier` | Company number 10708499 (registered in England and Wales) | Company details |
| `founder` | David Law; Aidan Brooks (as Person, name only) | Our story |
| `logo` | `[HUMAN: logo file and URL]` | not in brief |
| `sameAs` | `[HUMAN: official handles]` | open question in the brief |
| `foundingDate` | `[HUMAN]` | not in brief |

**SoftwareApplication** (Embed): propose adding from L only, because before launch there's nothing to sign up for.

| Field | Value | Source |
|---|---|---|
| `name` | Embed | Names |
| `description` | Embed makes your people measurably better at what matters. | Embed at a glance |
| `publisher` | Learnt.ai (the Organization above) | Names |
| `url` | https://learnt.ai/ | Key links |
| `applicationCategory` | `[VERIFY: which schema.org value fits; research]` | not in brief |
| `operatingSystem` | `[HUMAN]` | not in brief |
| `offers` | `[HUMAN: decide]`. If used, only the brief's annual pricing in pounds. Don't set the VAT field (open question) and don't state that monthly payment includes the free 25 (open question). | Pricing |
| `aggregateRating`, `review` | **Never.** No customer reviews exist. | Guardrails |

**FAQ:** none on the pre-launch home page. If copywriter adds an FAQ section after launch, mark up only questions answered word for word from the brief (for example set-up time "About 20 minutes"; time per person "No more than 3 minutes a week"). Whether search engines still show FAQ rich results for this kind of site is `[VERIFY: research]`; the markup is optional.

### Other head tags

- Canonical: https://learnt.ai/
- Open Graph and social card: title and description as above; image `[HUMAN: brand assets]`.
- No `hreflang`: one English page for the UK and US.

---

## 2. Press landing page (URL `[HUMAN]`; none in the brief)

### Indexing: decide before the page goes up

Pitches go out under embargo from about Wed 16 Dec and may link here. But the page is public, and there's no public announcement before L. Proposal: **until the embargo lifts, either keep embargoed material off this page (send it to journalists directly) or set the page to `noindex` and leave it unlinked from the site; from L, make it indexable and link it from the footer.** `[HUMAN: decide; flagged]`. A `noindex` page is still public to anyone with the link, so it must not carry anything embargoed.

### Title tag

| Text | Characters |
|---|---|
| Press and media \| Embed by Learnt.ai | 36 |

### Meta description

| Text | Characters |
|---|---|
| Facts, founder backgrounds and company details for journalists writing about Embed by Learnt.ai. Press questions: hello@learnt.ai. | 130 |

hello@learnt.ai is the only media contact until Dave names another (flagged).

### Heading structure

| Level | Heading | Characters | Brief source / note |
|---|---|---|---|
| H1 | Press and media | 15 | |
| H2 | Embed in one line | | "Embed makes your people measurably better at what matters." plus Positioning and Category |
| H2 | Fact sheet | | Embed at a glance table; Pricing approved lines (no VAT, no US prices) |
| H2 | Why we built it | | Vision and mission; approved story lines |
| H2 | The founders | | Founders table only; no LinkedIn links until Dave confirms profiles are live |
| H2 | The science behind Embed | | Headline trial with the "clinicians in a trial, not Embed customers" note; link See the science |
| H2 | Images | | `[HUMAN: logo, screenshots, headshots]`; omit the section until assets exist |
| H2 | Company details | | Company details paragraph, verbatim |
| H2 | Media contact | | hello@learnt.ai |

### Structured data

Organization as on the home page (same values; one definition sitewide is fine). No other type proposed.

---

## 3. About page (URL `[HUMAN]`; none in the brief)

### Title tag

| Option | Text | Characters |
|---|---|---|
| **A (recommended)** | About Learnt.ai \| Built for a world where people still matter | 61 |
| B (shorter) | About us \| Embed by Learnt.ai | 29 |

A uses an approved vision line; at 61 it may be cut slightly in results, so B is the fallback.

### Meta description

| Option | Text | Characters |
|---|---|---|
| **A** | Lots of people are talking about AI. We're focused on the people it affects. Meet David Law and Aidan Brooks, the founders of Learnt.ai. | 136 |
| B | We've spent a combined 35+ years in people development. We know AI from the inside, and we know what people need to keep growing. | 129 |

Both use approved story lines word for word (A adds the founders' names from the brief). Aidan's title is Co-Founder and Commercial Lead; "the founders" describes both as the brief's "Who we are" line does.

### Heading structure

| Level | Heading | Characters | Brief source / note |
|---|---|---|---|
| H1 | Built for a world where people still matter. | 44 | Approved vision line |
| Under H1 (paragraph) | Vision and mission, verbatim | | Vision |
| H2 | What we believe | | The four "What we believe" points |
| H2 | Our story | | "We've spent a combined 35+ years in people development…" Never split the 35+ years |
| H3 | What we built first | | "110 AI tools … used by more than 34,000 people". Say "we've put our focus on Embed"; never announce the tool library closure |
| H3 | Why we chose people | | "Lots of people are talking about AI. We're focused on the people it affects." |
| H2 | The founders | | Founders table only: David Law, Founder; Aidan Brooks, Co-Founder and Commercial Lead. Only employers named in the table |
| H2 | Part of the conversation | | The AI Community of Practice, with learnt.ai/join-the-community, untagged, never as a sales route. Optional |
| H2 | See Embed for yourself | | Pre-launch: Book a demo. From L: Get started free, then Book a demo |

Never "passionate" or "authentic". Name an AI fear only to answer it with a hope and an action.

### Structured data

Organization as on the home page, plus the two founders as `Person` with `name` and `jobTitle` from the founders table ("Founder, Learnt.ai"; "Co-Founder and Commercial Lead, Learnt.ai"). `sameAs` for the founders: `[HUMAN: only once Dave confirms the LinkedIn profiles are live]`. `image`: `[HUMAN: headshots]`.

---

## 4. Still to do in this file

- Reconcile with copywriter's drafts in `marketing/web/` as they arrive.
- Add the post-launch versions and the remaining pages (how it works, why Embed, science, use cases, the six use-case pages, pricing, getting started, security) once drafted, using `keyword-map.md` for each page's theme.
