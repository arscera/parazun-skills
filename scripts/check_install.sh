#!/usr/bin/env bash
# Check that the skills of this collection find the shared data layer in every
# layout a customer can have.
#
# The three layouts are:
#   1. the checkout, with nothing installed
#   2. one skill folder copied into the skills directory of an agent, with the
#      package installed
#   3. neither, which must fail loudly
#
# Usage:
#   bash scripts/check_install.sh
#
# It writes into a temporary directory and removes it at the end.
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL="amazon-keyword-research"
WORK="$(mktemp -d)"
PYTHON="${PYTHON:-python3}"
FAILURES=0

cleanup() { rm -rf -- "$WORK"; }
trap cleanup EXIT

note() { printf '\n=== %s\n' "$*"; }
ok()   { printf 'PASS %s\n' "$*"; }
bad()  { printf 'FAIL %s\n' "$*"; FAILURES=$((FAILURES + 1)); }

note "1. the wheel builds from this repository"
if ! "$PYTHON" -m pip wheel --no-deps -w "$WORK/wheel" "$REPO" >"$WORK/wheel.log" 2>&1; then
  bad "the wheel did not build"
  tail -5 "$WORK/wheel.log"
  exit 1
fi
WHEEL=$(ls "$WORK"/wheel/*.whl 2>/dev/null | head -1)
[ -n "$WHEEL" ] && ok "the wheel is $(basename "$WHEEL")" || bad "no wheel in the build directory"

note "2. the package installs into a clean environment"
if ! "$PYTHON" -m venv "$WORK/venv" >/dev/null 2>&1; then
  bad "the virtual environment did not build"
  exit 1
fi
"$WORK/venv/bin/pip" install --quiet "$WHEEL" >/dev/null 2>&1 \
  && ok "the package installs" || bad "the package does not install"
"$WORK/venv/bin/python" -c "import parazun.cli" >/dev/null 2>&1 \
  && ok "the module imports" || bad "the module does not import"

note "3. one skill folder in the skills directory of an agent, with the package installed"
mkdir -p "$WORK/project/.agents/skills"
cp -r "$REPO/skills/$SKILL" "$WORK/project/.agents/skills/$SKILL"
if (cd "$WORK/project" && "$WORK/venv/bin/python" ".agents/skills/$SKILL/scripts/research.py" --help >/dev/null 2>&1); then
  ok "the script runs"
else
  bad "the script does not run"
fi

note "4. the checkout, with nothing installed"
mkdir -p "$WORK/clone/tools" "$WORK/clone/skills"
cp -r "$REPO/skills/$SKILL" "$WORK/clone/skills/$SKILL"
cp -r "$REPO/tools/parazun" "$WORK/clone/tools/parazun"
if (cd "$WORK/clone/skills/$SKILL" && "$PYTHON" scripts/research.py --help >/dev/null 2>&1); then
  ok "the script runs"
else
  bad "the script does not run"
fi

note "5. neither a package nor a checkout: it must fail loudly"
OUT=$(cd "$WORK/project" && PYTHONPATH= "$PYTHON" ".agents/skills/$SKILL/scripts/research.py" --help 2>&1)
RC=$?
if [ "$RC" != "0" ] && printf '%s' "$OUT" | grep -q "shared tooling was not found"; then
  ok "the script fails with the message that names the cause"
else
  bad "the script did not fail loudly"
  printf '%s\n' "$OUT" | head -3
fi

note "RESULT"
if [ "$FAILURES" = "0" ]; then
  echo "Every layout works."
  exit 0
fi
echo "$FAILURES check(s) failed."
exit 1
