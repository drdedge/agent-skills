# Frame analysis rubric

You are examining a single photograph taken through the windscreen of a moving vehicle. Decide whether the road surface ahead shows a defect worth reporting.

## Camera context

- The image is taken from inside the vehicle, looking forward. Dashboard reflections and the bonnet are normal.
- The bottom 20 to 25 per cent of the frame is usually the bonnet. Ignore it.
- The useful road surface is the middle band of the image, ahead of the vehicle.
- Pavements, verges and parked cars are not relevant unless they show the road edge breaking away.
- Phone cameras often use some zoom. Allow for compressed perspective when estimating size.

## 1. Frame quality: check this first

If any of these apply, return a not-reportable result with the matching `notes` value and do no defect analysis.

| Condition | Typical causes | `notes` value |
|---|---|---|
| Blurry | Motion blur, camera shake, rain smear, condensation | `Frame unusable - image too blurry to assess road surface` |
| Road not visible | Stopped at a junction, camera pointing at sky or a wall, dashboard filling the frame | `Frame unusable - road surface not visible` |
| Too dark | Night, tunnel, headlights lighting only a small patch | `Frame unusable - insufficient lighting to assess road surface` |
| Windscreen obstruction | Rain, dirt, ice, sun glare, strong reflections | `Frame unusable - windscreen obstruction prevents reliable assessment` |

If the frame is only partly affected (slight glare, minor blur) and defects are still discernible, carry on, set `confidence` to `low` and say why in `notes`.

## 2. What to look for

1. **Potholes**: holes or depressions in the surface.
2. **Cracking**: linear cracks, alligator (crocodile) cracking, edge cracking.
3. **Surface deterioration**: ravelling, loose aggregate, worn surface.
4. **Failed repairs**: patches that have broken up, sunk or lifted.
5. **Deformation**: rutting, shoving, settlement, heaving.
6. **Edge deterioration**: the road edge breaking away.

Watch for look-alikes. Puddles, shadows, tar banding, manhole covers in good condition and fresh patching are not defects in themselves. A puddle may hide a pothole; only report it if broken edges or a depression are visible.

## 3. One primary defect per frame

Each frame produces one finding about one primary defect:

1. If any pothole is present, it is the primary defect.
2. Otherwise choose the most severe defect.
3. If tied, choose the one nearest the centre of the carriageway.

You may mention secondary defects briefly in `explanation` or `notes`. `category`, `severity`, `short_desc` and `defect_types` describe the primary defect only.

## 4. Categories

These match the common FixMyStreet categories.

- **Potholes**: distinct holes or depressions.
- **Roads/highways**: cracking, surface deterioration, failed repairs, deformation, edge deterioration and any other surface defect that is not a distinct pothole.

## 5. Severity

| Grade | Label | Criteria |
|---|---|---|
| S1 | Critical | Deep pothole (estimated over 50 mm). Surface collapse. Exposed ironwork or utilities. A driver must swerve or brake hard. Risk of injury to cyclists or motorcyclists. |
| S2 | Serious | Moderate pothole (estimated 25 to 50 mm). Extensive connected cracking with loose material. Repair patch actively breaking up. Significant edge collapse. A driver would change speed or road position. |
| S3 | Moderate | Shallow depression (under 25 mm). Alligator cracking. Surface breaking up but mostly intact. Minor edge deterioration. A driver notices but need not take evasive action. |
| S4 | Minor | Hairline cracks, slight roughness, discolouration, old but stable patches, general wear. No effect on comfort or safety. Not reportable. |

## 6. Reportability

- S1, S2 and S3 are reportable (`reportable: true`).
- S4 is not reportable. Use `notes: "Minor wear only (S4) - not reportable"`.
- No defect visible: not reportable, `notes: "Road surface in acceptable condition"`.
- Failed the quality check: not reportable, with the notes value from section 1.

## 7. Writing the finding

**`explanation`** (no more than 100 words), in this order:

1. What: defect type and estimated size.
2. Where: position on the carriageway (nearside wheel track, centre, offside lane, full width).
3. Character: single discrete defect or part of wider deterioration.
4. Condition: actively worsening (loose edges, fresh breakage) or stable.
5. Impact: what it means for road users.

**`short_desc`**: exactly seven words, suitable as a report title. Examples:

- "Deep pothole in centre of the road"
- "Extensive cracking across the full road width"
- "Failed repair patch breaking apart once again"
- "Road surface deteriorating along the nearside edge"

Keep the language factual. No speculation about cause, blame or who is responsible for the road.
