#!/usr/bin/env python3
"""
check_web_cv.py

Read-only checker for the public CV files written by the public-web-cv skill
(cv.md, llms.txt, person.jsonld). It checks:

- structure: required cv.md sections, experience heading format, a
  "Last updated" line, the llms.txt format (llmstxt.org);
- consistency: every link, number and date in llms.txt and every name, title,
  skill and profile in person.jsonld also appears in cv.md;
- public safety: email addresses, phone numbers, UK postcodes, job-seeking
  and personal-terms phrases, deny-listed confidential terms, and savings
  quoted with a figure but no expected/realised label.

It never modifies files. Exit status: 0 no errors, 1 errors found, 2 bad input.
Requires Python 3.9+ and the standard library only.

Example:
    python3 scripts/check_web_cv.py 00_Master/web \\
        --site https://example.com \\
        --profile https://www.linkedin.com/in/example/ --profile https://github.com/example \\
        --project-prefix https://example.com/#projects/ \\
        --deny-file 99_Admin/public-web-denylist.txt
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_CV_SECTIONS = ["Experience", "Selected projects", "Education", "Skills", "Links"]
REPO_HOSTS = ("https://github.com/", "https://gitlab.com/", "https://codeberg.org/", "https://bitbucket.org/")

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"(\+\d{1,3}[\s-]?\(?\d{2,5}\)?[\s-]?\d{3,4}[\s-]?\d{3,4}|\b0\d{3,4}[\s-]?\d{3}[\s-]?\d{3,4}\b)")
UK_POSTCODE = re.compile(r"\b[A-Z]{1,2}\d[A-Z\d]?\s+\d[A-Z]{2}\b")
BANNED = [
    r"salary", r"notice period", r"\bvisa\b", r"right to work", r"sponsorship",
    r"\breferees?\b", r"references available", r"date of birth", r"\bD\.?O\.?B\b",
    r"open to (new )?(roles|opportunities|offers)", r"looking for (a |my )?(new )?(role|position|job)",
    r"job[- ]search", r"available (immediately|for (hire|new roles))", r"seeking (a |new )?(role|position)",
    r"01_Applications", r"_tracker",
]
SAVING = re.compile(r"\bsav(e|es|ed|ing|ings)\b", re.I)
SAVING_LABEL = re.compile(r"\b(expected|projected|estimated|forecast|target|realised|realized|delivered|achieved|measured)\b", re.I)
HAS_FIGURE = re.compile(r"[£$€]|\d")


def norm(text: str) -> str:
    """Lower-case and collapse whitespace so phrase matching ignores line wraps."""
    return re.sub(r"\s+", " ", text).strip().lower()


def section_name(lines: list[str], idx: int) -> str | None:
    """Return the name of the `##` section containing line idx, if any."""
    for line in reversed(lines[:idx]):
        if line.startswith("## "):
            return line[3:].strip()
    return None


def section_text(lines: list[str], name: str) -> str:
    """Return the body of the `##` section with the given name."""
    out, on = [], False
    for line in lines:
        if line.startswith("## "):
            on = line[3:].strip() == name
            continue
        if on:
            out.append(line)
    return "\n".join(out)


def check_cv(cv: str, project_prefix: str | None, errors: list, warnings: list) -> str | None:
    """
    Structural checks on cv.md.

    Returns:
        The H1 text, or None if missing.
    """
    lines = cv.splitlines()
    h1 = next((line[2:].strip() for line in lines if line.startswith("# ")), None)
    if not h1:
        errors.append("cv.md: no H1 name line")
    for sec in REQUIRED_CV_SECTIONS:
        if not re.search(rf"^##\s+{re.escape(sec)}\s*$", cv, re.M):
            errors.append(f"cv.md: missing section '## {sec}'")
    if not re.search(r"^Last updated: \d{4}-\d{2}-\d{2}\s*$", cv, re.M):
        errors.append("cv.md: missing 'Last updated: YYYY-MM-DD' line")
    for i, line in enumerate(lines):
        if line.startswith("### ") and section_name(lines, i) == "Experience":
            if "," not in line:
                errors.append(f"cv.md line {i + 1}: experience heading should be '### Title, Organisation'")
            following = next((x for x in lines[i + 1:] if x.strip()), "")
            if "·" not in following:
                errors.append(f"cv.md line {i + 1}: experience heading not followed by a 'dates · location' line")
    for url in re.findall(r"\]\((\S+?)\)", section_text(lines, "Selected projects")):
        on_site = bool(project_prefix) and url.startswith(project_prefix)
        if not on_site and not url.startswith(REPO_HOSTS):
            warnings.append(f"cv.md: project link is neither a site project link nor a repository: {url}")
    return h1


def check_llms(llms: str, cv: str, h1: str | None, site: str | None, errors: list) -> None:
    """Check llms.txt format and its consistency with cv.md."""
    body = [line for line in llms.splitlines() if line.strip()]
    if not body or not body[0].startswith("# "):
        errors.append("llms.txt: first line must be an H1")
    elif h1 and norm(body[0][2:]) != norm(h1):
        errors.append("llms.txt: H1 differs from cv.md H1")
    if len(body) < 2 or not body[1].startswith(">"):
        errors.append("llms.txt: H1 must be followed by a '>' blockquote summary")
    if not any(line.startswith("## ") for line in body):
        errors.append("llms.txt: no '##' sections")
    for line in body:
        if line.startswith("- ") and not re.match(r"^- \[[^\]]+\]\(\S+\)(:.*)?$", line):
            errors.append(f"llms.txt: list item not in '- [name](url): notes' form: {line[:60]}")
    cvn = norm(cv)
    for url in re.findall(r"\]\((\S+?)\)", llms):
        bare = url.rstrip("/")
        if bare.endswith(("/cv", "/cv.md", "/llms.txt")) or (site and bare == site.rstrip("/")):
            continue
        if url.lower() not in cvn:
            errors.append(f"llms.txt: link not in cv.md: {url}")
    text = re.sub(r"\]\(\S+?\)", "]", llms)  # ignore numbers inside URLs
    for num in sorted(set(re.findall(r"\b\d[\d,.]*\b", text))):
        if num.lower() not in cvn:
            errors.append(f"llms.txt: number or date '{num}' not in cv.md")


def check_jsonld(raw: str, cv: str, site: str | None, profiles: list[str], errors: list, warnings: list) -> None:
    """Check person.jsonld shape and its consistency with cv.md."""
    try:
        data = json.loads(raw)
    except ValueError as exc:
        errors.append(f"person.jsonld: invalid JSON ({exc})")
        return
    if not isinstance(data, dict):
        errors.append("person.jsonld: top level must be an object")
        return
    if data.get("@context") not in ("https://schema.org", "https://schema.org/", "http://schema.org"):
        errors.append("person.jsonld: @context must be https://schema.org")
    if data.get("@type") != "Person":
        errors.append("person.jsonld: @type must be Person")
    for key in ("name", "url", "jobTitle", "sameAs"):
        if not data.get(key):
            errors.append(f"person.jsonld: missing {key}")
    if site and data.get("url", "").rstrip("/") != site.rstrip("/"):
        errors.append(f"person.jsonld: url should be {site}")
    same = data.get("sameAs") or []
    for profile in profiles:
        if profile not in same:
            errors.append(f"person.jsonld: sameAs missing {profile}")
    for key in ("email", "telephone", "address", "birthDate", "nationality"):
        if key in data:
            errors.append(f"person.jsonld: must not contain {key}")
    if "worksFor" in data:
        warnings.append("person.jsonld: worksFor present - confirm the user approved it this run")

    facts = [data.get("name"), data.get("jobTitle")]
    works = data.get("worksFor")
    facts += [w.get("name") for w in (works if isinstance(works, list) else [works]) if isinstance(w, dict)]
    alumni = data.get("alumniOf") or []
    alumni = alumni if isinstance(alumni, list) else [alumni]
    facts += [a.get("name") if isinstance(a, dict) else a for a in alumni]
    knows = data.get("knowsAbout") or []
    facts += knows if isinstance(knows, list) else [knows]
    facts += same if isinstance(same, list) else [same]
    cvn = norm(cv)
    for fact in facts:
        if isinstance(fact, str) and fact and norm(fact) not in cvn:
            errors.append(f"person.jsonld: '{fact}' not found in cv.md")


def safety_scan(name: str, text: str, deny: list[str], allow_email: str | None, errors: list, warnings: list) -> None:
    """Apply the public-safety filter to one file's text."""
    for match in EMAIL.findall(text):
        if match.lower() != (allow_email or "").lower():
            errors.append(f"{name}: email address present")
    if PHONE.search(text):
        errors.append(f"{name}: possible phone number")
    if UK_POSTCODE.search(text):
        errors.append(f"{name}: possible postcode (home address)")
    for pattern in BANNED:
        if re.search(pattern, text, re.I):
            errors.append(f"{name}: banned phrase matching /{pattern}/")
    low = text.lower()
    for n, term in enumerate(deny, start=1):
        if re.search(rf"(?<![\w-]){re.escape(term.lower())}(?![\w-])", low):
            # Report the entry number, not the term, so logs stay harmless.
            errors.append(f"{name}: deny-listed term found (entry #{n})")
    for i, line in enumerate(text.splitlines(), start=1):
        if SAVING.search(line) and HAS_FIGURE.search(line) and not SAVING_LABEL.search(line):
            warnings.append(f"{name} line {i}: saving with a figure but no expected/realised label")


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point. Returns the process exit status."""
    ap = argparse.ArgumentParser(description="Check public CV files (cv.md, llms.txt, person.jsonld). Read-only.")
    ap.add_argument("web_dir", help="folder holding cv.md, llms.txt and person.jsonld")
    ap.add_argument("--site", help="the site's base URL, e.g. https://example.com")
    ap.add_argument("--profile", action="append", default=[], metavar="URL",
                    help="a profile URL that must appear in sameAs (repeatable)")
    ap.add_argument("--project-prefix", help="allowed prefix for on-site project links")
    ap.add_argument("--deny-file", help="text file with one confidential term per line (# comments allowed)")
    ap.add_argument("--allow-email", help="a public email alias the user approved, if any")
    ap.add_argument("--json", action="store_true", help="print results as JSON")
    args = ap.parse_args(argv)

    web = Path(args.web_dir)
    files = {n: web / n for n in ("cv.md", "llms.txt", "person.jsonld")}
    missing = [n for n, p in files.items() if not p.is_file()]
    if missing:
        print(f"missing files: {', '.join(missing)}", file=sys.stderr)
        return 2
    deny: list[str] = []
    if args.deny_file:
        deny_path = Path(args.deny_file)
        if not deny_path.is_file():
            print(f"deny file not found: {deny_path}", file=sys.stderr)
            return 2
        deny = [
            line.strip()
            for line in deny_path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]

    text = {n: p.read_text(encoding="utf-8") for n, p in files.items()}
    errors: list[str] = []
    warnings: list[str] = []
    h1 = check_cv(text["cv.md"], args.project_prefix, errors, warnings)
    check_llms(text["llms.txt"], text["cv.md"], h1, args.site, errors)
    check_jsonld(text["person.jsonld"], text["cv.md"], args.site, args.profile, errors, warnings)
    for name, body in text.items():
        safety_scan(name, body, deny, args.allow_email, errors, warnings)
    if not deny:
        warnings.append("no deny file given: confidential-name scan skipped")
    if not args.site:
        warnings.append("no --site given: site URL checks skipped")

    if args.json:
        print(json.dumps({"ok": not errors, "errors": errors, "warnings": warnings}, indent=2))
    else:
        for e in errors:
            print(f"ERROR   {e}")
        for w in warnings:
            print(f"WARNING {w}")
        print("OK" if not errors else f"{len(errors)} error(s)")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
