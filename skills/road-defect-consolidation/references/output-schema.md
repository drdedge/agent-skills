# ConsolidationResult output schema

One JSON object per group. `scripts/validate_consolidation.py` enforces these rules.

## Shape

```
ConsolidationResult:
  consolidated_issues:            array, at least one entry
    - issue_type:                 "single_continuous" | "distinct_defect"
      category:                   "Potholes" | "Roads/highways"
      severity:                   "S1" | "S2" | "S3"
      severity_label:             "Critical" | "Serious" | "Moderate"   (matches severity)
      severity_overridden:        boolean, default false
      severity_override_reason:   string | null   (required when overridden)
      short_desc:                 string, exactly seven words
      explanation:                string, at most 100 words
      defect_types:               array of pothole | cracking | surface_deterioration |
                                  failed_repair | deformation | edge_deterioration
      representative_frames:      1 to 3 filenames, each also in all_frames
      all_frames:                 every filename in the group that shows this issue
      gps_start:                  {"lat": number, "lon": number} | null
      gps_end:                    {"lat": number, "lon": number} | null
      approximate_length_metres:  number | null   (null for point defects)
```

Use bare filenames (`frame_000042.jpg`), not paths.

## Example

The coordinates below are fictional and lie in the North Sea.

```json
{
  "consolidated_issues": [
    {
      "issue_type": "single_continuous",
      "category": "Potholes",
      "severity": "S2",
      "severity_label": "Serious",
      "severity_overridden": false,
      "severity_override_reason": null,
      "short_desc": "Large pothole near the centre of road",
      "explanation": "One pothole roughly 30 cm across in the nearside wheel track, seen in two frames as the vehicle approaches and passes it. It appears 30 to 40 mm deep with loose aggregate at the edges, so it is likely to get worse. Single discrete defect. A driver would move position to avoid it.",
      "defect_types": ["pothole"],
      "representative_frames": ["frame_000042.jpg"],
      "all_frames": ["frame_000041.jpg", "frame_000042.jpg"],
      "gps_start": {"lat": 54.5012, "lon": 2.1034},
      "gps_end": {"lat": 54.5014, "lon": 2.1036},
      "approximate_length_metres": null
    }
  ]
}
```
