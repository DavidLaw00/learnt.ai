Purpose: What the live public website says about the open questions and gaps in the brief, so Dave can confirm answers and update the brief.
Audience: Internal (Dave)
Channel / placement: Research note
Brief sections used: Open questions; Names, links and company details; Proof; Security and data
Research used: the public learnt.ai pages, rendered in a browser on 6 Dec 2026 (no Bubble editor access)
Experiment: none
Launch timing: both
Status: ready for human

# Live website scan, 6 Dec 2026

The public Embed pages were read as a visitor would see them. The Bubble editor was not opened. **Nothing here changes the brief.** The brief stays the team's source of truth until Dave moves an answer into it. Each item below is a *proposed* answer, quoting what the live site says.

## 1. The brief's links don't match the live site (urgent)

Every teammate links to the URLs in the brief's "Key links" table. Several are wrong on the live site:

| Brief says | Live site | What's there |
|---|---|---|
| `https://learnt.ai/` (Home) | same URL | **The older AI-tools product**, not Embed ("Custom Reports in seconds", "Over 110 Tools & AI Sidekicks"). The Embed overview is `/embed-platform`. |
| `/embed-how-it-works` | **404** | The live page is `/embed-how-embed-works`. |
| `/pricing` | same URL | **The older product's pricing** (Free, Starter, Essentials, Professional). Embed pricing is `/embed-pricing`. |
| `/signup` (Get started free) | `/signup` exists | The Embed pages' own "Get started free" buttons go to **`/onboarding`**. Which is right for Embed? |
| `/embed-getting-started`, `/embed-science`, `/embed-use-cases`, `/embed-why-embed`, the six use-case pages | same | Live Embed pages. |
| `https://app.learnt.ai/book-a-demo` | same | Used by every Embed page. |
| `/news` (Blog) | same | Linked from the Embed footer as "News". |

Live Embed pages the brief doesn't list: `/embed-platform` (overview), `/embed-whats-included`, `/embed-pricing`, `/embed-about`, `/embed-contact`, `/embed-glossary`, `/embed-careers`, `/embed-privacy`, `/embed-cookies`, `/embed-terms`, `/embed-data-processing-agreement`, `/embed-providers`.

No press page and no security page were found. The closest to a security page is `/embed-providers`.

**Proposed fix:** Dave updates the brief's link table (home → `/embed-platform`, how it works → `/embed-how-embed-works`, pricing → `/embed-pricing`, Get started free → `/onboarding` or `/signup`, plus the new pages). The team then updates every link in its drafts in one pass.

## 2. Open questions the site appears to answer

| Open question in the brief | What the live site says | Proposed answer for Dave to confirm |
|---|---|---|
| **Monthly payment: is the first 25 free when paying monthly?** | `/embed-pricing` has Monthly and Yearly toggles; its table shows "1–25: Free" in the paid-monthly column; it says "Your first 25 places stay free. You pay only for places 26 and up." | Yes: the first 25 places are free whichever way you pay. |
| **Is the free 25 time-limited?** (raised for ads, under UK advertising rules) | `/embed-pricing`: "£0 · Free, ongoing". `/embed-getting-started`: "Your first 25 users are free… Not a trial that runs out." | No time limit: free, ongoing. |
| **What counts as a place?** (not asked, but needed for clear free-offer wording) | `/embed-terms`: a place is for "one named learner enabled to receive or complete practice… Administrator-only users who do not receive learning do not count." | Add to the brief if you want ads to state it. |
| **VAT** | `/embed-pricing` doesn't mention VAT or tax. `/embed-terms`: "Your accepted order or checkout states the plan, learner-place allowance, fees, currency, taxes and billing period." Paddle is merchant of record (`/embed-providers`). The old product's pricing page says "Price does not include applicable taxes." | **Not answered on the Embed pages.** Likely "prices exclude VAT, which is added at checkout", but Dave must confirm. The Embed pricing page may need a line too. |
| **Subprocessors and DPA: who handles file processing and transactional email; can we send the list and DPA?** | Both are public: `/embed-providers` and `/embed-data-processing-agreement`. Providers listed: Bubble (hosting, database, file storage), OpenRouter, OpenAI, **Anthropic**, **Postmark** (transactional email), **WorkOS** (single sign-on, where used). Paddle is listed separately as merchant of record. The page is marked "Draft for launch · Version 1.3 · Revised 3 December 2026". | Transactional email: Postmark. File storage: Bubble. The list and DPA are public pages. **The brief's suppliers table is out of date:** it lacks Anthropic, Postmark, WorkOS and Paddle. |
| **Integrations; how people receive nudges** | "Embed sends a short scenario or knowledge check built from your own training." "Everything happens in Embed. No calls to book, nothing to install." "Do I need to involve IT? Not to get started." WorkOS single sign-on "where used". | **Not answered.** No delivery channel is named anywhere. Single sign-on exists as an optional feature; is it an integration you want to claim? |
| **Customer proof** | None on the site. The DPA says "No public case study, testimonial or disclosure of identifiable customer content is authorised by this DPA." | Still none. |
| **Walkthrough film** | `/embed-how-embed-works` has a "Product walkthrough · Watch the walkthrough" section. Its length and content aren't shown. | It exists; its length and main points are still needed. |
| **Social handles** | The Embed footer's social icons (LinkedIn, YouTube, X, Facebook, Instagram) link nowhere yet (`#`). The older product's footer links to a Learnt.ai LinkedIn company page, X, Instagram, Facebook and a YouTube channel. | Confirm which accounts are official for Embed, and fix the Embed footer icons. |

## 3. Gaps flagged by the team that the site answers

| Flag | What the live site shows |
|---|---|
| **Science page: is every source linked?** (gates the line "linked to every source" in ads, pages and press) | **Yes.** `/embed-science` lists DOI or PubMed links for every claim in the brief, including Tatel & Ackerman, Murre & Dros, Cepeda, Dunlosky, Roediger & Karpicke, Rowland, Adesope, Pan & Rickard, Kerfoot and Martinengo. |
| **What happens in a demo** | Embed pages say: "Bring one piece of training and one mistake that keeps happening. We'll show you how Embed would handle it." and "Book a demo and we'll show it working on your own training." No length is stated on Embed pages. The old product says "30 minutes" for its own demo. |
| **Company details, About and Contact pages** | `/embed-contact` matches the brief's company details exactly. `/embed-about` and `/embed-contact` exist. |

## 4. Things on the site the team must **not** use yet

The site uses claims the brief doesn't contain. The team can't use them until Dave adds them to the brief:

- **Extra science sources** on `/embed-science`: Arthur and colleagues (1998), Latimier, Peyre & Ramus (2021), Butler (2010), VanLehn (2011) and Bloom (1984), among others.
- **Plan name** "Capable" for the paid tier on `/embed-pricing`.
- **About-page story** ("David started Learnt.ai as an instructional design toolkit…") and the founders' own messages, which differ from the brief's "Our story".

## 5. Site and brief differences Dave may want to know about

These are outside the team's scope (the website is Dave's), noted only for consistency:

- The site uses "learner" outside pricing in places ("Nothing reaches a learner…"), and the founders' messages on `/embed-about` use "passionate", which the brief avoids.
- `/embed-pricing` shows "Pay annually and save 20%" and the monthly column, which the team has been holding back until the monthly question is settled. If section 2's answer is confirmed, the team can use them too.
- The home page and `/pricing` still present the older product, which the brief says isn't marketed to Embed's audience. Visitors from press or ads who reach `learnt.ai/` will see the old product.
