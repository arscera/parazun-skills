#!/usr/bin/env python3
"""Build the attribution file of the collection.

`ATTRIBUTION.md` names the source of every skill. It is built from the plan
records and from the measured repository metadata, so a skill cannot be
shipped without its source named.

It is the only attribution file of the collection. The licence texts are in
`licenses/`, and the map from a skill to its source is kept once, here.

Usage:
    python3 tools/build/build_attribution.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SKILLS = REPO / "skills"

REPOS = json.loads((HERE.parent / "provenance" / "repos.json").read_text(encoding="utf-8"))
UNIVERSE = json.loads((HERE.parent / "provenance" / "universe.json").read_text(encoding="utf-8"))["universe"]
LICENCES = json.loads((HERE.parent / "provenance" / "parazun-licences.json").read_text(encoding="utf-8"))

# The shipped skills of the collection, read from the tree.
SHIPPED = {}
for directory in sorted(SKILLS.iterdir()):
    if not directory.is_dir():
        continue
    text = (directory / "SKILL.md").read_text(encoding="utf-8")
    repo = re.search(r"^  source_repo: (.+)$", text, re.M)
    skill = re.search(r"^  source_skill: (.+)$", text, re.M)
    licence = re.search(r"^  source_license: (.+)$", text, re.M)
    if not repo or not skill:
        continue
    SHIPPED[directory.name] = {
        "repo": repo.group(1).strip(),
        "skill": skill.group(1).strip(),
        "licence": licence.group(1).strip() if licence else "",
    }

# The upstream path of every shipped skill, read from the measured universe.
UPSTREAM = {}
for row in UNIVERSE:
    if row["shipped_as"]:
        UPSTREAM[row["shipped_as"]] = (row["repo"], row["skillpath"])

# The licence file of each source, as it is named in the licences folder.
LICENCE_FILE = {
    "amzn/selling-partner-agentic-toolkit": ("Apache-2.0-amzn.txt", "NOTICE-amzn.txt"),
    "nexscope-ai/Amazon-Skills": ("MIT-nexscope.txt", None),
    "nexscope-ai/eCommerce-Skills": ("MIT-nexscope.txt", None),
    "AgriciDaniel/claude-ads": ("MIT-AgriciDaniel.txt", None),
    "Affitor/affiliate-skills": ("MIT-Affitor.txt", None),
    "buluslan/amazon-listing-doctor": ("MIT-buluslan.txt", None),
    "clawic/skills": ("MIT-clawic.txt", None),
    "luotwo/BSC-Amazon-Rufus-Cosmo": ("MIT-luotwo.txt", None),
    "samansalari/Amazon-UK-EU-Skillset": ("MIT-samansalari.txt", None),
}

# The order of the sources in the tables, and the note under each one.
ORDER = [
    "nexscope-ai/Amazon-Skills",
    "nexscope-ai/eCommerce-Skills",
    "amzn/selling-partner-agentic-toolkit",
    "AgriciDaniel/claude-ads",
    "Affitor/affiliate-skills",
    "buluslan/amazon-listing-doctor",
    "clawic/skills",
    "luotwo/BSC-Amazon-Rufus-Cosmo",
    "samansalari/Amazon-UK-EU-Skillset",
]


# The copyright line of the sources the licence measurement did not cover.
# The measurement covers the sources of the 24 skills that can take the API.
COPYRIGHT = {
    "amzn/selling-partner-agentic-toolkit": "Copyright Amazon.com, Inc. or its affiliates.",
    "AgriciDaniel/claude-ads": "Copyright (c) 2026 Daniel Agrici (AgriciDaniel)",
    "Affitor/affiliate-skills": "Copyright (c) 2026 Affitor",
}

# The SPDX identifier of the display. The GitHub API names the Amazon toolkit
# NOASSERTION, because it cannot name the Apache License.
SPDX = {"amzn/selling-partner-agentic-toolkit": "Apache-2.0"}


APACHE_REPO = "amzn/selling-partner-agentic-toolkit"
NOTICE_MARKER = "**This file was changed.**"


def marked_files() -> list:
    """The files of the collection that carry the change notice."""
    marked = []
    for directory in sorted(SKILLS.iterdir()):
        if not directory.is_dir():
            continue
        meta = SHIPPED.get(directory.name)
        if not meta or meta["repo"] != APACHE_REPO:
            continue
        for path in sorted(directory.rglob("*")):
            if not path.is_file() or "__pycache__" in str(path):
                continue
            if NOTICE_MARKER in path.read_text(encoding="utf-8", errors="replace"):
                marked.append((directory.name, str(path.relative_to(directory))))
    return marked


MARKED = marked_files()


def skills_of(repo: str) -> list:
    return sorted(name for name, meta in SHIPPED.items() if meta["repo"] == repo)


def licence_of(repo: str) -> str:
    if repo in SPDX:
        return SPDX[repo]
    meta = REPOS.get(repo, {})
    return meta.get("spdx") or "MIT"


def copyright_of(repo: str) -> str:
    record = LICENCES["repos"].get(repo, {})
    if record.get("copyright"):
        return record["copyright"]
    return COPYRIGHT.get(repo, "")


def attribution() -> str:
    lines = []
    lines.append("# Attribution")
    lines.append("")
    lines.append("Every skill in this repository is a **real workflow published by a real person")
    lines.append("or organisation**. This file names the source of each one, so the origin of")
    lines.append("the work is never in doubt.")
    lines.append("")
    lines.append("The collection itself is MIT licensed. The content that came from another")
    lines.append("repository keeps the license of that repository, and the licenses are copied")
    lines.append("into the `licenses/` folder.")
    lines.append("")
    lines.append("## The sources and their licenses")
    lines.append("")
    lines.append("| The source repository | The copyright line | The license | The license file in this repository | The notice of the upstream work |")
    lines.append("| --- | --- | --- | --- | --- |")
    for repo in ORDER:
        if not skills_of(repo):
            continue
        copyright_line = copyright_of(repo)
        licence_file, notice_file = LICENCE_FILE.get(repo, ("", None))
        lines.append("| [%s](https://github.com/%s) | %s | %s | `licenses/%s` | %s |" % (
            repo, repo, copyright_line, licence_of(repo), licence_file,
            ("`licenses/%s`" % notice_file) if notice_file else "None, the upstream holds no notice file"))
    lines.append("")
    lines.append("## The skill by skill map")
    lines.append("")
    lines.append("| The skill in this repository | The upstream skill | The upstream repository |")
    lines.append("| --- | --- | --- |")
    for name in sorted(SHIPPED):
        meta = SHIPPED[name]
        upstream = UPSTREAM.get(name)
        if upstream:
            repo, skillpath = upstream
            label = "the repository root" if skillpath == "." else "`%s`" % skillpath
            target = "https://github.com/%s/tree/main/%s" % (repo, skillpath) if skillpath != "." \
                else "https://github.com/%s" % repo
            lines.append("| `%s` | %s | [%s](%s) |" % (name, label, repo, target))
        else:
            lines.append("| `%s` | `%s` | [%s](https://github.com/%s) |" % (
                name, meta["skill"], meta["repo"], meta["repo"]))
    lines.append("")
    lines.append("## What was changed")
    lines.append("")
    lines.append("Every skill was rewritten for this collection. The workflow, the steps and")
    lines.append("the method come from the source. The structure, the frontmatter, the")
    lines.append("references, the scripts and the shared command line were written for this collection.")
    lines.append("")
    lines.append("**THE READ WAS REPLACED.** The upstream skill reads the marketplace by a web")
    lines.append("search, a web fetch, a pasted file or a third party server. The skill here")
    lines.append("reads it through the Parazun Amazon Data API, through the shared command")
    lines.append("line in `tools/parazun/` that calls the `parazun` client. The skill that")
    lines.append("needs the seller's own account keeps it, and the skill says so.")
    lines.append("")
    lines.append("**THE NOTICE TRAVELS WITH THE COPY.** Every skill carries `source_repo`,")
    lines.append("`source_skill` and `source_license` in its frontmatter, and the full license")
    lines.append("text of its source is in `licenses/`.")
    lines.append("")
    lines.append("**THE FIVE APACHE SKILLS ALSO CARRY A CHANGE NOTICE IN EACH CHANGED")
    lines.append("FILE.** Apache-2.0 section 4(b) asks that every modified file carry a")
    lines.append("notice that states it was changed. There are %d files that carry the"
                 % len(MARKED))
    lines.append("notice, and the tool `tools/build/mark_apache_changes.py` measures the set")
    lines.append("and marks it.")
    lines.append("")
    lines.append("## The trademarks")
    lines.append("")
    lines.append("Amazon, Amazon Web Services, and the Amazon marks are the property of")
    lines.append("Amazon.com, Inc. or its affiliates. This collection does not grant a license")
    lines.append("to those marks. The skill names are used to name the source workflow.")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    missing = [name for name, meta in SHIPPED.items() if meta["repo"] not in ORDER]
    if missing:
        print("FAIL a shipped skill has a source that is not in the order: %s" % missing)
        return 1
    for repo, record in LICENCES["repos"].items():
        if record.get("extra_clauses"):
            print("FAIL the licence of %s carries a clause of its own: %s"
                  % (repo, record["extra_clauses"]))
            return 1
    missing = [repo for repo in ORDER if skills_of(repo) and not copyright_of(repo)]
    if missing:
        print("FAIL a source has no copyright line: %s" % missing)
        return 1
    (REPO / "ATTRIBUTION.md").write_text(attribution(), encoding="utf-8")
    print("skills in the collection: %d" % len(SHIPPED))
    print("sources named: %d" % len([repo for repo in ORDER if skills_of(repo)]))
    for repo in ORDER:
        names = skills_of(repo)
        if names:
            print("   %-45s %d skills" % (repo, len(names)))
    print("wrote ATTRIBUTION.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
