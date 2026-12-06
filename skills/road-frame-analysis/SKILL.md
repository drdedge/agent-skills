---
name: road-frame-analysis
description: Assesses one forward-facing dashcam or phone photo of a road for potholes and other surface defects, grades severity S1 to S4 and writes a single validated JSON finding. Use when you have one road image (or are a subagent handed one image by the road-defect-analysis skill) and need a structured, reportable/not-reportable judgement. Do not use for video files, for grouping or de-duplicating several frames (use road-defect-consolidation), for building a survey report (use road-defect-analysis), or for submitting anything to a council.
---

# Road frame analysis

Look at one road image and record what is wrong with the road surface, if anything, as one JSON object. This is the only step in the road-defect workflow where judgement is made on a single picture. Grouping, counting and reporting happen elsewhere.

## Inputs

- `image_path`: a JPG or PNG taken from a moving vehicle, looking forward.
- `output_path`: where to write the JSON finding, for example `analysis/frame_000042.json`.

If either is missing, ask for it. Do not guess an output location.

## Steps

1. Read [references/rubric.md](references/rubric.md). It holds the frame-quality checks, the defect types, the severity scale and the writing rules. Apply it exactly; do not rely on memory.
2. Read [references/output-schema.md](references/output-schema.md) for the JSON fields and validation rules.
3. Open the image.
4. Check frame quality first. If the frame is unusable, write a not-reportable result with the standard `notes` value and stop.
5. Otherwise identify the single primary defect (potholes first, then the most severe), grade it and write the finding.
6. Write only the JSON object to `output_path`. No prose, no code fences.
7. Validate it:

   ```bash
   python3 scripts/validate_frame.py <output_path>
   ```

   If validation fails, fix the JSON and validate again. Two failed attempts: write a not-reportable result with `"notes": "Analysis failed validation"` and `"confidence": "low"`, then report the error.
8. Reply with one line, so an orchestrator can log it:

   ```
   REPORTABLE: yes/no | severity: <S1-S4 or none> | category: <category or none> | file: <image filename>
   ```

## Guardrails

- Judge only what is visible. Do not infer depth or location from anything except the image.
- Ignore the bonnet, dashboard and reflections at the bottom of the frame.
- When unsure between two grades, choose the lower one and set `confidence` to `medium` or `low`.
- Do not describe people, number plates or other vehicles in the output. The finding is about the road.
- Do not de-duplicate, consolidate or draft reports here.

## Files

- `references/rubric.md`: what to look for and how to grade it.
- `references/output-schema.md`: the `FrameAnalysis` JSON shape, with examples.
- `scripts/validate_frame.py`: checks one or more finding files. Python 3.9+, standard library only. Run with `--help`.
