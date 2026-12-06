#!/usr/bin/env python3
"""
tests/test_skills.py

Structural checks for every skill in skills/:

- SKILL.md exists and starts with YAML frontmatter holding `name` and
  `description`;
- `name` matches the folder name and uses lowercase letters, digits and hyphens;
- the description is present and under 1024 characters;
- every relative Markdown link and every `scripts/` or `references/` path
  mentioned in a skill's Markdown files (other than its CHANGELOG) exists;
- every "<name> skill" mentioned refers to a skill in this repository.

Frontmatter is parsed with a small built-in reader so the check needs only
the standard library.

Example:
    python3 -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"

LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
LOCAL_PATH = re.compile(r"(?<![\w/.-])((?:scripts|references|assets|agents|evals|templates|examples)/[\w./-]+\.\w+)")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
SKILL_MENTION = re.compile(r"\b([a-z0-9]+(?:-[a-z0-9]+)+) skill\b")


def skill_dirs():
    """Return every folder under skills/ that contains a SKILL.md, at any depth."""
    return sorted(p.parent for p in SKILLS_DIR.rglob("SKILL.md"))


def read_frontmatter(text):
    """
    Read simple `key: value` pairs from a leading YAML frontmatter block.

    Returns:
        Dict of top-level keys to raw string values, or None if absent.
    """
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip("\"'")
    return fields


class SkillStructureTest(unittest.TestCase):
    def test_found_skills(self):
        self.assertTrue(skill_dirs(), "no skills found")

    def test_frontmatter(self):
        for folder in skill_dirs():
            with self.subTest(skill=folder.name):
                meta = read_frontmatter((folder / "SKILL.md").read_text(encoding="utf-8"))
                self.assertIsNotNone(meta, "missing frontmatter")
                self.assertEqual(meta.get("name"), folder.name)
                self.assertRegex(meta["name"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertTrue(meta.get("description"), "missing description")
                self.assertLess(len(meta["description"]), 1024)

    def test_local_references_exist(self):
        for folder in skill_dirs():
            for md in folder.rglob("*.md"):
                if md.name == "CHANGELOG.md":
                    continue  # history may name files that have since been removed
                text = md.read_text(encoding="utf-8")
                prose = CODE.sub("", text)  # links inside code are templates, not references
                targets = set(LINK.findall(prose)) | set(LOCAL_PATH.findall(text))
                for target in targets:
                    if "://" in target or target.startswith("mailto:") or "<" in target:
                        continue
                    candidates = [md.parent / target, folder / target]
                    with self.subTest(file=str(md.relative_to(REPO)), target=target):
                        self.assertTrue(any(c.exists() for c in candidates), f"dangling: {target}")

    def test_skill_mentions_resolve(self):
        names = {p.name for p in skill_dirs()}
        for folder in skill_dirs():
            for md in folder.rglob("*.md"):
                for name in SKILL_MENTION.findall(md.read_text(encoding="utf-8")):
                    with self.subTest(file=str(md.relative_to(REPO)), mention=name):
                        self.assertIn(name, names)


if __name__ == "__main__":
    unittest.main()
