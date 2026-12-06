---
name: cv-tailor
description: Builds a tailored CV for one application by scoring experience-vault items against the weighted requirements in jd-analysis.md, selecting and reframing the best evidence, flagging gaps instead of filling them, running a prose pass and the user's standing-preference checks, then writing a working copy and, on approval, the final CV and PDF. Use when the user asks to tailor a CV, make a CV for an application, or continue after jd-analyzer. Do not use before a JD analysis exists (run jd-analyzer first), for editing the master CV, for the public web CV (public-web-cv), or to add experience (experience-vault).
---

# CV tailor

Select and reframe real experience for one job. The rule that shapes everything else: **nothing goes on the CV that is not in the vault or the master CV.** Tailoring is choosing and cutting, not adding.

## Configuration

Read `career-kit.config.md` at the root of the career folder: `name`, `post_nominals` and `post_nominals_rule`, folder names, `vault_file`, `master_cv`, `final_cv_name`, `page_limit`, `spelling`, the standing preferences and the employers not to name. If it is missing, stop and offer to create it from the career kit template; the file names depend on it.

## Prerequisites

- The vault (`vault_file`). If it is thin, suggest experience-vault in capture mode.
- The master CV (`master_cv`), for content and formatting.
- `jd-analysis.md` in the application folder. Without it, stop: tailoring without an analysis is just rewriting.

## Workflow

### 1. Load inputs

Read `jd-analysis.md` and the master CV. For the vault, either read it whole or run experience-vault in query mode with the must-haves as queries (better for a large vault). Follow the experience-vault skill's precedence rules:

- Later session blocks beat earlier ones, and any session beats the numbered sections, on the same fact.
- A metric register is the authority for numbers and delivery stages; keep its labels (expected, conditional, unconfirmed, excluded).
- Take claims and numbers from the factual parts (Overview, Impact); take only wording from the CV-wording part.
- Anything under Discrepancies or Open questions with no later answer is unresolved: surface it, do not use it.

### 2. Score

Score each substantive vault item (role responsibility, project, achievement) from 0 to 10 against the weighted requirements: a direct match to a must-have weighted 8 or more scores high; a nice-to-have or partial match scores medium; no match scores low. Use the ATS keywords as a secondary signal. Keep the ranked list as working notes. With subagents available, this pass can be delegated, since it reads the whole vault.

### 3. Find gaps

List every must-have weighted 7 or more with no strong evidence. Do not fill gaps. They go to the user, to the cover letter, or back to the vault if the user has unrecorded experience.

### 4. Select and structure

- **Order:** follow the master CV unless the analysis gives a clear reason to move a section.
- **Summary:** rewrite from scratch in three or four sentences, aimed at "what they actually want", proved by the one or two highest-scoring items.
- **Experience:** per role, keep the highest-scoring bullets and lead with the most relevant. Cut low scorers even if impressive.
- **Bullets:** plain action verbs, one or two lines, real numbers only, JD vocabulary only where it truly overlaps. Past tense for past roles, present for the current one.
- **Skills:** the ones that match the must-haves and keywords; an overstuffed list signals weakness.
- **Heading:** add `post_nominals` according to `post_nominals_rule` (`when-relevant` means only if the analysis says the role asks for that qualification).

### 5. Show gaps and angles before writing

```
Gaps (not filled):
- Must-have "<requirement>" (weight 9): vault shows <what it shows>. Address in the cover letter?

Unresolved vault items touching this role (not used):
- <item> (open since <date>)

Heading: "<name><post-nominals or nothing>" because <reason>

Angles taken:
- <angle>

Proceeding to write the working copy unless you want changes.
```

Wait if anything is contentious.

### 6. Prose pass

If the professional-writing-styles skill is installed, run its Edit mode on the CV text. Otherwise apply these rules yourself. Either way:

- Change wording only. Keep every fact, name, date, title, number and qualifier ("in testing", "pilot", "deployed to N users", "expected", "estimated", "not yet realised"). Compare before and after and restore anything lost.
- Plain verbs (built, led, ran, wrote, cut, replaced) instead of spearheaded, leveraged, orchestrated, utilised, facilitated.
- Cut filler: helped to, worked on, involved in, responsible for, various, a range of, in order to.
- Cut CV clichés: passionate, results-driven, detail-oriented, self-starter, team player, proven track record, unique combination of, dynamic, innovative (as self-description), cutting-edge, world-class, best-in-class, game-changing, synergy, thought leader, move the needle.
- Break up reflexive groups of three; vary sentence length; avoid runs of bullets opening with the same verb.
- Use the configured spelling variant.

### 7. Standing-preference checks

Check every item in the config's "Standing preferences" list, plus the page limit, and report each as pass, fixed or needs the user. Over the page limit: cut the lowest-scoring bullets; do not shrink fonts or margins. Never longer than the master unless the user asked for a longer version.

### 8. Write the working copy

Start from a copy of the master CV and match its formatting exactly. Save as `<applications>/<app-folder>/cv_<shorthand>.docx` (e.g. `cv_senior_data_engineer.docx`). Revise it in place on later rounds; do not create `_v2` copies. If no Word tool is available, write `cv_<shorthand>.md` and say so.

### 9. Final version, on approval

When the user says it is ready to send:

1. Save a copy named by `final_cv_name` with the month it is sent. If one already exists for that month in any application folder, append ` v2`, ` v3`.
2. Export a PDF with the same base name.
3. Set the document properties (title, author, subject, keywords) so the role context travels with the file. For an employer not to be named, use the generic descriptor everywhere.

### 10. Record the summary

Append to `notes.md` in the application folder: date, angles taken, three to six changes from the master, gaps for the cover letter, standing-preference results, vault items used, high-scoring items cut for space, file names, status.

## Hard rules

- **No invention.** Every claim, metric, project, employer, date and skill traces to the vault or the master CV.
- **No embellishment.** "Led a team" does not become "led a team of 12" unless the vault says 12.
- **No skills inferred from job titles.**
- **No softened dates.** Do not hide gaps or blur promotion timing.
- **Expected is not realised.** Never merge an expected saving into a realised one or describe it in the past tense.
- **Unresolved items are flagged, not used.**
- **Employers not to name stay unnamed** in file names, folder names, text and metadata.
- **Keep the backbone.** Do not drop a structurally important role or qualification for the sake of relevance; a CV that looks as if the person only ever did one thing is over-tailored.
