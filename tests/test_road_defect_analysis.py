#!/usr/bin/env python3
"""
tests/test_road_defect_analysis.py

End-to-end check of the road-defect scripts on the synthetic example survey.
Runs each script as a user would, on a temporary copy of the example.

Requires Python 3.9+ and the standard library only.

Example:
    python3 -m unittest discover -s tests
"""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
EXAMPLE = REPO / "examples" / "road-defect-analysis" / "synthetic-survey"
ORCHESTRATOR = REPO / "skills" / "road-defect-analysis" / "scripts"
FRAME_VALIDATOR = REPO / "skills" / "road-frame-analysis" / "scripts" / "validate_frame.py"
CONSOLIDATION_VALIDATOR = (
    REPO / "skills" / "road-defect-consolidation" / "scripts" / "validate_consolidation.py"
)


def run(script, *args):
    """Run a script with the current interpreter and return the completed process."""
    return subprocess.run(
        [sys.executable, str(script), *map(str, args)], capture_output=True, text=True
    )


class RoadDefectPipelineTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.survey = Path(self.tmp.name) / "survey"
        shutil.copytree(EXAMPLE, self.survey)

    def tearDown(self):
        self.tmp.cleanup()

    def run_pipeline(self):
        for name in ("prepare_manifest.py", "group_frames.py", "build_report.py"):
            result = run(ORCHESTRATOR / name, "--survey", self.survey)
            self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads((self.survey / "output" / "report.json").read_text())

    def test_every_script_has_help(self):
        scripts = list(ORCHESTRATOR.glob("*.py")) + [FRAME_VALIDATOR, CONSOLIDATION_VALIDATOR]
        for script in scripts:
            if script.name == "survey.py":
                continue
            with self.subTest(script=script.name):
                self.assertEqual(run(script, "--help").returncode, 0)

    def test_example_findings_are_valid(self):
        analysis = self.survey / "analysis"
        self.assertEqual(run(FRAME_VALIDATOR, *sorted(analysis.glob("frame_*.json"))).returncode, 0)
        frames = ["frame_000002.png", "frame_000003.png", "frame_000004.png"]
        result = run(CONSOLIDATION_VALIDATOR, analysis / "consolidated_group_001.json", "--frames", *frames)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_validator_rejects_bad_finding(self):
        bad = self.survey / "bad.json"
        bad.write_text(json.dumps({"reportable": True, "severity": "S4", "confidence": "high"}))
        self.assertEqual(run(FRAME_VALIDATOR, bad).returncode, 1)

    def test_consolidation_validator_rejects_stray_frame(self):
        path = self.survey / "analysis" / "consolidated_group_001.json"
        result = run(CONSOLIDATION_VALIDATOR, path, "--frames", "frame_000002.png")
        self.assertEqual(result.returncode, 1)

    def test_shortlist(self):
        report = self.run_pipeline()
        meta = report["survey_metadata"]
        self.assertEqual(meta["frames_in_manifest"], 8)
        self.assertEqual(meta["frames_flagged"], 4)
        self.assertEqual(meta["issues"], 2)
        self.assertFalse(meta["submitted"])
        first, second = report["issues"]
        self.assertEqual((first["severity"], first["category"]), ("S2", "Potholes"))
        self.assertEqual(len(first["all_frames"]), 3)
        self.assertEqual(second["severity"], "S3")
        self.assertIn("fixmystreet.com/report/new", first["fixmystreet_url"])
        drafts = (self.survey / "output" / "report.md").read_text()
        self.assertIn("Nothing in this file has been submitted", drafts)

    def test_missing_consolidation_falls_back(self):
        (self.survey / "analysis" / "consolidated_group_001.json").unlink()
        report = self.run_pipeline()
        self.assertEqual(report["survey_metadata"]["groups_not_consolidated"], 1)
        self.assertIn("Not consolidated", report["issues"][0]["review_note"])


if __name__ == "__main__":
    unittest.main()
