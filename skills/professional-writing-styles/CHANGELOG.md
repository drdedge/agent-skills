# Changelog

Bump `metadata.version` in SKILL.md and `version` in MANIFEST.json on every
change. Semver. Sections: Added, Changed, Fixed, Removed, Security, Migration.

## [2.2.0] - 2026-12-06

Public release: removed internal references.

### Changed
- Licence changed to MIT.
- Employer-specific references, internal tool and team names, template IDs
  and local file paths removed or generalised. "The firm" now
  reads "your firm" where it meant the writer's organisation.
- Worked examples and evals that could resemble real material replaced with
  clearly fictional names and figures.
- Links to skills outside this repository removed or marked "if installed".
- The LinkedIn study notes no longer name the source writers or describe
  the saved archive.

### Removed
- Internal governance metadata (risk tier, support channel, signature and
  checksum placeholders) from SKILL.md and MANIFEST.json.
- `agents/openai.yaml` and `assets/icon.svg`, which only served another
  vendor's agent runtime.
- Notes from an internal style comparison.

## [2.1.0] - 2026-10-06

### Added
- Positive craft guidance in `references/human-judgement.md`: meaningful detail,
  mechanisms, local uncertainty, genuine changes of view and useful stopping points.
- Short-answer guidance and calibration across professional registers.
- Routing to the companion `linkedin-feed-writing` skill and sourced study notes
  based on a saved archive of public LinkedIn posts.
- Regression cases for attribution, proportionate answers and evidence limits.

### Changed
- Review and AI-pattern guidance assess writing quality, not authorship.
- Rhythm follows meaning; removed mechanical equal-length sentence checks.
- Thought leadership uses only material alternatives and qualifications rather
  than requiring a counterargument in every piece.
- Edit summaries are proportionate to the work. No compulsory anecdote,
  concession, slogan, recap or question.
- Clarified that realised/unrealised status describes applicable historical
  results; targets retain their target label and existing substantiation checks.
- Explicit skill maintenance may update reusable guidance; ordinary drafting
  still keeps task facts and preferences outside skill files.

### Preserved
- Existing evidence, confidentiality, public-content and regulatory checks.
- British English default, punctuation conventions, document profiles and
  protection of material qualifications, defined terms and legal effect.

## [2.0.0] - 2026-10-02

### Added
- Humanizer merged in: Edit mode, `references/ai-patterns.md` (pattern
  catalogue and phrase list), hard rules and final pass in SKILL.md.
- `references/house-style.md`: numbers, currency, spreads, multiples, dates,
  performance labels, defined terms, tables, punctuation.
- `references/regulated-content.md`: performance (gross with net, extracted,
  hypothetical), balance, forward-looking, ESG, AI claims, MNPI and
  confidentiality, disclosures, approval language, Items for review.
- `references/external-context.md`: how to read external fact files and
  connectors, use rules by status and classification, recommended fact-record
  format.
- `references/portfolio-monitoring.md` profile; email and message route in
  `plain-and-procedural.md`.
- Per-profile checklists and fictional before/after examples.
- Modes (Draft, Restyle, Edit, Review); `[[TBC: ...]]` placeholder token;
  "Draft for internal review" heading for external drafts.
- MANIFEST.json, CHANGELOG.md, evals/ (trigger, task, regression).
- Hard rules, facts-and-evidence rules and regulated-content checks sit
  outside the precedence order; conflicts are drafted compliantly and listed
  in Items for review.
- Named-style mapping, mixed-request rule and investor/monitoring tie-break.
- Register table for Edit mode (from humanizer's tone calibration).

### Changed
- Description narrowed with "Use when" and "Do not use" clauses and explicit
  boundaries with RFP evidence assembly and templated internal comms.
- 19 references consolidated into 8 self-contained profiles: one profile read
  per task instead of 5 to 14 files.
- Precedence: the profile now sets structure and format; house style governs
  sentences. Numbered lists and tables outrank the prose preference where the
  medium needs them.
- Firm voice defaults to "we" for LP letters, DDQs, IC papers and monitoring.
- Spelling: match the template or recipient, otherwise British English; one
  variant per document.
- Approval wording: a user instruction authorises drafting, not compliance
  approval.
- Profiles renamed neutrally; influences moved to `references/sources.md`.
- Humanizer rules reconciled: qualifications, conditions, disclosures and
  defined terms are exempt from cutting; finance examples no longer invent
  figures or promise recoveries; British spellings in replacements.

### Fixed
- Step order: purpose is chosen before any profile-specific file is read.
- Unlinked and circular supporting references removed.
- Leftovers from the authoring session removed.
- En dashes removed from the skill's own text.

### Removed
- `firm-facts/` and `preferences/` (15 empty scaffold files). Facts and
  preferences now live outside the skill.
- `references/asd-ste100.md` (no usable rules; merged into
  plain-and-procedural).

### Security
- The skill is read-only: it no longer instructs the agent to create or edit
  firm-fact, investor or preference files.

### Migration
- Retire the standalone `humanizer` skill to avoid double triggering.
- Move any firm facts into external fact files using the format in
  `references/external-context.md`.

## [1.0.0] - 2026-10-02
- Initial version: purpose-to-style router, 19 references, scoped preference
  files and a firm-facts scaffold.
