# Consolidation brief

Fill the `{{placeholders}}`, then follow the brief. When road-defect-analysis dispatches this step, the values come from the group's `brief_data` in `analysis/groups.json`.

---

You are reviewing a sequence of dashcam images that were each flagged as showing a road defect. They come from the same stretch of road, captured roughly two seconds apart from a vehicle driving forward.

Decide whether these images show:

- **A) One continuous issue**: for example one long stretch of broken surface, or the same pothole seen while approaching and then passing it; or
- **B) Several distinct issues**: for example two separate potholes with sound road between them, or a pothole followed by a separate patch of cracking.

## What each frame's analysis found

{{individual_analyses}}

## Location context

- First frame: {{first_lat}}, {{first_lon}}
- Last frame: {{last_lat}}, {{last_lon}}
- Approximate distance covered: {{distance_metres}} m

## Instructions

1. Review the images together, in order, as one sequence.
2. Ask whether you are seeing the same defect from different distances and angles, or genuinely different defects. Perspective changes a lot between frames; a pothole that fills the lower frame in one image may be a small dark patch two frames earlier.
3. For one continuous issue, pick the frame that shows it best as a representative. If it covers a significant distance, add start and end frames too. At most three representative frames.
4. For several distinct issues, split them and pick up to three representative frames for each.
5. Give each issue the highest severity found in its frames.
6. If, with the full sequence in view, you disagree with an individual grade, you may override it. Set `severity_overridden` to true and give a one-sentence reason.

## Categories

- **Potholes**: distinct holes or depressions.
- **Roads/highways**: cracking, surface deterioration, failed repairs, deformation, edge deterioration.

## Writing

- `short_desc`: exactly seven words, usable as a report title.
- `explanation`: at most 100 words, covering what, where on the carriageway, extent, condition and impact, using the whole sequence.
- `approximate_length_metres`: the length of the defect along the road. Use the distance covered for continuous issues; `null` for point defects.

Respond with only the JSON described in `output-schema.md`.
