---
name: public-web-cv
description: Generates a public CV for a personal website - cv.md, llms.txt, person.jsonld and a private decisions.md - from experience-vault items marked public and the master CV, applying a strict safety filter (no contact details, confidential names or figures, or job-seeking hints), archiving the previous version first and running a consistency checker. Use when the user asks to create or refresh their website CV, llms.txt or public profile files. Do not use for job applications (cv-tailor, cover-letter-writer), for editing the master CV, or with anything from the applications folder or tracker. It prepares files; it never publishes them.
---

# Public web CV

Build the always-on public version of the CV. There is no target employer, so a fixed audience brief replaces the job description, and safety matters more than persuasion: everything written here is public and will be read by search engines and AI agents.

## Configuration

Read `career-kit.config.md` at the root of the career folder for `name`, `post_nominals`, folders, `vault_file`, `master_cv`, `spelling`, `publish_default`, employers not to name, and the `public_site` block (`url`, `cv_url`, `project_link_prefix`, `profiles`). If `public_site.url` is empty, ask for the site address or produce `cv.md` only.

## Inputs

**Use:**
- Vault items tagged `[public]` (directly or by section default), plus items the user confirms in this run.
- The master CV, for titles, dates, education and structure only. It is an application document; everything still passes the filter.
- The audience brief in [references/output-formats.md](references/output-formats.md).
- The config's "Employers not to name" list, only to exclude those names.

**Never read:** the applications folder (including `_tracker.md`), the inbox, the vault's never-public sections, or old cover letters. They hold job-search material.

## Workflow

### 1. Preflight
Confirm the vault and master exist. Note the latest vault session date; take facts from it first.

### 2. Collect public items
Run experience-vault in query mode, public only, or apply the vault schema's marker rules yourself. You get tagged-public items and untagged candidates suited to the audience brief (education, skills, talks, side projects, role headlines). Ask about the candidates **in one batch**, grouped by section: "These items are not tagged public. Which may go on the site? Default: keep private." Record the answers as a dated `## Session: YYYY-MM-DD - Public web CV review` block in the vault, one line per item. Append only.

### 3. Ask the run decisions, together
- **worksFor:** may the current employer appear in `person.jsonld`? No by default.
- **Contact:** is there a public email alias? Otherwise "Contact: via <first profile>".
- **Voice:** first or third person (default third), used in every file.
- **Project links:** a site link (`project_link_prefix` + id) or repository URL for each selected project. Never invent one; drop the link if there is none.

### 4. Build the deny list
From the vault and config, list every confidential term: client, customer, fund, deal and portfolio-company names; internal codenames and system names; employers not to name. Write them one per line to `<admin>/public-web-denylist.txt` (private; created if missing, extended on later runs; never copied to the site). Show the user the count and ask whether to add anything.

### 5. Draft `cv.md`
Follow the template in the output-formats reference. Apply the safety filter and the differences from an application CV (both below) as you write.

### 6. Prose pass
Apply the same prose pass as the cv-tailor skill. It must keep every "expected" label and qualifier.

### 7. Derive `llms.txt` and `person.jsonld` from `cv.md`
Write both from the finished `cv.md` only, never from the vault, so neither can contain a fact `cv.md` lacks.

### 8. Archive, then write
If `<master>/web/` already holds files, read `Last updated:` from the old `cv.md` (or use its modified date), copy every file to `<archive>/web/<that date>/` (adding `-a`, `-b` if the folder exists), confirm the copy, then overwrite. Write `cv.md`, `llms.txt`, `person.jsonld` and `decisions.md`, with `Last updated:` set to today.

### 9. Check
Run the read-only checker, passing the site values from the config:

```bash
python3 scripts/check_web_cv.py <master>/web \
    --site <public_site.url> \
    --profile <profile URL> --profile <profile URL> \
    --project-prefix <public_site.project_link_prefix> \
    --deny-file <admin>/public-web-denylist.txt \
    [--allow-email <alias>]
```

The script path is relative to this skill's folder. It checks structure, the llms.txt format, that every link, name, title, number and date in `llms.txt` and `person.jsonld` appears in `cv.md`, and scans for contact details, job-seeking phrases, deny-listed terms and unlabelled savings. Fix every error and re-run. Then review by hand what the script cannot:

- Every sentence in the llms.txt summary is supported by `cv.md`.
- Titles and dates match the master and the latest vault session exactly.
- Current-employer bullets carry no internal system names or confidential figures.
- Nothing hints at job-seeking or availability.

Record the outcome in `decisions.md`.

### 10. Hand over
Tell the user how to publish; do not do it yourself. Typically: copy `cv.md` and `llms.txt` to the site's public root; paste `person.jsonld` into the home page inside `<script type="application/ld+json">`; never publish `decisions.md`; deploy the site as usual.

## Safety filter (always applied)

Excluded whatever the vault tags say. Log each exclusion or softening in `decisions.md` by vault location and a generic label, never by the confidential name.

- **Contact:** no phone number, home address or personal email.
- **Personal and employment terms:** no salary, notice period, visa or right-to-work status, referees or date of birth.
- **Confidential names:** no client, customer, fund, deal or portfolio-company names and no internal codenames, from any role. Describe the work generically ("a European logistics company", "an internal reporting tool").
- **Employers not to name:** never named.
- **No job-search content:** nothing from the applications folder; no "open to", "looking for", "available", applications, recruiters, interviews or offers.
- **Current employer:** generic bullets; no internal system names; no confidential figures (costs, savings, user counts) unless that specific figure is tagged `[public]`.
- **Expected against realised:** an expected saving says "expected" in the same bullet and is never presented as achieved. Unresolved or conditional figures are left out.
- **Unresolved items** (open questions or discrepancies without a later answer) are left out.

## Differences from an application CV

| | Application CV (cv-tailor) | Public web CV |
|---|---|---|
| Length | `page_limit` | One scrollable page, still selective |
| Wording | Mirrors JD keywords | No keyword mirroring |
| Tone | Persuasive, tailored | Neutral and plain, one voice |
| Projects | Selected for the JD | The range of work, linked where possible |
| Readers | One employer | Recruiters, peers and AI agents |
| Sources | Vault and master | Public items only, after the filter |

The standing preferences still apply: positive promotion wording, first-time-reader project descriptions, qualifiers next to claims, expected kept apart from realised.

## Rules

- **No invention.** Every fact traces to a public or confirmed vault item or the master.
- **Private by default.** When unsure, leave it out and ask.
- **`cv.md` is the single source** for `llms.txt` and `person.jsonld`.
- **Archive before overwrite.**
- **Do not publish.** The user copies and deploys the files.
