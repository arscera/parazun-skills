#!/usr/bin/env python3
"""The structural check for this repository.

Checks every skill and reports the problems it finds. It exits non-zero when
it finds a problem, so it can run in CI.

Usage:
    python3 scripts/validate_skills.py
"""

from __future__ import annotations

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")

ALLOWED_TOP_LEVEL = {"name", "description", "license", "metadata", "always", "allowed-tools"}
NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_DESCRIPTION = 1024
REQUIRED_SECTIONS = [
    "## Before Starting",
    "## Workflow",
    "## Reference Routing",
    "## Output Contract",
    "## Rules",
    "## Data Sources",
    "## Quickstart",
]


def parse_frontmatter(text: str):
    """Return the frontmatter block and the body, or raise."""
    if not text.startswith("---\n"):
        raise ValueError("the file does not start with a frontmatter block")
    end = text.find("\n---\n", 3)
    if end < 0:
        raise ValueError("the frontmatter block is not closed")
    return text[4:end + 1], text[end + 5:]


def frontmatter_keys(block: str) -> list[str]:
    """The top level keys of the frontmatter block."""
    keys = []
    for line in block.splitlines():
        if not line or line.startswith((" ", "\t", "#")):
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):", line)
        if match:
            keys.append(match.group(1))
    return keys


def description_of(block: str) -> str:
    """The description value, and whether it sits on one line."""
    match = re.search(r"^description:\s*(.*)$", block, re.M)
    if not match:
        return ""
    return match.group(1).strip()


def field_of(block: str, key: str) -> str:
    """The value of one frontmatter field. A field may be nested under metadata."""
    match = re.search(r"^[ \t]*%s:[ \t]*(.*)$" % re.escape(key), block, re.M)
    if not match:
        return ""
    value = match.group(1).strip()
    if len(value) > 1 and value.startswith('"') and value.endswith('"'):
        value = value[1:-1]
    return value


def check_skill(slug: str, problems: list[str]) -> None:
    path = os.path.join(SKILLS, slug, "SKILL.md")
    if not os.path.exists(path):
        problems.append(f"{slug}: SKILL.md is missing")
        return

    text = open(path, encoding="utf-8").read()
    try:
        block, body = parse_frontmatter(text)
    except ValueError as error:
        problems.append(f"{slug}: {error}")
        return

    keys = frontmatter_keys(block)
    for key in keys:
        if key not in ALLOWED_TOP_LEVEL:
            problems.append(f"{slug}: the top level frontmatter key '{key}' is not allowed")

    name_match = re.search(r"^name:\s*(\S+)\s*$", block, re.M)
    if not name_match:
        problems.append(f"{slug}: the frontmatter has no name")
    else:
        name = name_match.group(1)
        if name != slug:
            problems.append(f"{slug}: the name '{name}' does not match the directory")
        if not NAME_PATTERN.match(name):
            problems.append(f"{slug}: the name '{name}' is not lowercase with hyphens")

    description = description_of(block)
    if not description:
        problems.append(f"{slug}: the frontmatter has no description")
    else:
        if len(description) > MAX_DESCRIPTION:
            problems.append(f"{slug}: the description is {len(description)} characters, over the {MAX_DESCRIPTION} limit")
        if description.startswith(">") or description.startswith("|"):
            problems.append(f"{slug}: the description is a block scalar. A line based parser cannot read it")
        if ": " in description:
            problems.append(f"{slug}: the description carries a mid value colon. The YAML block will not parse")
        if description.startswith('"') and description.endswith('"') and description.count('"') > 2:
            if '\\"' in description:
                problems.append(f"{slug}: the description has an escaped quote. Keep it free of quotes")
        if not (description.startswith('"') and description.endswith('"')):
            problems.append(f"{slug}: the description is not quoted. Quote it so the colon rule is safe")

    for key in ("source_repo", "source_skill", "source_license", "target_customer"):
        if key not in block:
            problems.append(f"{slug}: the frontmatter has no {key}. Every skill names its source")

    for section in REQUIRED_SECTIONS:
        if section not in body:
            problems.append(f"{slug}: the body has no '{section}' section")

    for link in re.findall(r"\]\((references/[^)]+)\)", body):
        target = os.path.join(SKILLS, slug, link)
        if not os.path.exists(target):
            problems.append(f"{slug}: the reference link '{link}' points at a file that does not exist")

    for link in re.findall(r"\]\(\.\./([^)]+)/SKILL\.md\)", body):
        target = os.path.join(SKILLS, link, "SKILL.md")
        if not os.path.exists(target):
            problems.append(f"{slug}: the cross skill link '../{link}/SKILL.md' points at a skill that does not exist")

    scripts = re.findall(r"scripts/([a-z0-9_]+\.py)", body)
    for script in sorted(set(scripts)):
        target = os.path.join(SKILLS, slug, "scripts", script)
        if not os.path.exists(target):
            problems.append(f"{slug}: the quickstart names 'scripts/{script}' and the file does not exist")

    evals_path = os.path.join(SKILLS, slug, "evals", "evals.json")
    if not os.path.exists(evals_path):
        problems.append(f"{slug}: evals/evals.json is missing")
    else:
        try:
            evals = json.load(open(evals_path, encoding="utf-8"))
        except ValueError as error:
            problems.append(f"{slug}: evals/evals.json is not valid JSON: {error}")
            evals = []
        if not isinstance(evals, list) or not evals:
            problems.append(f"{slug}: evals/evals.json is empty")
        for index, item in enumerate(evals, start=1):
            for field in ("id", "prompt", "expected_output", "assertions"):
                if field not in item:
                    problems.append(f"{slug}: eval {index} has no '{field}'")
            if not item.get("assertions"):
                problems.append(f"{slug}: eval {index} has no assertions")


def main() -> int:
    if not os.path.isdir(SKILLS):
        print("ERROR: the skills folder is missing")
        return 1
    slugs = sorted(
        name for name in os.listdir(SKILLS)
        if os.path.isdir(os.path.join(SKILLS, name))
    )
    problems: list[str] = []
    for slug in slugs:
        check_skill(slug, problems)

    print(f"Checked {len(slugs)} skills.")
    if problems:
        print("")
        for problem in problems:
            print(f"FAIL {problem}")
        print("")
        print(f"{len(problems)} problem(s).")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
