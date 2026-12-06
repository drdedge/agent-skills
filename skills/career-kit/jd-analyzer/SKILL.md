---
name: jd-analyzer
description: Turns a job description into a structured analysis - weighted requirements with quoted evidence, ATS keywords, seniority and culture signals, red flags, gaps in the JD, tailoring angles and cover-letter hooks - saved as jd-analysis.md in a new application folder. Use whenever the user pastes or points to a job description, job spec or posting, or wants to weigh up a role before tailoring a CV; run it before cv-tailor. Do not use to judge how well the user's CV fits (cv-tailor does that), to write CV or letter text, or for the public web CV.
---

# JD analyzer

Read the job description on its own terms and write down what the employer actually wants, weighted and evidenced, before anyone looks at the user's CV. Keeping the two apart stops the analysis bending towards what the user happens to have done, and lets the user correct a misreading before any tailoring effort is spent.

## Configuration

Read `career-kit.config.md` at the root of the career folder for folder names and spelling. If it is missing, use the defaults in the career kit README and offer to create the file.

## Workflow

### 1. Get the job description

Accept pasted text, a URL (fetch it if a web tool is available), a PDF or Word file, or a file in the inbox folder (default `02_Job_Descriptions_Inbox/`). For "the latest in the inbox", take the most recently modified file unless the user names one.

### 2. Create the application folder

Under the applications folder (default `01_Applications/`), create `YYYY-MM_company_role/`:

- `YYYY-MM`: the current year and month.
- `company` and `role`: lowercase kebab-case, e.g. `2026-11_northwind-analytics_senior-data-engineer`.
- If the employer is listed under "Employers not to name" in the config, or the user says the name is confidential, use a generic descriptor such as `software-company-confidential` and keep the name out of every file in the folder.

Save the JD text as `job-spec.md` with its source (URL, "pasted text" or file name) at the top. Keep an original file alongside as `job-spec.<ext>`. If it came from the inbox, move it (do not copy) so the inbox stays a list of unprocessed items.

### 3. Analyse and write `jd-analysis.md`

Use the template in [references/analysis-template.md](references/analysis-template.md) exactly. It includes the weighting anchors. In the Summary, record whether the role asks for a specific qualification (degree, certification or licence); cv-tailor uses this to decide whether the heading carries the user's post-nominals.

### 4. Hand back

Show the user the one-line "what they actually want", the top must-haves and any open questions. Suggest cv-tailor as the next step.

## Rules

- **Do not look at the user's CV or vault.** Fit is judged later, in cv-tailor.
- **No invention.** If the JD does not state team size, salary or reporting line, write "not stated".
- **Quote evidence.** Every must-have cites the part of the JD it comes from, so the analysis can be checked.
- **Be candid.** If the JD is vague, inflated or full of red flags, say so. An accurate read is more useful than a generous one.
- **Keep the original.** `job-spec.md` is always saved alongside the analysis.
- Write in the spelling variant set in the config (default British English).
