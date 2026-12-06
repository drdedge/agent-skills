#!/usr/bin/env python3
"""
survey.py

Shared helpers for the road-defect-analysis scripts: the survey folder layout,
JSON input and output, distance calculation and a light check of per-frame
findings. Imported by prepare_manifest.py, group_frames.py and build_report.py;
not meant to be run directly.

Survey folder layout (all paths stored in JSON are relative to the survey):

    <survey>/
      frames/      input images (.jpg, .jpeg, .png)
      gps.csv      optional: filename,latitude,longitude
      analysis/    manifest.json, <frame>.json findings, groups.json,
                   consolidated_group_NNN.json
      output/      report.json, report.md

Requires Python 3.9+ and the standard library only.

Example:
    from survey import Survey, haversine_m
    s = Survey("my-survey")
    manifest = s.read_json(s.manifest_path)
"""

from __future__ import annotations

import json
import math
from pathlib import Path

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png"}
SEVERITY_RANK = {"S1": 1, "S2": 2, "S3": 3, "S4": 4}
REPORTABLE_SEVERITIES = {"S1", "S2", "S3"}
CATEGORIES = {"Potholes", "Roads/highways"}
EARTH_RADIUS_M = 6_371_000


class Survey:
    """Paths for one survey folder."""

    def __init__(self, root: str | Path):
        """
        Args:
            root: The survey folder.
        """
        self.root = Path(root)
        self.frames_dir = self.root / "frames"
        self.analysis_dir = self.root / "analysis"
        self.output_dir = self.root / "output"
        self.gps_csv = self.root / "gps.csv"
        self.manifest_path = self.analysis_dir / "manifest.json"
        self.groups_path = self.analysis_dir / "groups.json"
        self.report_json = self.output_dir / "report.json"
        self.report_md = self.output_dir / "report.md"

    def resolve(self, relative: str) -> Path:
        """Turn a survey-relative path from a JSON file into a usable path."""
        return self.root / relative

    @staticmethod
    def read_json(path: Path):
        """Read a JSON file, returning None if it is missing or malformed."""
        try:
            return json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return None

    @staticmethod
    def write_json(path: Path, data) -> None:
        """Write data as indented UTF-8 JSON, creating parent folders."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Great-circle distance between two points.

    Args:
        lat1, lon1: First point in decimal degrees.
        lat2, lon2: Second point in decimal degrees.

    Returns:
        Distance in metres.
    """
    p1, l1, p2, l2 = map(math.radians, (lat1, lon1, lat2, lon2))
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin((l2 - l1) / 2) ** 2
    return 2 * EARTH_RADIUS_M * math.asin(math.sqrt(a))


def has_gps(entry: dict) -> bool:
    """Return True if a frame entry carries both latitude and longitude."""
    return entry.get("latitude") is not None and entry.get("longitude") is not None


def load_finding(path: Path) -> dict | None:
    """
    Load a per-frame finding and apply a light structural check.

    The full rules live in the road-frame-analysis skill's validator; this
    check only guards the fields the scripts rely on.

    Args:
        path: Path to a FrameAnalysis JSON file.

    Returns:
        The finding dict, or None if missing or unusable.
    """
    data = Survey.read_json(path)
    if not isinstance(data, dict) or not isinstance(data.get("reportable"), bool):
        return None
    if data["reportable"] and (
        data.get("severity") not in REPORTABLE_SEVERITIES
        or data.get("category") not in CATEGORIES
    ):
        return None
    return data


def fixmystreet_url(lat: float | None, lon: float | None) -> str | None:
    """
    Build a FixMyStreet link that opens a new report at a location.

    The link only pre-fills the map position. A person still chooses the
    category, writes the report, attaches photos and submits it.
    """
    if lat is None or lon is None:
        return None
    return f"https://www.fixmystreet.com/report/new?latitude={lat}&longitude={lon}"


if __name__ == "__main__":
    print(__doc__)
