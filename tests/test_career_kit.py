#!/usr/bin/env python3
"""
tests/test_career_kit.py

Checks for the career kit: the public CV checker passes on the fictional
example, catches injected problems, and the example's private details never
reach the public files.

Requires Python 3.9+ and the standard library only.

Example:
    python3 -m unittest discover -s tests
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CHECKER = REPO / "skills" / "career-kit" / "public-web-cv" / "scripts" / "check_web_cv.py"
FOLDER = REPO / "examples" / "career-kit" / "career-folder"
WEB = FOLDER / "00_Master" / "web"
DENY = FOLDER / "99_Admin" / "public-web-denylist.txt"
SITE_ARGS = [
    "--site", "https://alex.example.com",
    "--profile", "https://profiles.example.com/alex-example",
    "--profile", "https://code.example.org/alex-example",
    "--project-prefix", "https://alex.example.com/#projects/",
    "--deny-file", str(DENY),
]


def check(web_dir):
    """Run the checker on a folder and return the completed process."""
    return subprocess.run(
        [sys.executable, str(CHECKER), str(web_dir), *SITE_ARGS], capture_output=True, text=True
    )


class PublicWebCvCheckerTest(unittest.TestCase):
    def test_help(self):
        result = subprocess.run([sys.executable, str(CHECKER), "--help"], capture_output=True)
        self.assertEqual(result.returncode, 0)

    def test_example_passes(self):
        result = check(WEB)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertNotIn("WARNING", result.stdout)

    def test_injected_problems_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            web = Path(tmp) / "web"
            shutil.copytree(WEB, web)
            with open(web / "cv.md", "a", encoding="utf-8") as f:
                f.write("\n- Saved 40000 a year on Tidewater. Contact alex@example.com; open to new roles.\n")
            result = check(web)
            self.assertEqual(result.returncode, 1)
            for expected in ("email address", "deny-listed term", "banned phrase", "no expected/realised label"):
                self.assertIn(expected, result.stdout)

    def test_llms_fact_missing_from_cv_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            web = Path(tmp) / "web"
            shutil.copytree(WEB, web)
            llms = web / "llms.txt"
            llms.write_text(llms.read_text(encoding="utf-8").replace(
                "Senior Data Engineer at Contoso Retail.", "Senior Data Engineer at Contoso Retail, leading 12 people."))
            result = check(web)
            self.assertEqual(result.returncode, 1)
            self.assertIn("'12' not in cv.md", result.stdout)

    def test_private_details_stay_private(self):
        public = " ".join(p.read_text(encoding="utf-8") for p in WEB.iterdir() if p.name != "decisions.md")
        for private in ("01632", "alex@example.com", "Tidewater", "on-call", "referee", "20%"):
            self.assertNotIn(private, public)


if __name__ == "__main__":
    unittest.main()
