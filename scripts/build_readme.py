#!/usr/bin/env python3
"""Build the tables of the README from the skill files and the universe.

The README names every skill, what it does, where it came from, and the
license of the source it came from. It is built from the tree and from the
universe, so a skill name, a description, a source and a link are never typed
by hand.

Usage:
    python3 scripts/build_readme.py            write the tables into README.md
    python3 scripts/build_readme.py --check    check the tables, build nothing
"""

from __future__ import annotations

import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SKILLS = os.path.join(REPO, "skills")
README = os.path.join(REPO, "README.md")

sys.path.insert(0, os.path.join(REPO, "tools", "build"))
from build_attribution import LICENCE_FILE, MARKED, copyright_of, licence_of  # noqa: E402

BEGIN_SKILLS = "<!-- BEGIN: the skills table -->"
END_SKILLS = "<!-- END: the skills table -->"
BEGIN_ATTRIBUTION = "<!-- BEGIN: the attribution -->"
END_ATTRIBUTION = "<!-- END: the attribution -->"

# The number of shipped skills. The prose of the README carries the token, so
# the count in the prose and the count in the tree cannot drift apart.
COUNT_TOKEN = "{{SKILL_COUNT}}"

# The width of the description cell. The description is cut at a word boundary.
WIDTH = 200


def frontmatter(text: str) -> str:
    """The frontmatter block of a skill file."""
    if not text.startswith("---\n"):
        raise ValueError("the file does not start with a frontmatter block")
    end = text.find("\n---\n", 3)
    if end < 0:
        raise ValueError("the frontmatter block is not closed")
    return text[4:end + 1]


def field(block: str, key: str) -> str:
    """The value of one frontmatter field. A field may be nested under metadata."""
    match = re.search(r"^[ \t]*%s:[ \t]*(.*)$" % re.escape(key), block, re.M)
    if not match:
        return ""
    value = match.group(1).strip()
    if len(value) > 1 and value.startswith('"') and value.endswith('"'):
        value = value[1:-1]
    return value


def shorten(text: str, width: int = WIDTH) -> str:
    """The description, cut at a word boundary."""
    if len(text) <= width:
        return text
    cut = text[:width].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "…"



def upstream_url(repo: str, source: str) -> str:
    """The address of the upstream workflow, built from its repository and path."""
    if not repo:
        return ""
    if source and source != ".":
        return "https://github.com/%s/tree/main/%s" % (repo, source)
    return "https://github.com/%s" % repo


def skills() -> list[dict]:
    """Every shipped skill, with the fields the tables need."""
    table = []
    for slug in sorted(os.listdir(SKILLS)):
        path = os.path.join(SKILLS, slug, "SKILL.md")
        if not os.path.isdir(os.path.join(SKILLS, slug)) or not os.path.exists(path):
            continue
        block = frontmatter(open(path, encoding="utf-8").read())
        row = {
            "slug": slug,
            "name": field(block, "name"),
            "description": field(block, "description"),
            "repo": field(block, "source_repo"),
            "source": field(block, "source_skill"),
            "url": upstream_url(field(block, "source_repo"), field(block, "source_skill")),
            "licence": field(block, "source_license"),
        }
        missing = [key for key in ("name", "description", "repo", "source", "url", "licence") if not row[key]]
        if missing:
            print("FAIL %s: the frontmatter has no %s" % (slug, ", ".join(missing)))
            raise SystemExit(1)
        table.append(row)
    return table


def skills_table(table: list[dict]) -> str:
    """The table of the skills, with the link to the original workflow."""
    lines = ["| The skill | What it does | The original workflow |", "| --- | --- | --- |"]
    for row in table:
        if row["source"] and row["source"] != ".":
            original = "[%s](%s)" % (row["source"], row["url"])
        else:
            original = "[the repository](%s)" % row["url"]
        lines.append("| [%s](skills/%s/) | %s | %s |" % (
            row["slug"], row["slug"], shorten(row["description"]), original))
    return "\n".join(lines)


def attribution(table: list[dict]) -> str:
    """The attribution the licences require: each source, its licence and its copyright."""
    per_repo: dict[str, list[dict]] = {}
    for row in table:
        per_repo.setdefault(row["repo"], []).append(row)

    lines = []
    lines.append("| The source | The license | The copyright |")
    lines.append("| --- | --- | --- |")
    for repo in sorted(per_repo, key=lambda r: (-len(per_repo[r]), r)):
        licence_file, notice_file = LICENCE_FILE.get(repo, ("", None))
        text = "[`licenses/%s`](licenses/%s)" % (licence_file, licence_file)
        if notice_file:
            text += ", [`licenses/%s`](licenses/%s)" % (notice_file, notice_file)
        lines.append("| [%s](https://github.com/%s) | %s — %s | %s |" % (
            repo, repo, licence_of(repo), text, copyright_of(repo)))
    return "\n".join(lines).rstrip()


def replace(text: str, block: str, begin: str, end: str, label: str) -> str:
    """Put the block between the markers, or fail when a marker is missing."""
    if begin not in text or end not in text:
        print("FAIL README.md does not carry the markers of %s" % label)
        raise SystemExit(1)
    head, rest = text.split(begin, 1)
    _, tail = rest.split(end, 1)
    return "%s%s\n\n%s\n\n%s" % (head, begin, block, end) + tail


def relative_links(text: str) -> list[str]:
    """The links of the README that point at a file of this repository."""
    links = []
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        links.append(target.split("#")[0])
    return links


def check_links(text: str) -> list[str]:
    """The problems with the links of the README."""
    problems = []
    for target in relative_links(text):
        if not target:
            continue
        if not os.path.exists(os.path.join(REPO, target)):
            problems.append("the link points at a file that does not exist: %s" % target)
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the tables of the README.")
    parser.add_argument("--check", action="store_true",
                        help="check the tables against the tree, and write nothing")
    arguments = parser.parse_args()

    if not os.path.exists(README):
        print("FAIL README.md is missing")
        return 1

    table = skills()
    blocks = {
        (BEGIN_SKILLS, END_SKILLS): skills_table(table),
        (BEGIN_ATTRIBUTION, END_ATTRIBUTION): attribution(table),
    }
    current = open(README, encoding="utf-8").read()

    if arguments.check:
        problems = []
        for (begin, end), block in blocks.items():
            if begin not in current or end not in current:
                problems.append("README.md does not carry the markers of %s" % begin)
                continue
            _, rest = current.split(begin, 1)
            existing, _ = rest.split(end, 1)
            if existing.strip() != block.strip():
                problems.append("the block of %s does not match the tree" % begin)
        if COUNT_TOKEN in current:
            problems.append("README.md still carries the token of the skill count")
        problems.extend(check_links(current))
        if problems:
            print("")
            for problem in problems:
                print("FAIL %s" % problem)
            print("")
            print("     run python3 scripts/build_readme.py")
            return 1
        print("The tables of README.md match the tree.")
        return 0

    updated = current
    for (begin, end), block in blocks.items():
        updated = replace(updated, block, begin, end, begin)
    updated = updated.replace(COUNT_TOKEN, str(len(table)))

    if updated == current:
        print("The tables of README.md already match the tree.")
        return 0
    open(README, "w", encoding="utf-8").write(updated)
    print("skills in the tables: %d" % len(table))
    print("marked files of the Apache skills: %d" % len(MARKED))
    print("wrote README.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
