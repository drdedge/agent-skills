#!/usr/bin/env python3
"""
validate_frame.py

Validate one or more per-frame road defect findings (FrameAnalysis JSON)
against the rules in references/output-schema.md.

Structural problems are errors and make the script exit with status 1.
Style problems (short_desc not seven words, explanation over 100 words) are
reported as warnings and do not fail validation.

Requires Python 3.9+ and the standard library only.

Example:
    python3 scripts/validate_frame.py analysis/frame_000042.json
    python3 scripts/validate_frame.py analysis/*.json --quiet
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

CATEGORIES = {"Potholes", "Roads/highways"}
SEVERITY_LABELS = {"S1": "Critical", "S2": "Serious", "S3": "Moderate", "S4": "Minor"}
CONFIDENCE = {"high", "medium", "low"}
DEFECT_TYPES = {
    "pothole",
    "cracking",
    "surface_deterioration",
    "failed_repair",
    "deformation",
    "edge_deterioration",
}
DETAIL_FIELDS = ("category", "severity", "severity_label", "short_desc", "explanation")


def check_finding(data: object) -> tuple[list[str], list[str]]:
    """
    Check a parsed FrameAnalysis object.

    Args:
        data: The parsed JSON value.

    Returns:
        A tuple (errors, warnings), each a list of messages.
    """
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(data, dict):
        return ["top-level value must be a JSON object"], warnings

    reportable = data.get("reportable")
    if not isinstance(reportable, bool):
        errors.append("'reportable' must be true or false")

    if data.get("confidence") not in CONFIDENCE:
        errors.append(f"'confidence' must be one of {sorted(CONFIDENCE)}")

    defect_types = data.get("defect_types", [])
    if not isinstance(defect_types, list):
        errors.append("'defect_types' must be an array")
        defect_types = []
    unknown = [d for d in defect_types if d not in DEFECT_TYPES]
    if unknown:
        errors.append(f"unknown defect_types: {unknown}")

    notes = data.get("notes", "")
    if not isinstance(notes, str):
        errors.append("'notes' must be a string")
        notes = ""

    category = data.get("category")
    severity = data.get("severity")
    label = data.get("severity_label")

    if reportable is True:
        missing = [f for f in DETAIL_FIELDS if not data.get(f)]
        if not defect_types:
            missing.append("defect_types")
        if missing:
            errors.append(f"reportable finding is missing: {missing}")
        if category is not None and category not in CATEGORIES:
            errors.append(f"'category' must be one of {sorted(CATEGORIES)}")
        if severity == "S4":
            errors.append("S4 findings must not be reportable")
        elif severity is not None and severity not in SEVERITY_LABELS:
            errors.append("'severity' must be S1, S2 or S3 when reportable")
        if severity in SEVERITY_LABELS and label != SEVERITY_LABELS[severity]:
            errors.append(
                f"'severity_label' should be '{SEVERITY_LABELS[severity]}' for {severity}"
            )
        short_desc = data.get("short_desc") or ""
        if isinstance(short_desc, str) and short_desc and len(short_desc.split()) != 7:
            warnings.append(f"short_desc has {len(short_desc.split())} words, expected 7")
        explanation = data.get("explanation") or ""
        if isinstance(explanation, str) and len(explanation.split()) > 100:
            warnings.append(f"explanation has {len(explanation.split())} words, limit is 100")
    elif reportable is False:
        filled = [f for f in DETAIL_FIELDS if data.get(f) is not None]
        if filled:
            errors.append(f"not-reportable finding should have null: {filled}")
        if defect_types:
            errors.append("not-reportable finding should have empty defect_types")
        if not notes.strip():
            errors.append("not-reportable finding needs 'notes' explaining why")

    return errors, warnings


def validate_file(path: Path) -> tuple[list[str], list[str]]:
    """
    Load and check one finding file.

    Args:
        path: Path to a FrameAnalysis JSON file.

    Returns:
        A tuple (errors, warnings).
    """
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return ["file not found"], []
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"], []
    return check_finding(data)


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point. Returns the process exit status."""
    parser = argparse.ArgumentParser(
        description="Validate per-frame road defect findings (FrameAnalysis JSON).",
    )
    parser.add_argument("files", nargs="+", type=Path, help="finding JSON files to check")
    parser.add_argument(
        "--quiet", action="store_true", help="only print files with errors or warnings"
    )
    args = parser.parse_args(argv)

    failed = 0
    for path in args.files:
        errors, warnings = validate_file(path)
        if errors:
            failed += 1
            print(f"FAIL {path}")
        elif warnings or not args.quiet:
            print(f"OK   {path}")
        for msg in errors:
            print(f"  error: {msg}")
        for msg in warnings:
            print(f"  warning: {msg}")

    if len(args.files) > 1:
        print(f"{len(args.files) - failed} valid, {failed} invalid")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
