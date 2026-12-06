---
name: cv-version-snapshot
description: Archives a dated, labelled copy of the master CV into a year folder (for example 03_Archive/CV_versions_by_year/2026/master-cv_2026-11-02_post-promotion.docx) and records it in the project index, so earlier versions are never lost. Use before a material edit to the master CV, after one, or when the user asks to snapshot, version or save a copy of their CV. Do not use for tailored application CVs (they live in their application folders), for the public web CV files (public-web-cv archives those itself), or for trivial typo fixes.
---

# CV version snapshot

A small utility: copy the master CV into a dated archive before it changes, so the history of how the CV evolved survives.

## Configuration

Read `career-kit.config.md` at the root of the career folder for `master_cv`, `snapshot_name` (default `master-cv_YYYY-MM-DD_<label>.docx`) and the master and archive folders.

## When to snapshot

- Before a significant edit: a new role, a restructure, a promotion. Capture the "before".
- After a material edit, if no snapshot exists since.
- More than three months since the last snapshot.
- When asked.

Not for typo fixes or formatting tweaks, and not for tailored CVs.

## Workflow

1. **Check the state.** Confirm the master exists. List snapshots in `<archive>/CV_versions_by_year/<year>/`. If the newest snapshot looks identical to the master (same size, modified within a day), say so and ask whether to continue.
2. **Name it.** Use `snapshot_name` with today's date and a short label. **Ask the user for the label** (for example `before-restructure`, `post-promotion`); they know what changed. Destination: `<archive>/CV_versions_by_year/<YYYY>/`, created if needed. Leave any legacy folders as they are.
3. **Copy, never move.** Plain copy of the master to the destination. If the name is taken, append `-a`, `-b` before the extension. If the folder is a git repository, `git add` the snapshot.
4. **Update the index** (`<master>/index.md`). If it does not exist, create it with:

   ```markdown
   # CV project index

   _Created YYYY-MM-DD. Run cv-project-curator to complete it._

   ## CV time series
   | Date | File | Notes |
   |---|---|---|
   ```

   Add a row: date, path, one line on what this version is.
5. **Confirm** the path and offer to add a note to `<archive>/CV_versions_by_year/_changelog.md` (created with a `# CV version changelog` heading if missing):

   ```markdown
   ## master-cv_2026-11-02_post-promotion.docx
   Added the new title and remit; cut two older bullets, which remain in the vault.
   ```

## Rules

- Never overwrite a snapshot.
- Never modify the master; this skill only reads it.
- Always ask for the label.
- Do not proliferate: if the last snapshot is from yesterday, ask whether another is needed.
