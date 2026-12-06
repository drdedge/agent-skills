---
name: road-defect-analysis
description: Runs a road-defect survey over a folder of dashcam or phone photos - lists the frames, has each one assessed for potholes and surface damage, groups repeat sightings of the same defect, and produces a ranked shortlist with draft FixMyStreet reports for a person to review. Use when you have a folder of road images (optionally with GPS) and want a reviewed shortlist of defects worth reporting, or when the user hand-picks some frames to check. Do not use for a single image (use road-frame-analysis), for raw video (extract frames first), or to submit reports - this skill never submits anything.
---

# Road defect analysis

Turn a folder of road photos into a short, de-duplicated list of defects with draft reports that a person checks before anything is sent.

Deterministic scripts do the listing, grouping, counting and report assembly. The model is used only where looking is needed: judging each frame (road-frame-analysis) and deciding whether neighbouring flagged frames show one defect or several (road-defect-consolidation). Both skills must be installed alongside this one.

Script paths below are relative to this skill's folder. The survey folder is relative to the user's working directory.

## Survey folder

```
<survey>/
  frames/     input images (.jpg, .jpeg, .png), named so they sort in capture order
  gps.csv     optional: filename,latitude,longitude
  analysis/   written by this workflow
  output/     report.json and report.md
```

If there is no `gps.csv`, GPS is read from photo EXIF when Pillow is installed. Frames without a location are still assessed; their drafts just ask for the location to be added by hand. File formats are in [references/data-formats.md](references/data-formats.md).

## Workflow

### 1. List the frames

```bash
python3 scripts/prepare_manifest.py --survey <survey>
```

For a hand-picked set, add `--only <file1> <file2> ...`. To re-assess frames that already have findings, add `--force`.

Show the user the counts and ask: **"Assess N frames?"** Wait for a yes. This is the step that costs time and money.

### 2. Assess each frame

For every entry in `analysis/manifest.json` with `"status": "to_analyse"`, run the road-frame-analysis skill with:

- `image_path`: `<survey>/<image_path>`
- `output_path`: `<survey>/<finding_path>`

Where the tool supports subagents, run one subagent per frame in parallel batches of about ten, each told: *"Use the road-frame-analysis skill on `<image_path>` and write the finding to `<output_path>`. Reply with its one-line summary."* A smaller, faster model is usually adequate here. If subagents cannot load skills, include the text of road-frame-analysis's `SKILL.md` and its references in the brief.

After each batch, log each frame's summary line and running totals (reportable, not reportable, errors). A failed frame is logged and skipped; do not retry indefinitely.

### 3. Group repeat sightings

```bash
python3 scripts/group_frames.py --survey <survey>
```

Neighbouring flagged frames are grouped by sequence and distance. Options: `--gap` (default 2) and `--split-distance` in metres (default 100). If there are no multi-frame groups, go to step 5.

### 4. Consolidate multi-frame groups

For each group in `analysis/groups.json` with `"type": "multi_frame"`, run the road-defect-consolidation skill with:

- the group's image paths (prefix each `image_path` with `<survey>/`);
- the group's `brief_data` as the placeholder values;
- `output_path`: `<survey>/<consolidated_path>`;
- the group's filenames for `--frames` validation.

Groups are independent, so they can run in parallel.

### 5. Build the shortlist and drafts

```bash
python3 scripts/build_report.py --survey <survey>
```

This writes `output/report.json` and `output/report.md`. A multi-frame group without a valid consolidated result still appears, marked "Not consolidated", so nothing is lost silently.

### 6. Hand over for review

Summarise for the user: frames assessed, frames flagged, issues by severity, any errors or unconsolidated groups, and the path to `report.md`. Say plainly that **nothing has been submitted** and that each draft needs its photo, location and wording checked before it is reported through FixMyStreet.

## Guardrails

- Never submit, post or email a report. Prepare drafts only.
- Ask before the per-frame assessment step, and say how many frames it covers.
- Do not edit findings by hand to change counts. If a finding is wrong, re-run road-frame-analysis on that frame.
- Do not add council names, addresses or people to drafts unless the user supplies them.
- Photos may show people and number plates. Remind the user to check attachments before sharing them.

## Files

- `scripts/prepare_manifest.py`: list frames, attach GPS, mark what needs assessing.
- `scripts/group_frames.py`: group consecutive flagged frames and pre-fill the consolidation brief.
- `scripts/build_report.py`: rank issues and write the shortlist and draft reports.
- `scripts/survey.py`: shared helpers imported by the three scripts.
- `references/data-formats.md`: the JSON files the workflow reads and writes.

All scripts need Python 3.9+ and the standard library. Pillow is optional, for EXIF GPS. Each script has `--help`.
