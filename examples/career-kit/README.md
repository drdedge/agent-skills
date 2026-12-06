# Career kit example: Alex Example

A fictional data engineer, Alex Example, applies to an invented company, Northwind Analytics. Every person, employer, university, address and figure here is made up; the company names are well-known placeholder names, and all web addresses use reserved `example` domains.

`career-folder/` shows the folder after one application and one public-CV run.

| File | Written by | What to look at |
|---|---|---|
| `career-kit.config.md` | the user | Name, file naming, page limit, spelling, publishing default, site values |
| `00_Master/experience-vault.md` | experience-vault | Numbered sections, `[public]` tags, a confidential codename, a later session with an expected (not realised) saving, a clarification and an unresolved open question |
| `01_Applications/2026-11_northwind-analytics_senior-data-engineer/job-spec.md` | jd-analyzer | The job description, moved out of the inbox |
| `.../jd-analysis.md` | jd-analyzer | Weighted must-haves with quoted evidence, written without looking at the vault |
| `.../notes.md` | cv-tailor, cover-letter-writer, application-tracker | Angles, gaps not filled, preference checks, status updates |
| `01_Applications/_tracker.md` | application-tracker | One row, fixed status vocabulary |
| `00_Master/web/` | public-web-cv | `cv.md`, `llms.txt`, `person.jsonld` and the private `decisions.md` |
| `99_Admin/public-web-denylist.txt` | public-web-cv | The confidential codename the checker scans for |

## Files the kit would also produce, in outline

The Word and PDF files are not included. In this run they would be:

- `00_Master/master-cv.docx`: the two-page master CV, a summary of the vault.
- `cv_senior_data_engineer.docx` in the application folder: the working copy. It leads with the sales-pipeline rebuild (described without its codename), puts the 180 CI data tests second, and labels the warehouse saving "expected". The streaming prototype is not used, because the vault lists it as an open question.
- `Alex Example - CV - 2026-11.docx` and `.pdf`: the final CV as sent, with the role in the document properties rather than the file name.
- `cover_letter.docx`: about 310 words, opening on "figures by 7am", and addressing the data-contracts gap without claiming streaming experience.
- `03_Archive/CV_versions_by_year/2026/master-cv_2026-11-02_post-promotion.docx`: a snapshot from cv-version-snapshot.

## Points the example demonstrates

- **Nothing invented.** Every CV claim in `notes.md` maps to a vault location. The Kafka prototype stays out because its open question was never answered.
- **Expected is not realised.** The 20% warehouse saving appears on the application CV as "expected" and is left off the public CV entirely, because it is private.
- **Private by default.** Sections 1, 12, 14 and 15 (contact details, referee, preferences, job search) never reach the public files, and neither does the untagged training course.
- **Public files are consistent.** Everything in `llms.txt` and `person.jsonld` also appears in `cv.md`.

## Run the checker

From the repository root:

```bash
python3 skills/career-kit/public-web-cv/scripts/check_web_cv.py \
    examples/career-kit/career-folder/00_Master/web \
    --site https://alex.example.com \
    --profile https://profiles.example.com/alex-example \
    --profile https://code.example.org/alex-example \
    --project-prefix "https://alex.example.com/#projects/" \
    --deny-file examples/career-kit/career-folder/99_Admin/public-web-denylist.txt
```

Expected output: `OK`. Add the codename "Tidewater" or an email address to `cv.md` and run it again to see the errors.
