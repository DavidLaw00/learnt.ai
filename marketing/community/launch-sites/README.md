Purpose: Which launch, directory and review sites Embed goes on after Product Hunt, which it skips and why, and the shared rules for all of them.
Audience: Internal (Dave and whoever submits the listings)
Channel / placement: Launch sites, directories and software review sites (`LS`)
Brief sections used: Embed at a glance, Guardrails (no invented reviews, ratings or customers), Open questions (customer proof, VAT, US prices), Calls to action
Research used: marketing/research/launch-sites.md (checked 2026-12-05), section 2 and Notes
Experiment: none (`BASE` links)
Launch timing: post-launch
Status: in review (resubmitted 6 Dec 2026 after marketing/reviews/community-launch-sites.md)

# Other launch sites: what's in and what's out

## In: listings drafted (submitted by a human, from launch day)

| Site | File | Research fit | When | Why it's in |
|---|---|---|---|---|
| G2 | `g2.md` | High | From Wed 13 Jan (L+1) | Research's first choice: B2B buyers, including HR and L&D software buyers, use review sites in evaluation |
| Capterra, GetApp, Software Advice (owned by G2 since the deal announced 29 Jan 2026) | `capterra.md` | High | From Wed 13 Jan | Buyer research; UK site exists |
| TrustRadius | `trustradius.md` | Medium to high, US-leaning | From Wed 13 Jan | Free listing for any product that fits its taxonomy |
| SaaSHub | `saashub.md` | Low to medium | From Thu 14 Jan | Free; comparison and search traffic |
| eLearning Industry directory | `elearning-industry.md` | Medium, with a category risk | **On hold** until a human confirms a category that isn't LMS or authoring | L&D buyers, but its categories may position Embed as an LMS, which the brief forbids |

**Why after Product Hunt, not before:** CLAUDE.md says no public announcement before 12 January, and a live profile is public. Submitting on L+1 also keeps launch-day attention on Product Hunt and replies. Approval times for these sites weren't found in research, so the profiles go live whenever each site approves them.

**Reviews:** none exist, because there are no customers who can review Embed yet (the brief: customer proof is an open question). These files are listings only. No one asks for, writes, buys or incentivises a review. When real customers exist, any invitation to review is a separate plan that follows each site's own rules, and Dave decides it.

## Out: skipped, with the reason

| Site | Research says | Decision |
|---|---|---|
| **Show HN (Hacker News)** | "Low: developer audience, and the product needs sign-up. Not recommended for this launch." Show HN guidelines list "sign-up pages" as off topic because they "can't be tried out", and ask posters to "make it easy for users to try your thing out, preferably without having to sign up" `[VERIFY: news.ycombinator.com/showhn.html]` | **Skip.** Embed needs sign-up, so a Show HN post would break the site's own guidelines, and the audience isn't CEOs or heads of L&D. No draft written. |
| **BetaList** | "Low: early adopters and founders. And it is for pre-launch products, which conflicts with 'no public announcement before L'." Reportedly paid only ($39 to $129 USD, `[VERIFY]`) | **Skip.** A pre-launch listing breaks the no-announcement rule; after launch it no longer fits the site; and it's paid, against a £10,000 budget. |
| **There's An AI For That, Futurepedia** (AI tool directories) | "Low: AI enthusiasts, not HR buyers. Also risks framing Embed as an 'AI tool', against the brief's 'lead with human capability'." Paid listings | **Skip.** Wrong audience and the wrong frame for the brief. |
| **Indie Hackers** | "Low: indie founders, not buyers." No official self-promotion rules page found `[VERIFY]` | **Skip.** Low fit, and rules unclear, so no post is planned. |
| **AlternativeTo** | "Low." Self-promotion rules not found | **Skip.** Low fit (research). A comparison directory also sits badly with the no-competitor rule `[VERIFY: how listings are presented]`. |
| Uneed, Peerlist, Microlaunch, Fazier | Not researched; "low B2B fit expected" | **Skip** unless Dave asks for research. |

## Rules for every listing

- A human creates the vendor account, claims or submits the profile, and verifies it. The team doesn't. `[HUMAN: who, from which work email]`
- The profile names Learnt.ai as the vendor (Learnt.ai is a trading name of Nimbus Learning Ltd).
- Listing text only from the brief. No ratings, review counts, customer logos, "trusted by", results, integrations, a patent, a target sector, or dollar prices.
- **Prices:** VAT is still an open question, and brand-reviewer has flagged it as a go-live gate for any public price list. Fill a price field only after the brief answers VAT. If a field needs US dollars, leave it blank (US prices are an open question). `[HUMAN: answer VAT in the brief]`
- Category: never "Learning Management System", "LMS", "course library" or "e-learning platform". Each file proposes categories to check against the live list `[VERIFY]`.
- Field limits for these sites weren't in research. Every file gives character counts; check them against the form `[VERIFY]`.
- One tagged link per profile. The site slugs (`g2`, `capterra`, `trustradius`, `saashub`, `elearningindustry`) are proposed in `marketing/seo/tracking-plan.md`, section 9, and aren't in use until growth-lead adds them to the taxonomy.
- Every file goes through `brand-reviewer`, then Dave.
