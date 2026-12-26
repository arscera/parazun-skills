#!/usr/bin/env python3
"""Mark the changed files of the Apache-2.0 skills, as section 4(b) asks.

The Apache License, Version 2.0, section 4(b) says: *you must cause any
modified files to carry prominent notices stating that You changed the
files.*

**A FILE THAT EXISTS UPSTREAM AT THE SAME PATH AND WAS CHANGED IS A MODIFIED
FILE.** A file that the collection wrote from scratch is a new file, and the
section does not reach it. The set is measured here, not typed.

The tool is idempotent. It adds the notice to a file that does not carry it,
and it leaves a file that does.

Usage:
    python3 tools/build/mark_apache_changes.py          add the notices
    python3 tools/build/mark_apache_changes.py --check  report without writing
"""
import argparse
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SRC = REPO / "tmp" / "src" / "amzn" / "selling-partner-agentic-toolkit"

# The five skills that come from the Amazon Selling Partner Agentic Toolkit,
# and the upstream path of each.
APACHE_SKILLS = {
    "amazon-listing-searchability": "skills/listing-searchability",
    "amazon-listing-buyability": "skills/listing-buyability",
    "amazon-listing-compliance": "skills/listing-compliance",
    "amazon-stockout-prevention": "skills/stockout-prevention",
    "amazon-fba-inbound": "skills/fba-inbound-management",
}

MARKER = "This file was changed."

NOTICE = """> **This file was changed.** It was adapted from the Amazon Selling
> Partner Agentic Toolkit of Amazon.com, Inc. or its affiliates, which is
> licensed under the Apache License, Version 2.0. The workflow, the steps and
> the method come from that work; the structure, the frontmatter, the
> references, the scripts and the data layer were written for this collection.
> The full text of the licence is in `licenses/Apache-2.0-amzn.txt`, and the
> notice of the upstream work is in `licenses/NOTICE-amzn.txt`.
"""


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def modified_files():
    """The files that exist upstream at the same path and were changed."""
    found = []
    for skill, upstream_path in APACHE_SKILLS.items():
        ours = REPO / "skills" / skill
        theirs = SRC / upstream_path
        if not theirs.exists():
            continue
        for path in sorted(ours.rglob("*")):
            if not path.is_file() or "__pycache__" in str(path):
                continue
            relative = path.relative_to(ours)
            upstream = theirs / relative
            if not upstream.exists():
                continue
            if digest(upstream) == digest(path):
                continue
            found.append((skill, path, relative))
    return found


def notice_span(lines: list[str]):
    """The first line of the notice block and the last line of it.

    The block is the marker line and the consecutive lines under it. A later
    quote elsewhere in the file is not part of the block.
    """
    start = None
    for index, line in enumerate(lines):
        if line.startswith("> **This file was changed.**"):
            start = index
            break
    if start is None:
        return None
    end = start
    while end + 1 < len(lines) and lines[end + 1].startswith(">"):
        end += 1
    return start, end


def without_notice(text: str) -> str:
    """The file with the notice block and the blank line under it taken out.

    The blank line belongs to the notice, so it goes with it, and the rest
    of the file compares equal before and after the notice is written.
    """
    lines = text.splitlines()
    span = notice_span(lines)
    if span is None:
        return "\n".join(lines)
    start, end = span
    rest = lines[end + 1:]
    if rest and not rest[0].strip():
        rest = rest[1:]
    return "\n".join(lines[:start] + rest)


def notice_block(text: str) -> str:
    """The notice block of the file, with one blank line under it."""
    lines = text.splitlines()
    span = notice_span(lines)
    if span is None:
        return text
    start, end = span
    tail = lines[end + 1:]
    while tail and not tail[0].strip():
        tail = tail[1:]
    block = NOTICE.splitlines()
    return "\n".join(lines[:start] + block + [""] + tail) + "\n"


def insert_notice(path: Path) -> bool:
    """Put the notice at the head of the file, under the frontmatter.

    The rest of the file must not change, and the tool checks that before it
    writes. A notice that costs the file its content is worse than no notice.
    """
    text = path.read_text(encoding="utf-8")
    if MARKER in text:
        fixed = notice_block(text)
    elif path.name == "SKILL.md" and text.startswith("---\n"):
        end = text.find("\n---\n", 3)
        if end < 0:
            raise SystemExit("the frontmatter of %s is not closed" % path)
        insert_at = end + len("\n---\n")
        fixed = text[:insert_at] + "\n" + NOTICE + text[insert_at:]
    else:
        fixed = NOTICE + "\n" + text
    if fixed == text:
        return False
    if without_notice(fixed) != without_notice(text):
        raise SystemExit("the notice would change the rest of %s" % path)
    path.write_text(fixed, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Mark the changed files of the Apache skills.")
    parser.add_argument("--check", action="store_true", help="Report without writing.")
    arguments = parser.parse_args()

    files = modified_files()
    missing = []
    added = 0
    for skill, path, relative in files:
        if arguments.check:
            if MARKER not in path.read_text(encoding="utf-8"):
                missing.append((skill, str(relative)))
            continue
        if insert_notice(path):
            added += 1

    print("the skills of the Apache-2.0 source: %d" % len(APACHE_SKILLS))
    print("the modified files of the five skills: %d" % len(files))
    for skill, path, relative in files:
        marked = MARKER in path.read_text(encoding="utf-8")
        print("   %-30s %-46s %s" % (skill, relative,
                                      "the notice is there" if marked else "NO NOTICE"))
    if arguments.check:
        print("")
        print("the files without the notice: %d" % len(missing))
        for skill, relative in missing:
            print("   %-30s %s" % (skill, relative))
        return 1 if missing else 0
    print("")
    print("the notices added: %d" % added)
    return 0


if __name__ == "__main__":
    sys.exit(main())
