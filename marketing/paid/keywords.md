Purpose: Google Search keywords for each ad group in `plan.md`, grouped by intent and use case, with match types, a shared negative list, and the competitor-term decision flagged for Dave.
Audience: Risk, compliance or assurance lead; Head of L&D; Operations leader; CEO, MD or senior leader (as searchers)
Channel / placement: Google Search
Brief sections used: Use cases, Audience, Guardrails (not an LMS or course library; no competitor names), Names (Embed, Learnt.ai; Create not promoted)
Research used: `marketing/research/keywords.md` (checked 2026-12-05); `marketing/seo/keyword-map.md` (section 3, compliance starting list and negatives)
Experiment: EXP-R1-23 (group G1's keywords are fixed for the test); `BASE` for the rest
Launch timing: post-launch (from Tue 12 Jan 2027)
Status: ready for human (brand review: Ready, 6 Dec 2026, marketing/reviews/paid-pack.md)

# Paid search keywords

## Read this first

- **No volumes, costs or competition data exist** (`keywords.md`: no keyword tool was available). Nothing here is estimated. `[HUMAN: run every phrase below through Google Keyword Planner for the UK and US separately by Fri 11 Dec; give the results to market-researcher to record with tool, date and location settings]`. Phrases with no measurable volume are paused before launch, not deleted.
- **Every phrase comes from research's example list** or is a close variant of one (singular/plural, US spelling). Variants are marked "variant".
- **Keywords aren't copy.** A searcher's phrase such as "LMS alternative" never becomes ad wording (brief: Embed is never an LMS). US spellings are keywords only; ads stay in British English.
- **Match types.** `"phrase"` and `[exact]` only in Round 1. No broad match: the budget is small, there's no conversion history, and broad match relies on it `[VERIFY: current match-type behaviour, Google Ads Help; not in research]`. Broad match can be tested in Round 2 once sign-ups are tracked.
- Intent codes from research: **I** informational, **C** commercial, **T** transactional, **N** navigational. Round 1 funds C and N first; I phrases are on a short leash (`optimisation.md`).

---

## 1. Keywords by ad group

### G1 `RISK_COMP` (UK, EXP-R1-23) and G9 `RISK_COMP` (US): compliance

Landing page /embed-compliance. **Fixed for the length of EXP-R1-23:** no keywords added or removed mid-test except negatives (`testing.md`).

| Keyword | Match | Intent | Research theme | UK | US |
|---|---|---|---|---|---|
| compliance training evidence | phrase, exact | I / C | Compliance training evidence | yes | yes |
| evidence of competence for auditors | phrase | I / C | Compliance training evidence | yes | yes |
| compliance training records audit | phrase | I / C | Compliance training evidence | yes | yes |
| regulator evidence of training | phrase | I / C | Compliance training evidence | yes | yes |
| competence assurance | phrase, exact | C | Competence assurance (UK) | yes | no |
| competence management system | phrase, exact | C | Competence assurance (UK) | yes | no |
| competency assurance framework | phrase | C | Competence assurance (US spelling to test) | yes | yes |
| competency management system | phrase, exact | C | variant (US spelling) | no | yes |
| training completion vs competence | phrase | I | Completion vs capability | yes | yes |
| competence vs training records | phrase | I | Completion vs capability | yes | yes |

### G2 `LND_GEN` (UK) and G10 `LND_GEN` (US): reinforcement and capability

Landing page /embed-how-it-works.

| Keyword | Match | Intent | Research theme |
|---|---|---|---|
| training reinforcement software | phrase, exact | C | Spaced repetition / reinforcement |
| learning reinforcement platform | phrase, exact | C | Category / alternative |
| microlearning reinforcement | phrase | C | Spaced repetition / reinforcement |
| spaced repetition for employees | phrase | C | Spaced repetition / reinforcement |
| retrieval practice at work | phrase | C | Spaced repetition / reinforcement |
| employee knowledge testing software | phrase | C | Category / alternative |
| capability assessment tool | phrase | C | Capability assessment |
| workforce capability mapping | phrase | C | Capability assessment |
| knowledge retention after training | phrase | I | Skills decay / forgetting |
| beyond completion rates | phrase | I | Completion vs capability |
| measure training effectiveness | phrase | I / C | Proving training impact |
| prove training ROI | phrase | I / C | Proving training impact |

Not bid on in Round 1, from the same research themes:
- **"skills assessment software", "skills gap analysis tool":** likely to draw recruitment and hiring-test searches. Test in Round 2 with the hiring negatives in place.
- **"skills decay", "skill fade", "forgetting curve training", "how quickly do people forget training":** informational, and academic and student searches are likely. `keyword-map.md` gives these to a future article (G-1), not to an ad.
- **"LMS alternative":** people searching it want an LMS; Embed isn't one. Research says it's for targeting research only. Not bid on unless Dave decides otherwise.
- **"Kirkpatrick level 3 behaviour", "L&D metrics for the board":** informational how-to searches. Round 2, if at all.

### G3 `OPS_HS` (UK): health and safety

Landing page /embed-health-and-safety.

| Keyword | Match | Intent | Research theme |
|---|---|---|---|
| health and safety refresher training | phrase | I / C | Health and safety refreshers |
| safety knowledge retention | phrase | I / C | Health and safety refreshers |
| keeping safety training fresh | phrase | I / C | Health and safety refreshers |
| safety training refresher | phrase | I / C | variant |
| consistent standards across sites | phrase | I | Operational consistency |
| reduce repeat errors training | phrase | I | Operational consistency |

Not bid on: **"toolbox talk ideas"** (informational, people want free content). It may suit a future article (`keyword-map.md`).

### G4 `RISK_CYBER` (UK): cyber security

Landing page /embed-cyber-security.

| Keyword | Match | Intent | Research theme |
|---|---|---|---|
| security awareness training effectiveness | phrase | I / C | Cyber awareness beyond annual |
| annual security training not working | phrase | I | Cyber awareness beyond annual |
| phishing awareness refresher | phrase | I / C | Cyber awareness beyond annual |
| security awareness refresher | phrase | I / C | variant |

### G5 `ALL_GEN` (UK): brand

Landing page https://learnt.ai/.

| Keyword | Match | Intent |
|---|---|---|
| learnt.ai | exact, phrase | N |
| learnt ai | exact, phrase | N |
| embed learnt.ai | exact, phrase | N |
| embed learnt ai | exact, phrase | N |
| learnt.ai embed | exact | N |

**Never bid on "embed" alone or in other phrases.** It's a common web term (embed code, embed video). Phrase-match brand terms also need the shared negative list (section 3) to keep out "embed code" style searches. Never bid on "Create" or "learnt.ai create" (brief: Create isn't promoted).

### G6 `OPS_SALES`, G7 `LND_LEAD`, G8 `CEO_CULT` (aggressive scenario or Round 2)

| Ad group | Keyword | Match | Intent | Research theme |
|---|---|---|---|---|
| G6 | product knowledge retention sales team | phrase | C | Sales and product knowledge |
| G6 | sales enablement reinforcement | phrase | C | Sales and product knowledge |
| G6 | sales training reinforcement | phrase | C | Sales and product knowledge |
| G7 | manager training reinforcement | phrase | I | Leadership habits after training |
| G7 | leadership development follow-up | phrase | I | Leadership habits after training |
| G7 | making leadership training stick | phrase | I | Leadership habits after training |
| G8 | embedding company values | phrase | I | Values in practice |
| G8 | culture reinforcement | phrase | I | Values in practice |
| G8 | values-based behaviour at work | phrase | I | Values in practice |

The "AI and workforce capability" theme ("upskilling for AI", "workforce readiness for AI") is **not** bid on. It's an informational, vision-level theme that belongs to the launch blog (`keyword-map.md`, theme 13), and an ad on it risks drifting into AI forecasts the brief bans.

---

## 2. Intent summary

| Intent | Round 1 share of non-brand clicks (aim) | Ad groups | Rule |
|---|---|---|---|
| C (commercial) | most | G1, G2, G9, G10, G6 | Main budget |
| I (informational) | a minority | G1 (part), G2 (part), G3, G4, G7, G8 | Pause any I keyword that reaches the spend limit in `optimisation.md` with no sign-up |
| N (navigational, brand) | small, as searches arrive | G5 | Always on from 08:00 on 12 Jan |
| T (transactional) | none found in research | | Watch the search terms report for any |

---

## 3. Negative keywords

**Shared list `NEG_R1_SHARED`, applied to every campaign** (phrase match unless marked). These are judgement, not research: research and `keyword-map.md` suggested the starting set (jobs, salary, course, certificate, qualification, free template, definition). Check them against the real search terms report from day 2 of launch.

| Group | Negatives |
|---|---|
| Jobs and careers | jobs, job, careers, career, vacancy, vacancies, salary, salaries, hiring, recruitment, recruiter, internship, graduate scheme, cv, resume, interview questions |
| Courses and qualifications (people buying or taking a course) | course, courses, free course, free courses, online course, certificate, certification, certified, qualification, diploma, degree, accredited, level 3, level 5, nebosh, iosh managing safely, cscs, osha 10, osha 30, first aid course, manual handling course, fire marshal training, comptia, cissp |
| Students and schools | student, students, school, schools, pupil, pupils, teacher, teachers, classroom, university, college, gcse, a level, exam, exams, revision, homework, essay, dissertation, thesis, worksheet, psychology, ebbinghaus experiment |
| Free stuff and templates | free, template, templates, free template, pdf, ppt, powerpoint template, example, examples, sample, checklist download |
| Definitions and research | definition, meaning, what is, wikipedia, journal, research paper, study pdf |
| LMS shoppers and log-ins | lms training, lms software, lms platform, lms login, learning management system, login, log in, sign in, portal |
| Consumer study tools | flashcards, flashcard app, language learning, app download, android, iphone |
| "Embed" the web term (brand group especially) | embed code, embed video, embed youtube, embed html, iframe, embed link, embed pdf, embedded, embedding (exact: [embed]) |
| Personal and consumer safety or security | report phishing, scam, scam email, my account hacked, antivirus |
| Hiring tests (for Round 2 assessment terms) | pre-employment, aptitude test, psychometric test, candidate assessment |
| Our own older product | create (exact: [learnt.ai create], [learnt ai create]) |

**Watch-outs before applying:**
- **"free"** as a negative blocks searches like "free compliance tracking tool", which might suit "First 25 users free". It stays negative in Round 1 because "free" mostly brings course and template seekers. Revisit after the first search terms report.
- **"embedding"** is in research's culture theme ("embedding company values", G8). The shared list keeps it out of every campaign except G8: add it at campaign level, not account level, when G8 runs.
- **"psychology"** and **"ebbinghaus"** block academic forgetting-curve searches. They don't affect any Round 1 keyword.
- **"level 3"** may clash with "Kirkpatrick level 3"; that phrase isn't bid on in Round 1.

**Campaign-level negatives (keep ad groups from competing):** in `BASE_G-PAID_UK`, add G1's compliance phrases as negatives to G2, so compliance searches go to the test ad group and not to the general one.

---

## 4. Competitor brand terms: Dave's decision

**Not included, in keywords or in targeting.** CLAUDE.md and the brief bar competitor names in copy, and bidding on or targeting competitor brands is a human decision. The default is no (`flags.md`, Budget: "Should the ads bid on or target competitor brand names? The default is no."). Nothing in this plan depends on it.

If Dave ever says yes, the paid media manager will write a separate proposal. Until then, competitor brand names may be added **as negatives** by the account owner (to keep comparison searches out) without being written into this repository `[HUMAN: Dave to decide, by Fri 18 Dec]`.

---

## 5. After launch

- Search terms report, as counts only, reviewed daily from 13 to 15 Jan, then twice a week (`optimisation.md`). New negatives are added here with the date.
- `utm_term` only reaches HubSpot if gap G12 in `tracking-plan.md` is closed. Until then, keyword-level sign-ups come from Google Ads conversion reporting.
- Phrases that bring sign-ups are passed to `seo-conversion-specialist` for `keyword-map.md`.
