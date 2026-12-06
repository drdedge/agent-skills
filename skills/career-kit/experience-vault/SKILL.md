---
name: experience-vault
description: Maintains the experience vault, the private Markdown record of everything the user has done that every CV, letter and public profile must trace back to. Capture mode interviews the user and appends a dated session block, asking whether each item may be public; query mode finds evidence across sections and sessions and returns the latest version of each fact with its publishability. Use when the user wants to record new work, says "add to the vault" or "interview me about", or when cv-tailor, cover-letter-writer or public-web-cv need evidence. Do not use to write CV or letter prose, to build the public CV, or to edit the master CV.
---

# Experience vault

The vault is the source of truth. If something is not in the vault or the master CV, it cannot go on a CV, a cover letter or the public site. It is not a CV: it is raw, specific and allowed to be messy. Polished wording happens later.

## Configuration

Read `career-kit.config.md` at the root of the career folder for `vault_file` (default `00_Master/experience-vault.md`), `publish_default` (default `private`), `spelling` and, for the publish prompt, `public_site.url`.

The vault's structure, precedence rules and publishability markers are in [references/vault-schema.md](references/vault-schema.md). Read it before capturing or querying.

## Modes

- **Capture:** the user wants to add material. Interview and append a session block.
- **Query:** the user or another skill wants evidence. Search and return blocks.

If the request is ambiguous, query and offer to capture.

## Capture

1. **Read the vault**, at least the headings and the two latest sessions, so you do not ask about things already captured. If the file is missing, offer to create it from the skeleton in the schema; never overwrite an existing file.
2. **Agree the focus:** one role, one project, a period or a theme.
3. **Interview one topic at a time**, using the question banks below. Push for specifics.
4. **Ask the publish question for each new item** before writing it: "May this appear on your public profile? public / private / decide later." Tag `[public]` only on a clear yes. "Decide later" or no answer means the configured default (private unless changed). Do not ask for items in the never-public sections.
5. **Append a session block** at the end of the file using the template in the schema. Split each role or project into factual parts (Overview, Impact) and a wording part (CV wording). Label every saving or benefit as expected or realised, with its basis.
6. **Record corrections as new facts.** Write a correction in the new session (for example `### Clarification YYYY-MM-DD`); do not edit earlier text. Precedence makes the later entry win.
7. **List what is still open** under `### Open questions (YYYY-MM-DD)`.

### Interview principles

- Specific over polished: team size, users, budget, dates, delivery stage, measured outcome.
- Expected or realised? For every saving or benefit: on what basis, and who estimated it?
- Delivery stage: prototype, in testing, or deployed to how many users?
- First-time reader: "For someone who has never seen it: what is it, who uses it, what problem does it solve?"
- Ask whether a project name is an internal codename or confidential, and note it.
- The messy parts make good interview stories: failures and half-finished work count.

### Question banks

**Role:** title, organisation, dates, location, reporting line; scope and headcount; the day-to-day in two or three sentences; top projects; people managed or mentored; feedback received; why joined and why left; skills developed; what went wrong.

**Project:** name and whether it is confidential; dates, sponsor, scope; the problem; the user's own part (not the team's); decisions made; tools and methods; outcome with numbers and delivery stage; expected against realised benefit; lessons; links.

### Good capture against bad

Bad: "Led the data work. Lots of impact. Strong adoption."

Good:
> **Overview**: Rebuilt the nightly sales pipeline as incremental dbt models on the existing warehouse, with one other engineer, March to June 2025. Internal name "Tidewater", confidential.
> **Impact / deliverable**: Live since June 2025 for the 40-person finance team. Nightly run time fell from about 6 hours to 50 minutes (realised, measured from scheduler logs). Expected warehouse cost saving of about 20% a year, estimated from the first three months' bills; not yet confirmed.
> **CV wording**: Rebuilt the nightly sales pipeline so finance has figures by 7am instead of midday.
> Publish: private (internal name and cost figures).

## Query

1. Read the vault.
2. Match by keyword and heading across the numbered sections and every session block. Treat `-` and `—` in headings alike.
3. Return the whole enclosing block for each match, not the single line.
4. Resolve precedence (schema): return the latest version first and mark earlier ones superseded; note any unresolved open question.
5. Report publishability: `public`, `private` or `never public`.
6. Rank: latest session first, then strength of match, then roles and projects ahead of narrative.

Callers may ask for **public only** (public-web-cv does). Then return only items tagged `[public]`, plus a separate list of untagged candidates for the user to decide on.

Output:

```markdown
## Vault matches for "<query>"

### Match 1: Session YYYY-MM-DD / Project - <name>   (publish: private)
<block>
_Supersedes: section 5, Project - <name> (older figures)._

---
_N matches. Latest session: YYYY-MM-DD. Unresolved open questions touching this query: <list or none>._
```

When another skill calls, return full blocks without summarising; the caller selects.

## Rules

- **Append only.** Never edit or delete existing text; the user may edit the file directly themselves.
- **Date every session.**
- **Never invent.** If an answer is vague, ask a sharper question.
- **Private by default.** Untagged items follow `publish_default`; never-public sections stay private whatever their tags say.
- **Keep the vault private.** Copy content only into application outputs (the relevant subset) or, for public items, into public-web-cv after its safety filter.
