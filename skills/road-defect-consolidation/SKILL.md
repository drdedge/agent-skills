---
name: road-defect-consolidation
description: Reviews a short run of consecutive dashcam frames that were each flagged for road defects and decides whether they show one continuous issue or several distinct ones, then writes a validated consolidated JSON with representative frames and an overall severity. Use when two or more sequential frames already have per-frame findings (from road-frame-analysis) and you need to avoid reporting the same pothole several times. Do not use on unflagged frames, on a single frame (its finding stands as it is), for working out which frames belong together (the road-defect-analysis scripts do that deterministically), or for drafting or submitting reports.
---

# Road defect consolidation

Consecutive frames taken about two seconds apart often show the same defect as the vehicle approaches and passes it. This skill looks at such a run of frames together and turns them into a short list of real issues, so each defect is reported once.

## Inputs

You need, for one group of frames:

- **Images**: the paths of every frame in the group, in capture order.
- **Per-frame findings**: the `FrameAnalysis` JSON for each frame (see the road-frame-analysis skill). Every frame in the group should be reportable.
- **GPS context** (optional): first and last coordinates and the distance between them in metres. When called by road-defect-analysis, all of this arrives pre-computed in the group's `brief_data`.
- **`output_path`**: where to write the result, for example `analysis/consolidated_group_003.json`.

If any frame has no finding yet, run the road-frame-analysis skill on it first, if that skill is available. If it is not, ask the user for the findings rather than inventing them.

For a hand-picked list of images rather than an orchestrated run, the road-defect-analysis skill (with its `--only` option) will group the frames and compute distances for you.

## Steps

1. Read [references/consolidation-brief.md](references/consolidation-brief.md) and fill its placeholders from the inputs. If there is no GPS, write `unknown` for the coordinates and distance.
2. Open every image in the group, in order.
3. Decide, following the brief, whether the frames show one continuous issue or several distinct ones.
4. Write only the `ConsolidationResult` JSON to `output_path`. The format is in [references/output-schema.md](references/output-schema.md).
5. Validate it, passing the group's frame filenames so stray names are caught:

   ```bash
   python3 scripts/validate_consolidation.py <output_path> --frames <frame1.jpg> <frame2.jpg> ...
   ```

   Fix and re-validate if it fails.
6. Reply with one line:

   ```
   ISSUES: <count> | highest severity: <S1-S3> | file: <output_path>
   ```

## Guardrails

- Never raise the count of issues to look thorough. Split only when there is visibly sound road between two defects or the defects are clearly different in kind.
- Severity defaults to the highest per-frame severity in the issue. Override only with a written reason in `severity_override_reason`.
- Use only filenames from the group. Do not invent frames.
- Do not draft or submit reports here. That is a person's job, prepared by road-defect-analysis.

## Files

- `references/consolidation-brief.md`: the instructions to follow, with placeholders.
- `references/output-schema.md`: the `ConsolidationResult` JSON shape and an example.
- `scripts/validate_consolidation.py`: checks a result file. Python 3.9+, standard library only. Run with `--help`.
