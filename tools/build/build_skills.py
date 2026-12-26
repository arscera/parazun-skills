#!/usr/bin/env python3
"""Build the skills of the collection from the plan records.

The plan records hold the judgement: what the skill is, what it reads, what
it tells the reader, and which upstream workflow it came from. This script
holds the shape: the SKILL.md, the scripts, the references, and the evals.

It also keeps the shared playbook identical in every skill, and it rebuilds
the cross-skill map from the question of every skill, so a new skill cannot
be forgotten in the map.

Usage:
    python3 tools/build/build_skills.py            build every planned skill
    python3 tools/build/build_skills.py --check    build nothing, check the tree
    python3 tools/build/build_skills.py --sync     rewrite the playbook copies
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SKILLS = REPO / "skills"
BUILD = HERE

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

WRAPPER_TEMPLATE = '''#!/usr/bin/env python3
"""{doc}

This script is a thin wrapper over the shared command line of this
collection. Run it with --help for the options.
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.abspath(os.path.join(_HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(_ROOT, "tools"))

try:
    from parazun.cli import main  # noqa: E402
except ImportError as error:  # pragma: no cover
    raise SystemExit(
        "The shared tooling was not found next to this skill. Run the script from a "
        f"checkout of the collection, or copy the tools/parazun directory. ({{error}})"
    )

if __name__ == "__main__":
    raise SystemExit(main(["{command}"] + sys.argv[1:]))
'''

CUSTOM_PREAMBLE = '''#!/usr/bin/env python3
"""{doc}

This script reads the marketplace through the shared Parazun client of this
collection. It never prints the credential.
"""

import argparse
import json
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.abspath(os.path.join(_HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(_ROOT, "tools"))

try:
    from parazun import analysis, marketplaces, tables
    from parazun.parazun_api import Parazun, ParazunError
except ImportError as error:  # pragma: no cover
    raise SystemExit(
        "The shared tooling was not found next to this skill. Run the script from a "
        f"checkout of the collection, or copy the tools/parazun directory. ({{error}})"
    )

'''


def load_plan() -> list[dict]:
    """Every plan record of every plan module."""
    import importlib.util

    records = []
    for path in sorted(BUILD.glob("plan-*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for record in module.SKILLS:
            record["_plan"] = path.name
            records.append(record)
    return records


def load_questions() -> dict:
    path = BUILD / "skill-questions.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def check_record(record: dict) -> list[str]:
    """The problems of one record. An empty list means the record is good."""
    problems = []
    slug = record.get("slug", "")
    if not NAME_PATTERN.match(slug):
        problems.append("the slug is not lowercase with hyphens")
    for key in ("source_repo", "source_skill", "source_license", "target_customer",
                "description", "role", "question", "output_contract", "rules",
                "data_sources", "before_starting", "steps", "references", "evals",
                "scripts"):
        if not record.get(key):
            problems.append("the record has no %s" % key)
    description = record.get("description", "")
    if len(description) > MAX_DESCRIPTION:
        problems.append("the description is %d characters, over the %d limit"
                        % (len(description), MAX_DESCRIPTION))
    if ": " in description:
        problems.append("the description carries a mid value colon")
    if "\n" in description:
        problems.append("the description is more than one line")
    if '"' in description:
        problems.append("the description carries a double quote. The generator quotes it")
    if description.startswith(">") or description.startswith("|"):
        problems.append("the description would be a block scalar")
    if len(record.get("evals", [])) < 2:
        problems.append("the skill has fewer than two evals")
    for item in record.get("evals", []):
        for key in ("id", "prompt", "expected_output", "assertions"):
            if not item.get(key):
                problems.append("an eval has no %s" % key)
    for item in record.get("steps", []):
        if not item.get("title") or not item.get("body"):
            problems.append("a step has no title or no body")
    for item in record.get("scripts", []):
        if item.get("kind") == "custom":
            if not item.get("body"):
                problems.append("the custom script %s has no body" % item.get("file"))
        elif item.get("kind") == "wrapper":
            if not item.get("command"):
                problems.append("the wrapper %s names no command" % item.get("file"))
            elif item["command"] not in shared_commands():
                problems.append("the wrapper %s names the command %s, and the shared "
                                "command line has no such command"
                                % (item.get("file"), item["command"]))
        else:
            problems.append("the script %s has no kind" % item.get("file"))
    for item in record.get("references", []):
        if not item.get("file") or not item.get("body"):
            problems.append("a reference has no file or no body")
    return problems


def title_of(slug: str) -> str:
    return " ".join(word.capitalize() for word in slug.split("-"))


def shared_commands() -> set:
    """The commands of the shared command line, read from the shared layer."""
    import importlib.util

    path = REPO / "tools" / "parazun" / "cli.py"
    spec = importlib.util.spec_from_file_location("shared_cli", path)
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(REPO / "tools"))
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path.remove(str(REPO / "tools"))
    return set(module.COMMANDS)


def render_skill(record: dict) -> str:
    """The SKILL.md of one skill."""
    lines = []
    lines.append("---")
    lines.append("name: %s" % record["slug"])
    lines.append('description: "%s"' % record["description"])
    lines.append("metadata:")
    lines.append("  version: 1.0.0")
    lines.append("  source_repo: %s" % record["source_repo"])
    lines.append("  source_skill: %s" % record["source_skill"])
    lines.append("  source_license: %s" % record["source_license"])
    lines.append("  target_customer: %s" % record["target_customer"])
    lines.append("---")
    lines.append("")
    lines.append("# %s" % record.get("title", title_of(record["slug"])))
    lines.append("")
    lines.append(record["role"].strip())
    lines.append("")
    lines.append("## Before Starting")
    lines.append("")
    lines.append("| Input | Why it matters | Default when absent |")
    lines.append("| --- | --- | --- |")
    for row in record["before_starting"]:
        lines.append("| %s | %s | %s |" % tuple(row))
    lines.append("")
    lines.append("## Workflow")
    lines.append("")
    for index, step in enumerate(record["steps"], start=1):
        lines.append("### %s" % step["title"])
        lines.append("")
        lines.append(step["body"].strip())
        lines.append("")
        # The body of a step usually carries its own fenced block. Rendering the
        # command again prints the same command twice, so the block is rendered
        # only when the body carries none.
        if step.get("command") and "```bash" not in step["body"]:
            lines.append("```bash")
            lines.append(step["command"].strip())
            lines.append("```")
            lines.append("")
    lines.append("## Output Contract")
    lines.append("")
    lines.append("```text")
    for row in record["output_contract"]:
        lines.append(row)
    lines.append("```")
    lines.append("")
    lines.append("## Reference Routing")
    lines.append("")
    lines.append("| Intent | Load | Covers |")
    lines.append("| --- | --- | --- |")
    for item in record["references"]:
        lines.append("| %s | [references/%s](references/%s) | %s |" % (
            item["intent"], item["file"], item["file"], item["covers"]))
    lines.append("| What the data can and cannot show | "
                 "[references/amazon-data-playbook.md](references/amazon-data-playbook.md) | "
                 "The two read surfaces, the credential, the refusal table, the read discipline, "
                 "the marketplace table |")
    lines.append("")
    lines.append("## Rules")
    lines.append("")
    for rule in record["rules"]:
        lines.append("- %s" % rule)
    lines.append("")
    lines.append("## Data Sources")
    lines.append("")
    lines.append("| Need | Use |")
    lines.append("| --- | --- |")
    for row in record["data_sources"]:
        lines.append("| %s | %s |" % tuple(row))
    lines.append("")
    lines.append("## Quickstart")
    lines.append("")
    lines.append("```bash")
    lines.append("# 1. The data layer and the credential. Install the parazun client once,")
    lines.append("#    then sign in with the device grant, or carry a key.")
    lines.append("uv tool install git+https://github.com/arscera/parazun-cli.git")
    lines.append("parazun auth login")
    lines.append("#    A machine caller carries the key instead: export PARAZUN_API_KEY=...")
    lines.append("")
    number = 2
    for step in record["steps"]:
        if step.get("command"):
            lines.append("# %d. %s" % (number, step["title"].split(" - ", 1)[-1]))
            lines.append(step["command"].strip())
            lines.append("")
            number += 1
    lines.append("```")
    lines.append("")
    lines.append("Every API call goes through the `parazun` command line client: "
                 "install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. "
                 "Sign in with the device grant, `parazun auth login`, or set "
                 "`PARAZUN_API_KEY` in the environment. The scripts read the "
                 "credential and never print it.")
    lines.append("")
    return "\n".join(lines)


def render_wrapper(item: dict) -> str:
    return WRAPPER_TEMPLATE.format(doc=item.get("doc", "The command."), command=item["command"])


def render_custom(item: dict) -> str:
    return CUSTOM_PREAMBLE.format(doc=item.get("doc", "The read.")) + item["body"].rstrip() + "\n"


def playbook_with_map(questions: dict) -> str:
    """The shared playbook, with the cross-skill map built from the questions."""
    source = (BUILD / "amazon-data-playbook.md").read_text(encoding="utf-8")
    lines = ["| The question | The skill that answers it |", "| --- | --- |"]
    for slug in sorted(questions):
        lines.append("| %s | %s |" % (questions[slug], slug))
    return source.replace("<!--SKILLMAP-->", "\n".join(lines))


def write_skill(record: dict, playbook: str, questions: dict, check_only: bool) -> list[str]:
    """Write one skill. Returns the problems it found."""
    problems = check_record(record)
    if problems:
        return ["%s: %s" % (record["slug"], problem) for problem in problems]

    directory = SKILLS / record["slug"]
    written = []

    def put(path: Path, text: str):
        written.append(path)
        if check_only:
            if not path.exists():
                problems.append("%s: %s is missing" % (record["slug"], path.name))
            elif path.read_text(encoding="utf-8") != text:
                problems.append("%s: %s does not match the plan" % (record["slug"], path.name))
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    put(directory / "SKILL.md", render_skill(record))

    for item in record["scripts"]:
        text = render_wrapper(item) if item["kind"] == "wrapper" else render_custom(item)
        put(directory / "scripts" / item["file"], text)

    for item in record["references"]:
        put(directory / "references" / item["file"], item["body"].strip() + "\n")

    put(directory / "references" / "amazon-data-playbook.md", playbook)

    evals = []
    for item in record["evals"]:
        evals.append({
            "id": item["id"],
            "prompt": item["prompt"],
            "expected_output": item["expected_output"],
            "assertions": item["assertions"],
            "files": item.get("files", []),
            # The reads the evaluation requires, held against the Data
            # Sources table of the skill by check_fit_alignment.py. An
            # evaluation that requires no read holds nothing.
            "reads": item.get("reads", []),
        })
    put(directory / "evals" / "evals.json",
        json.dumps(evals, indent=2, ensure_ascii=False) + "\n")

    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the skills of the collection.")
    parser.add_argument("--check", action="store_true",
                        help="Build nothing and report what does not match the plan.")
    parser.add_argument("--sync", action="store_true",
                        help="Rewrite the shared playbook copy of every skill.")
    arguments = parser.parse_args()

    records = load_plan()
    questions = load_questions()
    problems = []

    slugs = [record["slug"] for record in records]
    duplicates = sorted({slug for slug in slugs if slugs.count(slug) > 1})
    if duplicates:
        problems.append("two plan records carry the same slug: %s" % duplicates)

    for record in records:
        questions[record["slug"]] = record["question"]

    # every skill in the collection needs a question for the map
    for directory in sorted(SKILLS.iterdir()) if SKILLS.exists() else []:
        if directory.is_dir() and directory.name not in questions:
            problems.append("the skill %s has no question for the cross-skill map"
                            % directory.name)

    playbook = playbook_with_map(questions)

    if arguments.sync or not arguments.check:
        (BUILD / "skill-questions.json").write_text(
            json.dumps(questions, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
            encoding="utf-8")

    for record in records:
        problems += write_skill(record, playbook, questions, arguments.check)

    # The shared playbook is identical in every skill. It is written here and
    # checked here, so the copy cannot drift from the source.
    for directory in sorted(SKILLS.iterdir()) if SKILLS.exists() else []:
        if not directory.is_dir():
            continue
        target = directory / "references" / "amazon-data-playbook.md"
        if arguments.check:
            if not target.exists() or target.read_text(encoding="utf-8") != playbook:
                problems.append("%s: the shared playbook copy does not match"
                                % directory.name)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(playbook, encoding="utf-8")

    print("plan records: %d" % len(records))
    print("skills in the collection: %d" % len([d for d in SKILLS.iterdir() if d.is_dir()]))
    print("questions in the cross-skill map: %d" % len(questions))
    if problems:
        print("")
        for problem in problems:
            print("FAIL %s" % problem)
        print("")
        print("%d problem(s)." % len(problems))
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
