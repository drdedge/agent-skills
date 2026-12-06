# Plain and procedural

**Use for:** emails and messages; internal notes; anything without a more specific profile; text for non-native or non-specialist readers; procedures and operational instructions.
**Reader:** someone who needs to act or understand quickly, may not be a specialist, and may be reading in a second language.
**Also load:** `house-style.md` when the text has numbers or will leave the team.

## 1. General plain language (default)
1. Give readers the information they need for their task, in the order they need it.
2. Put the point or request in the first sentence.
3. Choose headings, vocabulary and layout for the actual reader.
4. Keep specialist terms the reader needs and explain them once. Plain language does not mean removing complexity that affects a decision.
5. One idea per paragraph.
6. For a short answer, give the answer and the reason or condition needed to use it. Add a next action only if necessary, then stop. This is not a three-sentence formula. Do not add a hook, anecdote, headings or recap to make a simple reply feel substantial.

## 2. Emails and messages
1. First line: the request, decision or answer. Context afterwards, only as much as the reader needs.
2. If an action is needed, say who, what and by when.
3. Teams or Slack: one to three short paragraphs; no headings; no sign-off formulas.
4. Email: a subject line that states the point ("Approval needed by Friday: Borrower B waiver"), not the topic ("Borrower B").
5. No "I hope this finds you well", "Just following up", "Please don't hesitate to reach out".
6. Keep a natural contraction or useful ordinary phrase when it fits the recipient. Warmth can come from clarity and consideration. Do not invent shared experience, add jokes by default or end with a question that needs no answer.

Example (fictional):
> Subject: Approval needed by Friday: Borrower B covenant waiver
>
> Can you approve a one-quarter leverage covenant waiver for Borrower B by Friday? The sponsor is injecting £5m of equity, and we receive a 25bps fee. The deal team and Legal support it. The term sheet is attached.

## 3. Accessible writing for non-native or non-specialist readers
Selected controlled-language rules, not a claim of conformity with any standard.
1. Target 15 to 25 words per sentence where natural. One main idea per sentence.
2. Active voice, explicit actors, familiar verbs.
3. Use the same term for the same thing every time. Use "it" or "they" only when the referent is unambiguous.
4. Avoid double negatives, long noun strings ("loan amendment request approval process") and unnecessary nominalisations ("make a decision" → "decide").
5. Keep essential financial and legal terms and qualifiers; explain them.
6. Join related short sentences when the rhythm becomes mechanical.

Example (fictional):
- Before: "Notwithstanding the fact that the borrower's delivery of the compliance certificate has been subject to delay, the facility agent's issuance of a notice is not required at this juncture."
- After: "The borrower's compliance certificate is late. The facility agent does not need to send a notice yet."

## 4. Procedures and operational instructions

### Structure
1. Title, owner and scope.
2. Terms defined once.
3. Rules and prohibitions, before the steps.
4. Numbered steps grouped by stage or trigger.
5. Escalation, as a table when it is time-based.

### Rules
1. Each step: condition first, then the action. "If the certificate is missing, email the CFO."
2. One action per step, in the imperative.
3. Every check has an explicit branch for both outcomes. If the source does not define what happens when a check fails, write `[[TBC: action not defined in source]]` and flag it.
4. State inputs and the expected result where they are not obvious.
5. Keep all safety-critical, legal and control steps from the source; never shorten them away.
6. Reference systems, templates and forms by their exact names.

### Checklist
- [ ] Prohibitions stated before the steps.
- [ ] Every check has both branches, or a flagged gap.
- [ ] Time-based escalation in a table.
- [ ] Terms used consistently.

### Example (fictional)
| Business day after due date | Action | Owner |
|---|---|---|
| Day 1 | Check the agent inbox and data room. If the certificate is there, log it and stop. If not, email the borrower's CFO using the standard reminder template. | Operations |
| Day 3 | If the certificate has still not arrived, notify the deal team lead and Portfolio Monitoring. | Operations |
| Day 5 | If the certificate has still not arrived, escalate to the head of portfolio management and Legal. | Operations |

## Avoid
Buried requests; "just following up" emails with no ask; walls of text for a procedure; steps that combine several actions; claiming conformity with any controlled-language standard.

Influences: plain-language guidance, controlled-language principles for technical writing. See `sources.md`.
