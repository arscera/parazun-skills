"""Record a browser read in the recorder log of the drive.

The L5 recorder logs every request the shared layer makes through the hooked
HTTP clients (``urllib`` and ``httpx``). A browser read never passes through
those hooks, so the page read and the review read write their own row here.
The row carries the page the read opened, the state of the page and the name
of the read. It carries no answer body and no cookie.

When the recorder log is not set, the function does nothing: a command run
outside a drive measures nothing and writes nothing.
"""

from __future__ import annotations

import json
import os


def record_browser_read(url: str, read: str, state: str,
                        pages: int = 0) -> None:
    """Append one browser row to the recorder log, when it is set."""
    log = os.environ.get("PARAZUN_RECORDER_LOG")
    if not log:
        return
    record = {"url": url, "status": 200 if state == "loaded" else None,
              "headers": {}, "via": "browser", "state": state,
              "read": read, "pages": pages}
    try:
        with open(log, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(record) + "\n")
    except OSError:
        # A recorder that cannot write must not break the command it measures;
        # the parent reads a missing row and reports the read as not reached.
        pass
