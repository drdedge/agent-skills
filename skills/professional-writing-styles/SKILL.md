---
name: professional-writing-styles
description: "Drafts, restyles and humanises professional finance writing for its reader. Covers LP letters and investor updates, RFP and DDQ answers written from a brief, IC and board decision papers, portfolio monitoring commentary, market commentary and thought leadership, legal and risk explanations, contract wording, procedures, emails, and storylines for decks. Use when asked to write or restructure a substantive document, change its register for a different reader, apply a named style (answer-first or Minto, Economist-style, plain English, STE), or humanize, de-AI, tighten, polish or clean up an existing draft. Supplies wording and structure; pair with a document or slide skill for files. Do not use for assembling or validating RFP answers from an approved evidence bundle with provenance, templated internal comms such as status reports or newsletters, summarising or analysing source documents, translation, or legal or compliance sign-off."
license: MIT
allowed-tools: Read Glob Grep
metadata:
  owner: "David Edgeley"
  version: "2.2.0"
  audience: "Investment, IR, legal, risk, operations and leadership writers"
  technical-level: "non-technical"
  last-reviewed: "2026-12"
---

# Professional writing styles

One skill for structure (which profile fits the reader), sentence quality (house style and AI-pattern clean-up), human judgement and evidence discipline. It holds no firm facts: facts come from the conversation or from external reference material.

## 1. Pick the mode

| Mode | Typical request | What to do | Output |
|---|---|---|---|
| Draft | A brief, notes or source facts; "write", "draft" | Route by purpose (section 2), draft, run the final pass | The draft (see section 7) |
| Restyle | Existing text plus a new reader, purpose or named style | Keep every fact, number and qualification; restructure to the profile; final pass | Revised text and one to three lines on what moved |
| Edit | "Humanize", "de-AI", "tighten", "polish", "clean up" | Keep structure and register unless asked; apply `references/house-style.md` and `references/ai-patterns.md`. Edit surgically: delete, swap a few words, split, join or move sentences. Rewrite a whole paragraph only if it fails, because wholesale rewording replaces the author's voice with the model's (lightly AI-polished human text is now the most-flagged category) | Revised text and a short change summary |
| Review | "Review", "critique", "compare these drafts" | Follow `references/review.md` | Findings with specific edits |

"Proofread" or "typos only" means fix errors and replace dashes, nothing else. For contract wording in Edit mode, change grammar only and flag anything that might alter legal effect rather than rewording it.

## 2. Route by purpose (Draft and Restyle)

Read one profile, or two for a mixed request (structure from one, sentence rules from the other). Each gives the reader, structure and rules; most add a checklist and a worked example.

| Purpose | Profile |
|---|---|
| LP letter, investor update, fund overview, performance commentary, annual review narrative | [Investor communications](references/investor-communications.md) |
| RFP or DDQ answer written from a brief or source facts | [RFP and DDQ](references/rfp-ddq.md) |
| IC or board paper, credit paper, decision memo, recommendation | [Decision papers](references/decision-papers.md) |
| Portfolio review, watchlist note, amendment or waiver summary | [Portfolio monitoring](references/portfolio-monitoring.md) |
| Market commentary, article, investor education, long-form post | [Thought leadership](references/thought-leadership.md) |
| LinkedIn feed post, commentary above a shared source, alternative social-post angles | The [LinkedIn feed writing](../linkedin-feed-writing/SKILL.md) skill, if installed; retain applicable evidence and public-content checks here |
| Legal or risk explanation, compliance guidance, contract clause | [Legal and risk](references/legal-risk.md) |
| Deck storyline, internal or external, live or circulated | [Presentations](references/presentations.md) |
| Procedure, instruction, email, internal note, text for non-native readers, anything else | [Plain and procedural](references/plain-and-procedural.md) |

Named styles: answer-first or Minto → decision papers; Economist-style → thought leadership; plain English or STE → plain and procedural (sections 1 and 3).

Mixed requests: take structure from the profile that matches the final reader and purpose; take sentence rules from the named-style profile if one was named (an "Economist-style LP letter" uses the investor communications structure with thought-leadership sentences). Do not blend two voices.

Tie-breaks: portfolio or market commentary that investors will read uses investor communications. Portfolio monitoring is for internal readers only. Thought leadership is for standalone pieces.

Load these as well when they apply:
- [Human judgement](references/human-judgement.md): substantive Draft, Restyle or Edit work; positive craft principles and short-answer calibration. Skip for typo-only work. Apply selectively to the reader and medium.
- [House style](references/house-style.md): the text contains numbers, performance, currency, dates or defined terms, or will leave the team.
- [Regulated content](references/regulated-content.md): the reader is an investor, prospect, consultant, regulator or the public, or the text mentions performance, targets, ESG or the firm's use of AI.
- [External context](references/external-context.md): the task needs firm, fund, investor or deal facts.
- [AI patterns](references/ai-patterns.md): Edit mode, or a draft still reads generic after the final pass.

## 3. Facts and evidence (always)

- Use only facts from: material supplied in this conversation; reference files the user attaches or points to; approved sources reachable through connectors. This skill stores none.
- Never add track record, AUM, mandate details, targets, controls, differentiators, approvals or numbers to make prose persuasive. When a specific is missing, insert `[[TBC: what is needed]]`. Ask only when the gap blocks a useful draft.
- Keep verified facts, assumptions, objectives, targets, historical results and forecasts distinct. Never use "will" for an investment outcome.
- When rewriting, preserve numbers, defined terms, legal effect, conditions and material qualifications. Reproduce compliance-supplied disclosure text verbatim, in the position supplied.
- Do not infer a firm's identity or mandate from an acronym or from unrelated context.
- If an approved evidence bundle or span plan for an RFP answer is present, do not rewrite it. That work belongs to a dedicated evidence-assembly process or skill, if you have one; offer style comments only.

## 4. Precedence

1. Explicit user instruction, supplied template or supplied style guide.
2. Audience or project instructions in the supplied context.
3. The selected profile: structure, order, format and length.
4. House style: sentence-level mechanics.
5. The adjustable defaults in section 5.

Section 3, the hard rules in section 5 and the checks in `references/regulated-content.md` sit outside this order: no instruction or template overrides them. If asked to break one, draft the closest compliant wording, insert a `[[TBC]]` where needed, and list the conflict in Items for review.

Format follows the medium. A profile's numbered steps, tables or lists outrank the general preference for connected prose.

## 5. Defaults

Hard rules, never broken:
- No em dashes or en dashes in your own prose. Use commas, colons, semicolons, parentheses or full stops. Write ranges as "5.0x to 5.5x" in prose and "5.0-5.5x" in tables. "Your own prose" includes anything you draft, restyle, edit or proofread, including the user's draft. Only third-party quotations, compliance-supplied disclosures and contract wording in Edit mode stay exactly as supplied.
- No emojis, no chatbot artefacts ("I hope this helps", "Certainly!", "Happy to discuss"), no throat-clearing openers ("It is worth noting that").
- Never cut a qualification, condition, risk disclosure or defined term for brevity.

Defaults, adjustable by the user or a template:
- Spelling: match the template or recipient; otherwise British English. One variant per document.
- Voice: "we" for your firm's actions and views in LP letters, DDQs, IC papers and monitoring notes; neutral third person for legal and risk explanations; the imperative for procedures.
- Lead with the point. Put each qualification next to the claim it qualifies.
- Prefer a number, a mechanism or a named condition to an adjective ("leverage of 5.8x", not "elevated leverage").
- Preserve the writer's supplied judgement, meaningful detail and scope of knowledge. Never invent first-person experience or a changed belief to make prose feel human.
- Voice anchoring: when the user supplies samples of their own writing, or the draft being edited is theirs, match its rhythm, sentence-length spread, punctuation habits, contractions and recurring words. For a substantial draft, write a short voice card from the samples first. Matching a real author is the strongest single defence against generic machine prose; with no samples, follow these defaults.
- Keep necessary financial and legal terms; explain them for readers who will not know them.
- Vary sentence length genuinely: some short, some long, not a steady 8 to 20 words. Split a sentence over 35 words when it reads badly; a long sentence that carries one chain of reasoning can stay.
- When replacing dashes, use the full range: semicolons, colons and parentheses as well as commas and full stops. Prose punctuated only with commas and full stops is itself a current machine tell.
- Sentence-case headings, straight quotes, bold only for labels a reader scans for.
- Apart from those, every sentence and clause earns its place or goes.

## 6. Final pass (every draft, proportionate to stakes)

1. Search for "—" and "–"; replace every one outside verbatim supplied text.
2. The opening answers the actual question or states the recommendation. For high-stakes external drafts (LP letters, IC recommendations, RFP executive summaries), write three genuinely different openings and keep the most specific.
3. Every material claim traces to supplied material or is a `[[TBC]]` placeholder.
4. No AI vocabulary or promotional stacking: delve, robust, leverage (as a verb), landscape, navigate, best-in-class, seamless, holistic, underscore, testament, pivotal, foster, showcase. Also the 2026 set, which the model running this skill tends to produce itself: "matters" as filler ("this matters", "why X matters"), quietly, steady, dependable, clearer, practical, "looking ahead", "adds another layer", "what comes next", "at its core", and corrective hedges ("should be treated as X rather than Y", "does not establish").
5. No formula structures: "not only... but", reversed contrasts ("Y rather than X", "less X, more Y"), reflexive groups of three, "serves as", trailing "-ing" clauses ("highlighting the strength of..."), paragraphs that each end on a short punchline, fragment pairs ("Fast. Simple."). For substantial drafts, run a prose linter if one is available and fix its flags with surgical edits.
6. Performance figures carry period, basis (gross or net) and currency; targets are labelled as targets.
7. Every `[[TBC]]` is listed in Items for review.
8. The reasoning, useful detail and ending fit the reader. No compulsory anecdote, concession, punchline, recap or question. A short answer stops when it has answered the question. Pattern checks assess writing quality, not human or AI authorship.

Use the full checklist in `references/review.md` for external drafts or when the user asks for review.

## 7. Output

- Draft: the text only. Restyle: the text, then one to three lines on what moved. Neither narrates the routing.
- Edit: the revised text, then a brief change summary when useful. Use three to six bullets for a substantial edit; do not pad a short edit with commentary.
- Any draft containing placeholders, flags or material assumptions ends with **Items for review** listing them.
- External means investors, prospects, consultants, regulators or the public. External drafts are headed "Draft for internal review. Not approved for external distribution." Emails to sponsors, borrowers or advisers do not take the heading. In Edit mode, keep any existing heading and add one only to an external draft.
- Use the host's draft or compose block when it offers one; otherwise plain text, or a fenced block when the user needs to copy it.
- Files: this skill supplies wording and structure. For a document, hand the document skill headings and section text. For a deck, hand the slide skill a storyline table (slide, assertion title, evidence or visual, speaker notes).

## 8. Boundaries

- A user instruction authorises the drafting task and the use of material the user is entitled to share. It is not compliance, legal or investor-relations approval. Never state or imply that a draft is approved, compliant or Compliance-reviewed unless the user supplies who approved it and when; otherwise insert `[[TBC: approval confirmation]]`. Never delay drafting to wait for approval.
- Style influences are listed in `references/sources.md` for reference only. Do not describe output as conforming to ISO, ASD-STE100, SEC or FRC requirements, give a percentage of conformity, or call it any publication's or firm's house style. Translate such requests into the selected rules, and do not cite those names in external documents.
- In ordinary drafting, write nothing back: no facts, investor details, deal information or preferences go into skill files. If the user wants a lasting preference, point them to the host's custom instructions, project instructions or memory. An explicit skill-maintenance request may update reusable writing guidance; keep task facts and source corpora outside the skill.

## Reference files
- [Human judgement](references/human-judgement.md): useful specificity, scoped uncertainty, natural continuity, short answers and restraint across registers.
- [House style](references/house-style.md): numbers, currency, dates, performance labels, punctuation, voice.
- [AI patterns](references/ai-patterns.md): catalogue of AI-writing and boilerplate patterns with fixes.
- [Regulated content](references/regulated-content.md): marketing, performance, ESG, MNPI and approval checks.
- [External context](references/external-context.md): how to read external fact files and connectors.
- [Review](references/review.md): full self-review checklist and independent review protocol.
- [Sources](references/sources.md): influences and source links. Not needed for drafting.