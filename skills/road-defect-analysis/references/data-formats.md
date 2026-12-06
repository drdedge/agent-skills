# Data formats

All paths stored in these files are relative to the survey folder. The per-frame finding format is defined in the road-frame-analysis skill, and the consolidated result format in the road-defect-consolidation skill; each keeps its schema in its own `references` folder.

## gps.csv (optional input)

```csv
filename,latitude,longitude
frame_000001.jpg,54.50120,2.10340
```

Decimal degrees, WGS84. Extra columns are ignored. Frames not listed fall back to EXIF GPS, then to no location.

## analysis/manifest.json

Written by `prepare_manifest.py`.

```json
{
  "metadata": {
    "created_at": "2026-01-01T09:00:00+00:00",
    "total_frames": 8,
    "to_analyse": 8,
    "already_analysed": 0,
    "frames_with_gps": 8,
    "force": false
  },
  "frames": [
    {
      "filename": "frame_000001.jpg",
      "image_path": "frames/frame_000001.jpg",
      "finding_path": "analysis/frame_000001.json",
      "latitude": 54.5012,
      "longitude": 2.1034,
      "sequence_index": 1,
      "status": "to_analyse"
    }
  ]
}
```

`status` is `to_analyse` or `already_analysed`. `sequence_index` follows filename order.

## analysis/groups.json

Written by `group_frames.py`.

```json
{
  "metadata": {
    "gap": 2,
    "split_distance_m": 100.0,
    "frames_in_manifest": 8,
    "reportable": 4,
    "not_reportable": 4,
    "missing_or_invalid": 0,
    "groups": 2,
    "single_frame_groups": 1,
    "multi_frame_groups": 1
  },
  "groups": [
    {
      "group_id": "group_001",
      "type": "multi_frame",
      "frames": [
        {"filename": "frame_000002.jpg", "image_path": "frames/frame_000002.jpg",
         "finding_path": "analysis/frame_000002.json", "latitude": 54.5013,
         "longitude": 2.1036, "sequence_index": 2, "severity": "S3"}
      ],
      "consolidated_path": "analysis/consolidated_group_001.json",
      "brief_data": {
        "individual_analyses": "Frame frame_000002.jpg: S3 Moderate - ...",
        "first_lat": 54.5013, "first_lon": 2.1036,
        "last_lat": 54.5016, "last_lon": 2.1041,
        "distance_metres": 45
      }
    }
  ]
}
```

Single-frame groups have `consolidated_path` and `brief_data` set to null. Unknown coordinates and distances appear as the string `"unknown"` in `brief_data`.

## output/report.json

Written by `build_report.py`. Issues are sorted most severe first, then by position in the survey.

```json
{
  "survey_metadata": {
    "generated_at": "2026-01-01T09:30:00+00:00",
    "frames_in_manifest": 8,
    "frames_flagged": 4,
    "frames_missing_findings": 0,
    "groups_not_consolidated": 0,
    "issues": 2,
    "by_severity": {"S1": 0, "S2": 1, "S3": 1},
    "submitted": false
  },
  "issues": [
    {
      "issue_id": "issue_001",
      "category": "Potholes",
      "severity": "S2",
      "severity_label": "Serious",
      "short_desc": "...",
      "explanation": "...",
      "defect_types": ["pothole"],
      "latitude": 54.5015,
      "longitude": 2.1039,
      "representative_frames": ["frame_000003.jpg"],
      "all_frames": ["frame_000002.jpg", "frame_000003.jpg", "frame_000004.jpg"],
      "approximate_length_metres": null,
      "review_note": "",
      "fixmystreet_url": "https://www.fixmystreet.com/report/new?latitude=54.5015&longitude=2.1039"
    }
  ]
}
```

`submitted` is always false: the workflow prepares drafts only. The FixMyStreet link opens a new report at that location; a person chooses the category, attaches photos and submits.

## output/report.md

The same shortlist as draft reports, each with a title, category, location, link, photos to attach, editable description and a short review checklist.
