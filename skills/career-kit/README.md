# Career kit

Eight skills for keeping a CV, cover letters and job applications grounded in one private record of what you have actually done. Every claim in every output traces back to that record, the "experience vault".

## The skills

**Per application, in this order:**

| Order | Skill | Reads | Writes |
|---|---|---|---|
| 1 | [jd-analyzer](jd-analyzer/) | The job description | `job-spec.md`, `jd-analysis.md` |
| 2 | [cv-tailor](cv-tailor/) | `jd-analysis.md`, vault, master CV | Working CV, then the final CV and PDF; `notes.md` |
| 3 | [cover-letter-writer](cover-letter-writer/) | `jd-analysis.md`, CV, `notes.md`, vault | `cover_letter.docx`; `notes.md` |
| 4 | [application-tracker](application-tracker/) | `_tracker.md`, `notes.md` | `_tracker.md` |

**On demand:**

| Skill | Purpose |
|---|---|
| [experience-vault](experience-vault/) | Interview you to capture new experience, or find evidence for a claim |
| [cv-version-snapshot](cv-version-snapshot/) | Archive a dated copy of the master CV before or after a material edit |
| [cv-project-curator](cv-project-curator/) | Catalogue the folder, flag problems and propose (not make) moves |
| [public-web-cv](public-web-cv/) | Build a public CV page, `llms.txt` and JSON-LD from items you have marked public, with a safety filter and a checker script |

```
New job:   jd-analyzer -> cv-tailor -> cover-letter-writer -> application-tracker
New work:  experience-vault (capture) -> cv-version-snapshot -> edit master -> public-web-cv
Tidy-up:   cv-project-curator
```

## What makes it different

- **No invented facts.** A claim, number, date, title or skill reaches a CV or letter only if it is in the vault or the master CV. Gaps are shown to you, never filled.
- **Job description first.** The JD is analysed on its own terms, with weighted requirements and quoted evidence, before anything looks at your CV, so the reading is not bent towards what you happen to have done.
- **Weighted scoring.** Vault items are scored against the weighted requirements, and the CV is built from the highest-scoring evidence. Low-scoring items are cut, however impressive.
- **Expected is not realised.** Expected savings and benefits keep their label and are never added to realised outcomes.
- **Private by default.** Vault items carry `[public]` or `[private]` tags; anything untagged follows `publish_default`, which is private unless you change it.
- **Snapshot before editing.** The master CV is archived with a date and label before material changes.
- **A fixed status list.** The tracker uses one vocabulary, so the table stays sortable and honest.
- **A final prose pass.** Drafts get a humanising edit that changes wording only, never facts or qualifiers.
- **A public-safety filter and consistency check.** The public CV excludes contact details, confidential names, job-seeking hints and unlabelled savings, and a script checks that `llms.txt` and the JSON-LD say nothing that `cv.md` does not.

## Set up

1. Copy each skill folder (not this `career-kit` folder itself) into `~/.claude/skills/`, or into `.claude/skills/` inside your career folder. Keep the set together: they hand work to each other by name.
2. Copy `career-kit.config.md` to the root of your career folder and fill it in: your name, folder names, page limit, spelling and publishing default.
3. Create the folder layout below, or run cv-project-curator to propose it.
4. Start the vault with experience-vault in capture mode.

For the prose pass, install the [professional-writing-styles](../professional-writing-styles/) skill from this repository and the kit will use its Edit mode. Without it, the kit applies a shorter built-in rule set.

Word and PDF output needs a document skill or tool that can write `.docx` and export PDF. Without one, the skills write Markdown and say so.

## Folder layout

Default names; change them in the config.

```
<career folder>/
  career-kit.config.md
  00_Master/
    experience-vault.md      the vault: source of truth, private
    master-cv.docx           the master CV, a summary of the vault
    index.md                 catalogue (cv-project-curator)
    web/                     public CV files (public-web-cv); decisions.md stays private
  01_Applications/
    _tracker.md              application log (application-tracker)
    YYYY-MM_company_role/    one folder per application
      job-spec.md, jd-analysis.md, cv_<shorthand>.docx,
      <Your Name> - CV - YYYY-MM.docx (+ .pdf), cover_letter.docx, notes.md
  02_Job_Descriptions_Inbox/ unprocessed job descriptions
  03_Archive/
    CV_versions_by_year/<YYYY>/   master snapshots
    web/YYYY-MM-DD/               previous public CV files
  99_Admin/                  private admin files, e.g. public-web-denylist.txt
```

## Worked example

[`examples/career-kit/`](../../examples/career-kit/) follows a fictional data engineer, Alex Example, through one application to an invented company: a short vault, a job description, and the files the kit produces, with a public CV that passes the checker.

## Privacy

The vault, tracker and application folders are private working files. Do not commit them to a public repository. Only public-web-cv writes anything intended for publication, and it does not publish: you copy the files to your site yourself.
