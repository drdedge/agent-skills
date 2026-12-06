#!/usr/bin/env python3
"""
validate_consolidation.py

Validate a consolidated road defect result (ConsolidationResult JSON) against
the rules in references/output-schema.md.

Structural problems are errors and make the script exit with status 1.
Style problems (short_desc not seven words, explanation over 100 words) are
warnings only. Pass --frames to also check that every filename in the result
belongs to the group that was reviewed.

Requires Python 3.9+ and the standard library only.

Example:
    python3 scripts/validate_consolidation.py analysis/consolidated_group_003.json
    python3 scripts/validate_consolidation.py out.json --frames f_001.jpg f_002.jpg
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ISSUE_TYPES = {"single_continuous", "distinct_defect"}
CATEGORIES = {"Potholes", "Roads/highways"}
SEVERITY_LABELS = {"S1": "Critical", "S2": "Serious", "S3": "Moderate"}
DEFECT_TYPES = {
    "pothole",
    "cracking",
    "surface_deterioration",
    "failed_repair",
    "deformation",
    "edge_deterioration",
}


def _is_number(value: object) -> bool:
    """Return True for int or float values, excluding booleans."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def check_issue(issue: object, prefix: str, allowed_frames: set[str] | None):
    """
    Check one consolidated issue.

    Args:
        issue: The parsed issue object.
        prefix: Label used in messages, e.g. "issue 1".
        allowed_frames: Filenames permitted in the result, or None to skip.

    Returns:
        A tuple (errors, warnings).
    """
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(issue, dict):
        return [f"{prefix}: must be an object"], warnings

    if issue.get("issue_type") not in ISSUE_TYPES:
        errors.append(f"{prefix}: 'issue_type' must be one of {sorted(ISSUE_TYPES)}")
    if issue.get("category") not in CATEGORIES:
        errors.append(f"{prefix}: 'category' must be one of {sorted(CATEGORIES)}")

    severity = issue.get("severity")
    if severity not in SEVERITY_LABELS:
        errors.append(f"{prefix}: 'severity' must be S1, S2 or S3")
    elif issue.get("severity_label") != SEVERITY_LABELS[severity]:
        errors.append(f"{prefix}: 'severity_label' should be '{SEVERITY_LABELS[severity]}'")

    overridden = issue.get("severity_overridden", False)
    if not isinstance(overridden, bool):
        errors.append(f"{prefix}: 'severity_overridden' must be true or false")
    elif overridden and not issue.get("severity_override_reason"):
        errors.append(f"{prefix}: overridden severity needs 'severity_override_reason'")

    for field in ("short_desc", "explanation"):
        if not isinstance(issue.get(field), str) or not issue[field].strip():
            errors.append(f"{prefix}: '{field}' must be a non-empty string")
    short_desc = issue.get("short_desc")
    if isinstance(short_desc, str) and short_desc and len(short_desc.split()) != 7:
        warnings.append(f"{prefix}: short_desc has {len(short_desc.split())} words, expected 7")
    explanation = issue.get("explanation")
    if isinstance(explanation, str) and len(explanation.split()) > 100:
        warnings.append(f"{prefix}: explanation has {len(explanation.split())} words, limit is 100")

    defect_types = issue.get("defect_types")
    if not isinstance(defect_types, list) or not defect_types:
        errors.append(f"{prefix}: 'defect_types' must be a non-empty array")
    else:
        unknown = [d for d in defect_types if d not in DEFECT_TYPES]
        if unknown:
            errors.append(f"{prefix}: unknown defect_types {unknown}")

    rep = issue.get("representative_frames")
    all_frames = issue.get("all_frames")
    if not isinstance(rep, list) or not 1 <= len(rep) <= 3:
        errors.append(f"{prefix}: 'representative_frames' must list 1 to 3 filenames")
        rep = []
    if not isinstance(all_frames, list) or not all_frames:
        errors.append(f"{prefix}: 'all_frames' must be a non-empty array")
        all_frames = []
    stray = [f for f in rep if f not in all_frames]
    if stray and all_frames:
        errors.append(f"{prefix}: representative frames not in all_frames: {stray}")
    if allowed_frames is not None:
        unknown_frames = sorted({f for f in list(rep) + list(all_frames) if f not in allowed_frames})
        if unknown_frames:
            errors.append(f"{prefix}: frames not in the reviewed group: {unknown_frames}")

    for field in ("gps_start", "gps_end"):
        point = issue.get(field)
        if point is None:
            continue
        if not isinstance(point, dict) or not all(
            point.get(k) is None or _is_number(point.get(k)) for k in ("lat", "lon")
        ):
            errors.append(f"{prefix}: '{field}' must be null or {{'lat': number, 'lon': number}}")

    length = issue.get("approximate_length_metres")
    if length is not None and not _is_number(length):
        errors.append(f"{prefix}: 'approximate_length_metres' must be a number or null")

    return errors, warnings


def validate_file(path: Path, allowed_frames: set[str] | None = None):
    """
    Load and check one ConsolidationResult file.

    Args:
        path: Path to the JSON file.
        allowed_frames: Filenames permitted in the result, or None to skip.

    Returns:
        A tuple (errors, warnings).
    """
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return ["file not found"], []
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"], []

    if not isinstance(data, dict):
        return ["top-level value must be a JSON object"], []
    issues = data.get("consolidated_issues")
    if not isinstance(issues, list) or not issues:
        return ["'consolidated_issues' must be a non-empty array"], []

    errors: list[str] = []
    warnings: list[str] = []
    for i, issue in enumerate(issues, start=1):
        e, w = check_issue(issue, f"issue {i}", allowed_frames)
        errors.extend(e)
        warnings.extend(w)
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point. Returns the process exit status."""
    parser = argparse.ArgumentParser(
        description="Validate a consolidated road defect result (ConsolidationResult JSON).",
    )
    parser.add_argument("files", nargs="+", type=Path, help="result JSON files to check")
    parser.add_argument(
        "--frames",
        nargs="+",
        metavar="FILENAME",
        help="filenames in the reviewed group; any other filename is an error",
    )
    args = parser.parse_args(argv)
    allowed = set(args.frames) if args.frames else None

    failed = 0
    for path in args.files:
        errors, warnings = validate_file(path, allowed)
        print(f"{'FAIL' if errors else 'OK  '} {path}")
        for msg in errors:
            print(f"  error: {msg}")
        for msg in warnings:
            print(f"  warning: {msg}")
        failed += bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
