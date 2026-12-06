# FrameAnalysis output schema

Write exactly one JSON object per frame. `scripts/validate_frame.py` enforces these rules.

## Fields

| Field | Type | Required | Notes |
|---|---|---|---|
| `reportable` | boolean | always | `true` only for S1 to S3 |
| `category` | `"Potholes"` \| `"Roads/highways"` \| null | when reportable | null otherwise |
| `severity` | `"S1"` \| `"S2"` \| `"S3"` \| `"S4"` \| null | when reportable | never S4 when reportable |
| `severity_label` | `"Critical"` \| `"Serious"` \| `"Moderate"` \| `"Minor"` \| null | when reportable | must match `severity` |
| `short_desc` | string \| null | when reportable | exactly seven words |
| `explanation` | string \| null | when reportable | at most 100 words |
| `defect_types` | array | always | values below; empty when not reportable |
| `confidence` | `"high"` \| `"medium"` \| `"low"` | always | |
| `notes` | string | when not reportable | reason or caveats; may be empty when reportable |

`defect_types` values: `pothole`, `cracking`, `surface_deterioration`, `failed_repair`, `deformation`, `edge_deterioration`.

Severity labels: S1 Critical, S2 Serious, S3 Moderate, S4 Minor.

## Rules

- Reportable: `category`, `severity`, `severity_label`, `short_desc`, `explanation` are non-empty and `defect_types` has at least one entry.
- Not reportable: those five fields are null, `defect_types` is empty, `notes` explains why.
- `defect_types` relates to the primary defect only.

## Example: reportable

```json
{
  "reportable": true,
  "category": "Potholes",
  "severity": "S2",
  "severity_label": "Serious",
  "short_desc": "Large pothole near the centre of lane",
  "explanation": "Pothole roughly 30 cm across in the nearside wheel track. It appears 30 to 40 mm deep, with loose aggregate at the edges suggesting it is getting worse. Single discrete defect. A driver would need to move position to avoid it, with a risk of wheel damage at normal speed.",
  "defect_types": ["pothole"],
  "confidence": "high",
  "notes": ""
}
```

## Example: not reportable

```json
{
  "reportable": false,
  "category": null,
  "severity": null,
  "severity_label": null,
  "short_desc": null,
  "explanation": null,
  "defect_types": [],
  "confidence": "high",
  "notes": "Road surface in acceptable condition"
}
```
