#!/usr/bin/env python3
"""The reviews of the listing: the pain points, the objections, the testimonials.

This script is a thin wrapper over the shared command line of this
collection. Run it with --help for the options.

Usage:
    python3 reviews.py B0XXXXXXXX --marketplace us ...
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
        f"checkout of the collection, or copy the tools/parazun directory. ({error})"
    )

if __name__ == "__main__":
    raise SystemExit(main(["reviews"] + sys.argv[1:]))
