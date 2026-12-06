#!/usr/bin/env python3
"""
prepare_manifest.py

Build analysis/manifest.json for a survey folder: one entry per image in
frames/, in filename order, with GPS where known and a status saying whether
the frame still needs analysing.

GPS is taken from gps.csv (columns: filename, latitude, longitude) when
present. Otherwise, if Pillow is installed, it is read from the photo's EXIF
data. Frames without GPS are still analysed; their reports just lack a
location link.

Requires Python 3.9+. Pillow is optional (pip install Pillow) and only used
for EXIF GPS.

Example:
    python3 scripts/prepare_manifest.py --survey my-survey
    python3 scripts/prepare_manifest.py --survey my-survey --only f_012.jpg f_013.jpg
    python3 scripts/prepare_manifest.py --survey my-survey --force
"""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from survey import IMAGE_SUFFIXES, Survey, has_gps, load_finding  # noqa: E402


def read_gps_csv(path: Path) -> dict[str, tuple[float, float]]:
    """
    Read filename to (latitude, longitude) pairs from a CSV file.

    Args:
        path: CSV with a header row containing filename, latitude, longitude.

    Returns:
        Mapping of filename to coordinates. Rows with blank or bad values are skipped.
    """
    coords: dict[str, tuple[float, float]] = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                coords[row["filename"].strip()] = (
                    float(row["latitude"]),
                    float(row["longitude"]),
                )
            except (KeyError, TypeError, ValueError):
                continue
    return coords


def read_exif_gps(path: Path) -> tuple[float, float] | None:
    """
    Read GPS coordinates from an image's EXIF data, if Pillow is available.

    Args:
        path: Image file.

    Returns:
        (latitude, longitude) in decimal degrees, or None.
    """
    try:
        from PIL import Image
    except ImportError:
        return None
    try:
        with Image.open(path) as img:
            gps = img.getexif().get_ifd(0x8825)  # GPSInfo
    except Exception:
        return None
    try:
        lat_ref, lat, lon_ref, lon = gps[1], gps[2], gps[3], gps[4]

        def to_decimal(dms, ref):
            d, m, s = (float(x) for x in dms)
            value = d + m / 60 + s / 3600
            return -value if ref in ("S", "W") else value

        return to_decimal(lat, lat_ref), to_decimal(lon, lon_ref)
    except (KeyError, TypeError, ValueError, ZeroDivisionError):
        return None


def build_manifest(survey: Survey, gps_csv: Path | None, only: list[str] | None, force: bool) -> dict:
    """
    Build the manifest dictionary for a survey.

    Args:
        survey: The survey folder.
        gps_csv: Optional CSV of coordinates.
        only: Optional list of filenames to restrict the manifest to.
        force: If True, mark every frame for analysis even if a finding exists.

    Returns:
        The manifest as a dict.
    """
    images = sorted(
        p for p in survey.frames_dir.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_SUFFIXES
    )
    if only:
        wanted = set(only)
        missing = wanted - {p.name for p in images}
        if missing:
            raise SystemExit(f"Not found in {survey.frames_dir}: {sorted(missing)}")
        images = [p for p in images if p.name in wanted]

    coords = read_gps_csv(gps_csv) if gps_csv and gps_csv.exists() else {}

    frames = []
    for index, image in enumerate(images, start=1):
        lat_lon = coords.get(image.name) or read_exif_gps(image)
        finding_rel = f"analysis/{image.stem}.json"
        existing = load_finding(survey.resolve(finding_rel))
        status = "already_analysed" if existing is not None and not force else "to_analyse"
        frames.append(
            {
                "filename": image.name,
                "image_path": f"frames/{image.name}",
                "finding_path": finding_rel,
                "latitude": lat_lon[0] if lat_lon else None,
                "longitude": lat_lon[1] if lat_lon else None,
                "sequence_index": index,
                "status": status,
            }
        )

    return {
        "metadata": {
            "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "total_frames": len(frames),
            "to_analyse": sum(f["status"] == "to_analyse" for f in frames),
            "already_analysed": sum(f["status"] == "already_analysed" for f in frames),
            "frames_with_gps": sum(has_gps(f) for f in frames),
            "force": force,
        },
        "frames": frames,
    }


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point. Returns the process exit status."""
    parser = argparse.ArgumentParser(
        description="List a survey's frames and record which still need analysing.",
    )
    parser.add_argument("--survey", required=True, type=Path, help="survey folder containing frames/")
    parser.add_argument("--gps", type=Path, help="CSV of filename,latitude,longitude (default: <survey>/gps.csv)")
    parser.add_argument("--only", nargs="+", metavar="FILENAME", help="restrict to these frames")
    parser.add_argument("--force", action="store_true", help="re-analyse frames that already have findings")
    args = parser.parse_args(argv)

    survey = Survey(args.survey)
    if not survey.frames_dir.is_dir():
        print(f"No frames folder at {survey.frames_dir}", file=sys.stderr)
        return 1

    manifest = build_manifest(survey, args.gps or survey.gps_csv, args.only, args.force)
    Survey.write_json(survey.manifest_path, manifest)

    meta = manifest["metadata"]
    print(f"Frames:           {meta['total_frames']}")
    print(f"To analyse:       {meta['to_analyse']}")
    print(f"Already analysed: {meta['already_analysed']}")
    print(f"With GPS:         {meta['frames_with_gps']}")
    print(f"Manifest written: {survey.manifest_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
