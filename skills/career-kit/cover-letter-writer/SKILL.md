---
name: cover-letter-writer
description: Writes a one-page cover letter for a specific application that stays consistent with jd-analysis.md and the tailored CV, addresses the flagged gaps honestly, says something specific about the employer, and uses only facts from the experience vault or master CV, then saves cover_letter.docx and updates notes.md. Use when the user asks for a cover letter, covering letter or letter of application, normally after cv-tailor. Do not use for the CV itself (cv-tailor), for recruiter emails that are not applications, or for anything public (public-web-cv).
---

# Cover letter writer

The letter is where the application has a voice: the place to address a gap directly, say why this employer, and show the candidate can write. A generic letter does harm. A specific one helps.

## Configuration

Read `career-kit.config.md` at the root of the career folder for `name`, `post_nominals`, folders, `vault_file`, `cover_letter_words`, `spelling`, `letter_conventions`, the standing preferences and employers not to name.

## Inputs

Use when present: `jd-analysis.md`, the working or final CV, and `notes.md` from the application folder; the vault (or experience-vault in query mode, applying its precedence rules). Old letters, if the user keeps any, are for tone only: never reuse their facts without checking the vault.

Minimum: a job description and either a CV or the vault.

## Workflow

### 1. Gather

Note the hook candidates from the JD analysis, the gaps listed in `notes.md` and the angles the CV took. The letter must agree with the CV. Use any context the user adds: a referral, recent company news, the hiring manager's name, their real reason for applying.

### 2. Structure

Four paragraphs, about 250 to 300 words; up to `cover_letter_words` (default 350, or 400 for senior roles). Never more than one page.

| Paragraph | Purpose |
|---|---|
| Hook | A specific opening: a hook candidate, a real connection point, or one capability with proof. Never "I am writing to apply". |
| Proof | The one or two strongest pieces of evidence for the top must-haves, narrated rather than listed, with numbers and their qualifiers. Not a CV recap. |
| Why this employer | Something only this employer has: a product, a strategy, a published decision. Not "your innovative culture". |
| Close | Fit in a sentence, one gap addressed with confidence if needed, availability to talk. |

A gap, addressed plainly: "The role asks for X. My experience is in Y, where I have <supplied, comparable example>; I would welcome the chance to discuss how it transfers."

### 3. Conventions

With `letter_conventions: uk` (default): "Dear Ms Patel" when the name is known, otherwise the named recruiter, otherwise "Dear Hiring Manager" (avoid "Dear Sir/Madam"); "Yours sincerely" after a name, "Kind regards" for informal applications; dates as "23 May 2026". With `us`: "Dear Ms. Patel", "Sincerely", "May 23, 2026". For a posted or PDF letter include address blocks; for an online application, skip them.

### 4. Prose pass

Apply the same prose pass as the cv-tailor skill (professional-writing-styles Edit mode if installed, plus cv-tailor's rules and cliché list). Also cut empty enthusiasm ("thrilled to discover this perfect opportunity") and anything that could sit unchanged in any other letter.

### 5. Checks

Report each as pass, fixed or needs the user:

- Consistent with the CV: same name heading, titles, dates and figures.
- The config's standing preferences, where they apply to prose.
- One page, within the word limit.
- Employers not to name stay unnamed, in text and document properties.

### 6. Save

Match the CV's letterhead (name, contact details, font) so the application reads as one package. Save `cover_letter.docx` in the application folder; edit it in place on revision. Export `cover_letter.pdf` if asked, or `cover_letter_email.md` for an email version. Without a Word tool, write `cover_letter.md` and say so.

### 7. Update notes

Append to `notes.md`: date, hook used, gaps addressed, the "why this employer" angle, word count, check results, file name, status.

## Hard rules

- **No invention.** Every fact and number comes from the vault or master CV.
- **No CV recap.** The letter adds context the CV cannot.
- **One specific thing about the employer**, or the letter is not finished.
- **Calm tone.** "I am interested in X because Y" is fine; superlatives are not.
