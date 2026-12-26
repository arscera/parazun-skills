#!/usr/bin/env python3
"""Write the source fields of every skill from the universe.

The universe names the repository, the upstream path and the license of every
skill that was found. The frontmatter of a skill carries the same three facts,
and this tool writes them from the universe, so **a source is never typed by
hand**.

The three fields are:

    source_repo     the repository the workflow came from
    source_skill    the path of the workflow inside that repository
    source_license  the license of that repository

Usage:
    python3 tools/build/build_sources.py            write the three fields
    python3 tools/build/build_sources.py --check    check them, write nothing

The tool writes the fields in place and leaves the rest of the frontmatter
and the body of the skill untouched.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SKILLS = os.path.join(REPO, "skills")
PROVENANCE = os.path.join(REPO, "tools", "provenance")

FIELDS = ("source_repo", "source_skill", "source_license")

sys.path.insert(0, HERE)
from build_attribution import licence_of  # noqa: E402  (the owner of the licence)


def universe_rows() -> dict:
    """The universe, keyed by the name the skill ships under."""
    data = json.load(open(os.path.join(PROVENANCE, "universe.json"), encoding="utf-8"))
    return {row["shipped_as"]: row for row in data["universe"] if row.get("shipped_as")}


def expected(row: dict) -> dict:
    """The three fields of one skill, from the universe."""
    repo = row["repo"]
    path = (row.get("skillpath") or "").strip()
    if not path:
        path = "."
    return {
        "source_repo": repo,
        "source_skill": path,
        "source_license": licence_of(repo),
    }


def split_frontmatter(text: str) -> tuple[str, str]:
    """The frontmatter block and the body of a skill file."""
    if not text.startswith("---\n"):
        raise ValueError("the file does not start with a frontmatter block")
    end = text.find("\n---\n", 3)
    if end < 0:
        raise ValueError("the frontmatter block is not closed")
    return text[4:end + 1], text[end + 5:]


def field_of(block: str, key: str) -> str:
    """The value of one frontmatter field."""
    match = re.search(r"^[ \t]*%s:[ \t]*(.*)$" % re.escape(key), block, re.M)
    if not match:
        return ""
    return match.group(1).strip()


def write_fields(block: str, values: dict) -> str:
    """Put the four fields into the frontmatter block."""
    lines = block.splitlines()
    out = []
    metadata_at = None
    for line in lines:
        if re.match(r"^metadata:[ \t]*$", line):
            metadata_at = len(out)
        out.append(line)

    if metadata_at is None:
        # A skill with no metadata block gets one.
        out.append("metadata:")
        metadata_at = len(out) - 1

    # The fields that are already there are rewritten in place, so the order of
    # the frontmatter of a skill does not move.
    seen = set()
    for index, line in enumerate(out):
        for key in FIELDS:
            if re.match(r"^[ \t]*%s:" % re.escape(key), line):
                out[index] = "  %s: %s" % (key, values[key])
                seen.add(key)

    # A field that is missing is added at the end of the metadata block.
    missing = [key for key in FIELDS if key not in seen]
    if missing:
        insert_at = metadata_at + 1
        for index in range(metadata_at + 1, len(out)):
            if not out[index].startswith((" ", "\t")):
                insert_at = index
                break
        else:
            insert_at = len(out)
        for offset, key in enumerate(missing):
            out.insert(insert_at + offset, "  %s: %s" % (key, values[key]))

    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the source fields of every skill.")
    parser.add_argument("--check", action="store_true",
                        help="check the fields against the universe, and write nothing")
    arguments = parser.parse_args()

    rows = universe_rows()
    problems = []
    changed = 0

    for slug in sorted(os.listdir(SKILLS)):
        path = os.path.join(SKILLS, slug, "SKILL.md")
        if not os.path.isdir(os.path.join(SKILLS, slug)) or not os.path.exists(path):
            continue
        row = rows.get(slug)
        if not row:
            problems.append("%s: the universe does not name it" % slug)
            continue

        text = open(path, encoding="utf-8").read()
        block, body = split_frontmatter(text)
        values = expected(row)

        current = {key: field_of(block, key) for key in FIELDS}
        if current != values:
            if arguments.check:
                for key in FIELDS:
                    if current[key] != values[key]:
                        problems.append("%s: %s is %r and the universe says %r"
                                        % (slug, key, current[key], values[key]))
            else:
                updated = "---\n%s\n---\n%s" % (write_fields(block, values), body)
                open(path, "w", encoding="utf-8").write(updated)
                changed += 1
                print("%-38s %s" % (slug, ", ".join(
                    "%s: %s -> %s" % (key, current[key] or "(none)", values[key])
                    for key in FIELDS if current[key] != values[key])))

    if arguments.check:
        if problems:
            print("")
            for problem in problems:
                print("FAIL %s" % problem)
            print("")
            print("%d problem(s)." % len(problems))
            return 1
        print("Every skill names its source the way the universe says.")
        return 0

    print("")
    print("skills written: %d" % changed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
