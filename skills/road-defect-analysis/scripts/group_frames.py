#!/usr/bin/env python3
"""
group_frames.py

Group consecutive reportable frames so each physical defect can be reviewed
once. Reads analysis/manifest.json and the per-frame findings, and writes
analysis/groups.json.

A new group starts when the gap in sequence numbers exceeds --gap, or when
two neighbouring flagged frames are more than --split-distance metres apart.
Single-frame groups need no further review. Multi-frame groups carry the
pre-filled values for the road-defect-consolidation brief.

Requires Python 3.9+ and the standard library only.

Example:
    python3 scripts/group_frames.py --survey my-survey
    python3 scripts/group_frames.py --survey my-survey --gap 3 --split-distance 50
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from survey import Survey, has_gps, haversine_m, load_finding  # noqa: E402


def split_into_groups(frames: list[dict], gap: int, split_distance: float) -> list[list[dict]]:
    """
    Split sequence-ordered reportable frames into groups of neighbours.

    Args:
        frames: Frame entries sorted by sequence_index.
        gap: Largest allowed jump in sequence_index within a group.
        split_distance: Largest allowed distance in metres between neighbours.

    Returns:
        A list of groups, each a list of frame entries.
    """
    groups: list[list[dict]] = []
    for frame in frames:
        if groups:
            prev = groups[-1][-1]
            same = frame["sequence_index"] - prev["sequence_index"] <= gap
            if same and has_gps(prev) and has_gps(frame):
                same = (
                    haversine_m(prev["latitude"], prev["longitude"], frame["latitude"], frame["longitude"])
                    <= split_distance
                )
            if same:
                groups[-1].append(frame)
                continue
        groups.append([frame])
    return groups


def brief_data(group: list[dict]) -> dict:
    """
    Pre-fill the placeholders in the consolidation brief for one group.

    Args:
        group: Frame entries, each with its finding attached.

    Returns:
        Dict keyed by placeholder name.
    """
    lines = []
    for f in group:
        r = f["finding"]
        lines.append(
            f"Frame {f['filename']}: {r.get('severity')} {r.get('severity_label')} - "
            f"{r.get('short_desc')}\n  Explanation: {r.get('explanation')}"
        )
    first, last = group[0], group[-1]
    distance = None
    if has_gps(first) and has_gps(last):
        distance = round(haversine_m(first["latitude"], first["longitude"], last["latitude"], last["longitude"]))

    def show(value):
        return "unknown" if value is None else value

    return {
        "individual_analyses": "\n\n".join(lines),
        "first_lat": show(first.get("latitude")),
        "first_lon": show(first.get("longitude")),
        "last_lat": show(last.get("latitude")),
        "last_lon": show(last.get("longitude")),
        "distance_metres": show(distance),
    }


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point. Returns the process exit status."""
    parser = argparse.ArgumentParser(
        description="Group consecutive flagged frames for consolidation review.",
    )
    parser.add_argument("--survey", required=True, type=Path, help="survey folder")
    parser.add_argument("--gap", type=int, default=2, help="max sequence gap within a group (default: 2)")
    parser.add_argument(
        "--split-distance",
        type=float,
        default=100.0,
        help="split when neighbouring frames are more than N metres apart (default: 100)",
    )
    args = parser.parse_args(argv)

    survey = Survey(args.survey)
    manifest = Survey.read_json(survey.manifest_path)
    if not manifest:
        print(f"No manifest at {survey.manifest_path}. Run prepare_manifest.py first.", file=sys.stderr)
        return 1

    counts = {"reportable": 0, "not_reportable": 0, "missing_or_invalid": 0}
    reportable = []
    for entry in manifest.get("frames", []):
        finding = load_finding(survey.resolve(entry["finding_path"]))
        if finding is None:
            counts["missing_or_invalid"] += 1
        elif finding["reportable"]:
            counts["reportable"] += 1
            reportable.append({**entry, "finding": finding})
        else:
            counts["not_reportable"] += 1
    reportable.sort(key=lambda f: f["sequence_index"])

    groups_out = []
    for n, group in enumerate(split_into_groups(reportable, args.gap, args.split_distance), start=1):
        group_id = f"group_{n:03d}"
        multi = len(group) > 1
        groups_out.append(
            {
                "group_id": group_id,
                "type": "multi_frame" if multi else "single_frame",
                "frames": [
                    {k: f[k] for k in ("filename", "image_path", "finding_path", "latitude", "longitude", "sequence_index")}
                    | {"severity": f["finding"]["severity"]}
                    for f in group
                ],
                "consolidated_path": f"analysis/consolidated_{group_id}.json" if multi else None,
                "brief_data": brief_data(group) if multi else None,
            }
        )

    result = {
        "metadata": {
            "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "gap": args.gap,
            "split_distance_m": args.split_distance,
            "frames_in_manifest": len(manifest.get("frames", [])),
            **counts,
            "groups": len(groups_out),
            "single_frame_groups": sum(g["type"] == "single_frame" for g in groups_out),
            "multi_frame_groups": sum(g["type"] == "multi_frame" for g in groups_out),
        },
        "groups": groups_out,
    }
    Survey.write_json(survey.groups_path, result)

    meta = result["metadata"]
    print(f"Reportable frames:     {meta['reportable']}")
    print(f"Not reportable:        {meta['not_reportable']}")
    print(f"Missing or invalid:    {meta['missing_or_invalid']}")
    print(f"Groups:                {meta['groups']} "
          f"({meta['single_frame_groups']} single, {meta['multi_frame_groups']} need consolidation)")
    for g in groups_out:
        if g["type"] == "multi_frame":
            print(f"  {g['group_id']}: {len(g['frames'])} frames -> {g['consolidated_path']}")
    print(f"Groups written:        {survey.groups_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
