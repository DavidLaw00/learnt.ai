Review of: `marketing/content/customer-launch-kit.md`
Reviewer: brand-reviewer
Date: Sat 5 Dec 2026
Round: first review
Needed: not in the launch-plan deliverables table. Strategist to add it (post-launch, needed only once customers exist).

# Verdict: Not ready

The delivery route is rightly left blank. How results are used is left to the customer. The Tatel & Ackerman quote is word for word with its source. "AI drafts, a person approves" is correct. The LMS line is correct. There are no integrations, customers or dates. But the kit puts words into the customer's mouth on employment and data protection. That is a legal and accuracy risk, so these must be fixed first.

## Issues

### 1. Job-security answer goes beyond the brief (accuracy and legal; Hopes and fears rules, Vision)
- Text: "**Is AI replacing me?** No. AI should strengthen people, not replace them."
- Problem: a flat "No" is a forecast and a promise about the employee's job. Learnt.ai has drafted it into the employer's own communication. The brief gives a belief ("AI should strengthen people, not replace them") and a hope ("Staying valued, confident and good at the parts of the job that need a person"), not an answer. It also says not to put forecasts on AI's impact. Neither Learnt.ai nor a customer can back this "No".
- Fix: drop "No." and start with the brief's belief: "AI should strengthen people, not replace them. Embed uses AI in exactly that way: it drafts, people decide. A person approves, edits or rejects every AI-drafted question before anyone sees it. AI is changing your work. Embed helps you stay great at the parts that need you." If the customer wants to say something about jobs, add `[EDIT: anything your organisation has decided to say about roles. Only say what you can stand behind.]`

### 2. The Data Controller line changes the brief's wording (legal accuracy; check 4, Security and data: "How Embed handles personal data")
- Text: "[EDIT: organisation] is the Data Controller for your data, and Learnt.ai is the Data Processor, following our documented instructions."
- Brief: "under UK GDPR, the customer is normally the Data Controller for its learner and employee data. Learnt.ai is the Data Processor, and processes personal data only to provide, secure, support and improve Embed, following the customer's documented instructions."
- Problems:
  - It drops "normally". That turns the brief's qualified statement into a flat legal assertion.
  - It drops "under UK GDPR".
  - It drops the limit on purpose ("only to provide, secure, support and improve Embed").
  - "our documented instructions" is ambiguous in an FAQ. It could be read as Learnt.ai's instructions.
- Replacing the customer-facing short line was the right decision ("you" would mean the employee). But the replacement must use the brief's wording.
- Fix: "Under UK GDPR, [EDIT: organisation] is normally the Data Controller for its learner and employee data. Learnt.ai is the Data Processor, and processes personal data only to provide, secure, support and improve Embed, following [EDIT: organisation]'s documented instructions. [EDIT: confirm this with your data protection lead, and link to your own privacy notice or data protection contact]"

### 3. "We" and "Our" in the data lines now mean the employer, not Learnt.ai (accuracy; check 4)
- Text: "Our AI providers don't use your data to train their models." / "We never sell customer or learner data." / "…not sent to the AI that creates your content."
- Problem: the kit is written in the employer's voice ("our own policies", "[EDIT: your name and role]"). In that voice, "Our AI providers" and "We never sell" read as the employer's own commitments, but they are Learnt.ai's. "Your content" reads as the employee's content. The writer spotted this problem for line 5 but not for lines 1 to 4.
- Fix: keep the four lines word for word, but attribute them. Put this before the list: "Embed is provided by Learnt.ai. Learnt.ai states:" Keep the lines as a quoted list. This keeps the brief's wording and makes clear who is speaking.

### 4. The category is cut short (check 3; Embed at a glance: Category)
- Text: "It's capability reinforcement, not a course library and not a learning management system."
- Problem: the approved category is "capability reinforcement and assurance".
- Fix: "It's capability reinforcement and assurance, not a course library and not a learning management system."

### 5. The header audience isn't a row from the audience table (check 9; CLAUDE.md draft header)
- Text: "Audience: Employees (launch and internal comms), reached through the customer's leader…"
- Problem: Employees is a row in Hopes and fears, not in the audience table. The person who receives and edits the kit is a customer's CEO or head of L&D.
- Fix: "Audience: CEO, MD or senior leader; Head of L&D (as customers). End readers: Employees (Hopes and fears, launch and internal comms)."

### 6. The science link and the `[EDIT]` convention aren't in flags (checks 15 and 17)
- Text: "https://learnt.ai/embed-science" (untagged) and the `[EDIT: ...]` placeholder type.
- Problems:
  - The untagged link is justified, but the gap isn't in `marketing/flags.md`.
  - `[EDIT]` isn't one of the two placeholder types in CLAUDE.md. A pre-launch search for `[HUMAN` and `[VERIFY` won't check it. Customer-editable fields are a reasonable idea, but Dave should approve the convention.
- Fix: add one flag covering both. Ask growth-lead whether customer-kit links get a code (it can share the sales-collateral code requested for the one-pager). Ask Dave to approve `[EDIT: ...]` as a customer-fill marker that ships in the published kit.

Resubmit after fixes 1 to 5. The review will start again from the top.
