#!/usr/bin/env python3
"""
build_report.py

Assemble the survey shortlist from analysis/groups.json, the per-frame
findings and any consolidated results, then write:

    output/report.json   machine-readable shortlist, most severe first
    output/report.md     one draft FixMyStreet report per issue, for a
                         person to check, edit and submit themselves

Nothing is sent anywhere. Each draft includes a link that opens FixMyStreet
at the issue's location; the person completes and submits the report.

If a multi-frame group has no valid consolidated result, the script falls
back to one issue built from the group's most severe frame and marks it as
not consolidated, so nothing silently disappears.

Requires Python 3.9+ and the standard library only.

Example:
    python3 scripts/build_report.py --survey my-survey
    python3 scripts/build_report.py --survey my-survey --title "Weekend survey"
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from survey import (  # noqa: E402
    CATEGORIES,
    REPORTABLE_SEVERITIES,
    SEVERITY_RANK,
    Survey,
    fixmystreet_url,
    load_finding,
)

FINDING_FIELDS = ("category", "severity", "severity_label", "short_desc", "explanation", "defect_types")


def load_consolidated(path: Path) -> list[dict] | None:
    """
    Load a consolidated result with a light check of the fields used here.

    Args:
        path: Path to a ConsolidationResult JSON file.

    Returns:
        The list of consolidated issues, or None if missing or unusable.
    """
    data = Survey.read_json(path)
    if not isinstance(data, dict):
        return None
    issues = data.get("consolidated_issues")
    if not isinstance(issues, list) or not issues:
        return None
    for issue in issues:
        if (
            not isinstance(issue, dict)
            or issue.get("severity") not in REPORTABLE_SEVERITIES
            or issue.get("category") not in CATEGORIES
            or not issue.get("all_frames")
        ):
            return None
    return issues


def issue_from_frame(survey: Survey, frame: dict, all_frames: list[str], note: str = "") -> dict | None:
    """
    Build an issue from one frame's finding.

    Args:
        survey: The survey folder.
        frame: Frame entry from groups.json.
        all_frames: Filenames to record as showing this issue.
        note: Optional review note.

    Returns:
        Issue dict, or None if the finding is missing or not reportable.
    """
    finding = load_finding(survey.resolve(frame["finding_path"]))
    if not finding or not finding["reportable"]:
        return None
    return {
        **{k: finding.get(k) for k in FINDING_FIELDS},
        "latitude": frame.get("latitude"),
        "longitude": frame.get("longitude"),
        "representative_frames": [frame["filename"]],
        "all_frames": all_frames,
        "approximate_length_metres": None,
        "review_note": note,
        "_order": frame["sequence_index"],
    }


def issues_from_group(survey: Survey, group: dict, frame_index: dict[str, dict]) -> tuple[list[dict], bool]:
    """
    Turn one group into report issues.

    Args:
        survey: The survey folder.
        group: Group entry from groups.json.
        frame_index: Filename to frame entry, for location lookup.

    Returns:
        (issues, consolidated) where consolidated is False if a fallback was used.
    """
    frames = group["frames"]
    if group["type"] == "single_frame":
        issue = issue_from_frame(survey, frames[0], [frames[0]["filename"]])
        return ([issue] if issue else []), True

    consolidated = load_consolidated(survey.resolve(group["consolidated_path"]))
    if consolidated is None:
        worst = min(frames, key=lambda f: SEVERITY_RANK.get(f.get("severity"), 9))
        issue = issue_from_frame(
            survey,
            worst,
            [f["filename"] for f in frames],
            note=f"Not consolidated: {group['group_id']} had no valid consolidated result. "
            "These frames may show one defect or several.",
        )
        return ([issue] if issue else []), False

    issues = []
    for ci in consolidated:
        # Location: first representative frame with GPS, else gps_start, else first frame.
        lat = lon = None
        for name in ci.get("representative_frames") or []:
            entry = frame_index.get(Path(name).name, {})
            if entry.get("latitude") is not None:
                lat, lon = entry["latitude"], entry["longitude"]
                break
        if lat is None and isinstance(ci.get("gps_start"), dict):
            lat, lon = ci["gps_start"].get("lat"), ci["gps_start"].get("lon")
        if lat is None:
            lat, lon = frames[0].get("latitude"), frames[0].get("longitude")
        note = ""
        if ci.get("severity_overridden"):
            note = f"Severity overridden on review: {ci.get('severity_override_reason')}"
        issues.append(
            {
                **{k: ci.get(k) for k in FINDING_FIELDS},
                "latitude": lat,
                "longitude": lon,
                "representative_frames": ci.get("representative_frames") or [],
                "all_frames": ci.get("all_frames") or [],
                "approximate_length_metres": ci.get("approximate_length_metres"),
                "review_note": note,
                "_order": frames[0]["sequence_index"],
            }
        )
    return issues, True


def render_markdown(report: dict, title: str) -> str:
    """
    Render the shortlist as draft reports for human review.

    Args:
        report: The report dict.
        title: Heading for the document.

    Returns:
        Markdown text.
    """
    meta = report["survey_metadata"]
    out = [
        f"# {title}",
        "",
        "**Draft for review. Nothing in this file has been submitted.** Check each photo, "
        "location and description before reporting anything. Delete any draft you are not sure about.",
        "",
        f"- Generated: {meta['generated_at']}",
        f"- Frames in survey: {meta['frames_in_manifest']}",
        f"- Frames flagged: {meta['frames_flagged']}",
        f"- Issues on the shortlist: {meta['issues']}",
    ]
    if meta["groups_not_consolidated"]:
        out.append(f"- Groups not consolidated (may contain duplicates): {meta['groups_not_consolidated']}")
    if meta["frames_missing_findings"]:
        out.append(f"- Frames with no valid finding (not assessed): {meta['frames_missing_findings']}")
    out.append("")
    if not report["issues"]:
        out += ["No reportable road defects were found.", ""]
    for issue in report["issues"]:
        location = (
            f"{issue['latitude']:.6f}, {issue['longitude']:.6f}"
            if issue["latitude"] is not None
            else "unknown: add the location by hand"
        )
        out += [
            f"## {issue['issue_id']}: {issue['severity']} {issue['severity_label']}, {issue['category']}",
            "",
            f"- **Title:** {issue['short_desc']}",
            f"- **Category:** {issue['category']}",
            f"- **Location:** {location}",
        ]
        if issue["fixmystreet_url"]:
            out.append(f"- **Open FixMyStreet here:** {issue['fixmystreet_url']}")
        out.append(f"- **Photos to attach:** {', '.join(issue['representative_frames'])}")
        if len(issue["all_frames"]) > len(issue["representative_frames"]):
            out.append(f"- **Also seen in:** {', '.join(issue['all_frames'])}")
        if issue["approximate_length_metres"]:
            out.append(f"- **Approximate length:** {issue['approximate_length_metres']} m")
        if issue["review_note"]:
            out.append(f"- **Reviewer note:** {issue['review_note']}")
        out += [
            "",
            "**Description (edit before sending):**",
            "",
            f"> {issue['explanation']}",
            "",
            "- [ ] Photo checked: defect is real, not a puddle, shadow or repair",
            "- [ ] Location checked on the map",
            "- [ ] Description edited and accurate",
            "",
        ]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point. Returns the process exit status."""
    parser = argparse.ArgumentParser(
        description="Build the defect shortlist and draft reports for human review.",
    )
    parser.add_argument("--survey", required=True, type=Path, help="survey folder")
    parser.add_argument("--title", default="Road defect shortlist", help="heading for report.md")
    args = parser.parse_args(argv)

    survey = Survey(args.survey)
    manifest = Survey.read_json(survey.manifest_path)
    groups = Survey.read_json(survey.groups_path)
    if not manifest or not groups:
        print("Missing manifest.json or groups.json. Run prepare_manifest.py and group_frames.py first.",
              file=sys.stderr)
        return 1

    frame_index = {f["filename"]: f for f in manifest.get("frames", [])}
    issues: list[dict] = []
    not_consolidated = 0
    for group in groups.get("groups", []):
        group_issues, ok = issues_from_group(survey, group, frame_index)
        issues.extend(group_issues)
        not_consolidated += not ok

    issues.sort(key=lambda i: (SEVERITY_RANK.get(i["severity"], 9), i["_order"]))
    for n, issue in enumerate(issues, start=1):
        issue.pop("_order")
        issue["fixmystreet_url"] = fixmystreet_url(issue["latitude"], issue["longitude"])
        issues[n - 1] = {"issue_id": f"issue_{n:03d}", **issue}

    gmeta = groups.get("metadata", {})
    report = {
        "survey_metadata": {
            "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "frames_in_manifest": gmeta.get("frames_in_manifest", len(frame_index)),
            "frames_flagged": gmeta.get("reportable", 0),
            "frames_missing_findings": gmeta.get("missing_or_invalid", 0),
            "groups_not_consolidated": not_consolidated,
            "issues": len(issues),
            "by_severity": {s: sum(i["severity"] == s for i in issues) for s in ("S1", "S2", "S3")},
            "submitted": False,
        },
        "issues": issues,
    }
    Survey.write_json(survey.report_json, report)
    survey.report_md.write_text(render_markdown(report, args.title), encoding="utf-8")

    meta = report["survey_metadata"]
    print(f"Issues: {meta['issues']}  (S1 {meta['by_severity']['S1']}, "
          f"S2 {meta['by_severity']['S2']}, S3 {meta['by_severity']['S3']})")
    if not_consolidated:
        print(f"Warning: {not_consolidated} multi-frame group(s) had no consolidated result")
    print(f"Report: {survey.report_json}")
    print(f"Drafts: {survey.report_md}  (review before submitting anything)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
