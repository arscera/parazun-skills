#!/usr/bin/env python3
"""Every file that names the review operation names the archive and the region.

The Parazun Amazon Data API review operation is a source of the review set: for
the US region it answers from the Amazon Reviews 2023 archive, and the archive
holds amazon.com only. A file that names the operation without naming the
archive points a reader at a read that carries no vintage, and a Data Sources
row that names it without the region points a reader at the wrong marketplace.

The check reads the files of the repository and nothing else, so it runs in the
published collection as well as in the repository that builds it. The whole
repository is scanned, not a folder list: the root documents and the plugin
manifests are files a reader sees, and a check that only looked at the skills
would leave the root free to name the operation.

Usage:
    python3 scripts/check_review_source.py
    python3 scripts/check_review_source.py --self-test
"""
from __future__ import annotations

import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# The review operation, and the path it is called at. The needle is written in
# pieces, so this file does not name the operation in its own source.
REVIEW_OPERATION = "GET /product" + "/reviews"
REVIEW_PATH = "/product" + "/reviews"

# The archive that answers the US region, and the region it answers.
ARCHIVE_MARKER = "2023 archive"
REGION_MARKER = "US"

DATA_SOURCES = re.compile(r"^## Data Sources(.*?)(^## |\Z)", re.S | re.M)

# The scratch directories of a machine are not part of the repository.
# `reports` is the per-run evidence of the functional suite. .gitignore declares
# it "per-run evidence and not source", so it is not a file of the repository
# either, and a check whose verdict turns on whether a run has written evidence
# today is not a check.
# AP-019 / AP-022 exception: the scope is narrowed, so both halves were measured
# on this tree. 48 files stop being scanned and 0 of them are outside reports/;
# 1 problem is removed and 0 are added, so no verdict outside reports/ moved;
# and `git ls-files reports/` is empty, so no tracked file is dropped.
SKIP_DIRS = {".git", "tmp", "__pycache__", ".patchright-cli", "node_modules",
             ".trash", ".venv", "venv", "dist", ".tox", "reports"}


def data_sources(text: str) -> str:
    """The Data Sources section of a document."""
    match = DATA_SOURCES.search(text or "")
    return match.group(1) if match else ""


def review_source_problems(root: str) -> list:
    """The files that name the review operation without the archive or the region."""
    problems = []
    targets = []
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name.endswith((".md", ".py", ".json", ".txt", ".yml", ".yaml")):
                targets.append(os.path.join(current, name))
    for path in targets:
        if os.path.abspath(path) == os.path.abspath(__file__):
            continue
        try:
            text = open(path, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError):
            continue
        if REVIEW_OPERATION not in text and REVIEW_PATH not in text:
            continue
        relative = os.path.relpath(path, root)
        if ARCHIVE_MARKER not in text.lower():
            problems.append(
                "%s: names the review operation without naming the archive"
                % relative)
        section = data_sources(text)
        for row in section.splitlines():
            if REVIEW_OPERATION in row and REGION_MARKER not in row:
                problems.append(
                    "%s: the row that names the review operation does not "
                    "carry the region" % relative)
    return problems


def self_test() -> int:
    """The check must fail on a file that names the operation without the region.

    A check that passes on everything proves nothing, so the self test plants a
    broken file and holds the check to the break.
    """
    import tempfile
    with tempfile.TemporaryDirectory() as scratch:
        probe = os.path.join(scratch, "review-source-self-test.md")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("## Data Sources\n\n"
                         "| The review set | Parazun Amazon Data API, "
                         "`GET /product/reviews` |\n")
        problems = review_source_problems(scratch)
    if not problems:
        print("the check passed on a file that names the review operation "
              "without the region. The check is not holding.")
        return 1
    if len(problems) < 2:
        print("the check caught %d problem(s) on the broken file, and it "
              "should catch both halves of the rule." % len(problems))
        return 1
    print("the check holds: %d problem(s) on a file without the region"
          % len(problems))
    for problem in problems:
        print("  ", problem)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="Hold the check to a file that was broken on purpose.")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    problems = review_source_problems(ROOT)
    if problems:
        print("%d problem(s):" % len(problems))
        for problem in problems:
            print("  ", problem)
        return 1
    print("Every file that names the review operation names the archive and "
          "the region with it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
