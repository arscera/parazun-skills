"""The read of any page through the browser of this machine.

The Amazon review read opens a page whose address this collection knows. This
module opens a page whose address it does not know: the product page of a
retailer that is not Amazon, and the review page of that retailer.

THE MODULE DOES NOT PARSE THE PAGE. The markup of a retailer's page is not a
contract this collection can hold, so the read gives the agent the page and
the agent reads it. That is the rule the Amazon browser read already holds,
and this module holds the same rule.

THE STATE IS A HINT AND THE PAGE IS THE TRUTH. The state says what the read
saw: a sign-in address, a bot check, a page that says the product is not
there, an empty page, a page that carried content, or a page the read could
not open at all. When the state and the page disagree, the page is the truth,
and the agent says which of the two it saw. The read never says that a product
has no price and no reviews.

THE AMAZON SESSION NEVER TRAVELS TO ANOTHER SITE. The read has its own
profile directory, so the cookies of the Amazon session stay on Amazon.
"""

from __future__ import annotations

import os

from .driver import Browser, BrowserError
from .record import record_browser_read

DEFAULT_PROFILE = "~/.config/parazun/page-profile"
DEFAULT_SESSION = "parazun-page"

# The address of a sign-in is a fact of the address: a retailer that asks for
# a sign-in sends the browser to a sign-in address.
SIGN_IN_PATH_MARKERS = ("signin", "sign-in", "sign_in", "login", "log-in", "log_in")

# The text of a bot check is a fact of the text: a bot check says what it is.
CHALLENGE_TEXT_MARKERS = (
    "captcha",
    "are you a robot",
    "robot or human",
    "verify you are human",
    "unusual traffic",
    "checking your browser",
    "access denied",
)

# The address of a bot check is a fact of the address: a retailer that blocks
# the request sends the browser to a blocked address.
CHALLENGE_PATH_MARKERS = ("blocked", "captcha", "challenge", "bot-check")

# The text of a page that is not there.
NOT_FOUND_TEXT_MARKERS = (
    "page not found",
    "404 not found",
    "we can't find that page",
    "we could not find that page",
    "this page could not be found",
)


def profile_directory() -> str:
    """The directory that holds the session of the generic page read."""
    value = os.environ.get("PARAZUN_PAGE_PROFILE", "").strip()
    if value:
        return os.path.abspath(os.path.expanduser(value))
    return os.path.abspath(os.path.expanduser(DEFAULT_PROFILE))


def session_name() -> str:
    """The named browser session of the generic page read.

    The session is not the Amazon session, so the two reads never race each
    other over the same browser.
    """
    value = os.environ.get("PARAZUN_PAGE_SESSION", "").strip()
    return value or DEFAULT_SESSION


def extra_markers(name: str) -> list[str]:
    """The markers the customer added for a retailer of their own."""
    raw = os.environ.get(name, "").strip()
    if not raw:
        return []
    return [item.strip().lower() for item in raw.split(",") if item.strip()]


def page_state(address: str, text: str) -> dict:
    """What the page is, read from the address and from the text.

    The address is a fact: a retailer that asks for a sign-in sends the
    browser to a sign-in address, and a retailer that blocks the request
    sends the browser to a blocked address. The text is a fact too: a bot
    check says what it is. The markers are a starting set, and the customer
    adds the marker of their own retailer with
    PARAZUN_PAGE_CHALLENGE_MARKERS and PARAZUN_PAGE_NOT_FOUND_MARKERS.

    THE STATE IS A HINT. The page is the truth.
    """
    where = (address or "").lower()
    body = (text or "").lower()

    for marker in SIGN_IN_PATH_MARKERS:
        if marker in where:
            return {"state": "sign-in",
                    "note": "The address is a sign-in address: %s" % marker}

    for marker in CHALLENGE_PATH_MARKERS:
        if marker in where:
            return {"state": "challenge",
                    "note": "The address is a blocked address: %s" % marker}

    for marker in list(CHALLENGE_TEXT_MARKERS) + extra_markers("PARAZUN_PAGE_CHALLENGE_MARKERS"):
        if marker and marker in body:
            return {"state": "challenge",
                    "note": "The page carries the bot check marker %r." % marker}

    for marker in list(NOT_FOUND_TEXT_MARKERS) + extra_markers("PARAZUN_PAGE_NOT_FOUND_MARKERS"):
        if marker and marker in body:
            return {"state": "not-found",
                    "note": "The page carries the not found marker %r." % marker}

    if not (text or "").strip():
        return {"state": "empty", "note": "The page carried no text."}

    return {"state": "loaded", "note": ""}


def read_page(url: str, browser: Browser | None = None,
              session: str | None = None, headless: bool | None = None) -> dict:
    """The page at the address, as a snapshot, with the state of the page.

    The body holds the page as the browser read it, and the state of the
    read. It holds no parsed product and no parsed review: the collection
    does not parse the page, and the agent does.
    """
    owns_browser = browser is None
    browser = browser or Browser(session=session or session_name(),
                                 profile=profile_directory(),
                                 headless=headless)
    text = ""
    address = url
    try:
        browser.open(url)
        text = browser.snapshot_text()
        address = browser.url()
    except BrowserError as error:
        record_browser_read(url, "the page read", "failed", 0)
        return {
            "page_requested": url,
            "page_address": address,
            "page_state": "failed",
            "page_note": "The page could not be read: %s" % error,
            "page_snapshot": "",
            "page_summary": (
                "The page at %s could not be read, so the read covered nothing. "
                "The reason is in the note." % url),
        }
    finally:
        if owns_browser:
            browser.close()

    state = page_state(address, text)
    record_browser_read(address, "the page read", state["state"],
                        1 if state["state"] == "loaded" else 0)
    return {
        "page_requested": url,
        "page_address": address,
        "page_state": state["state"],
        "page_note": state["note"],
        "page_snapshot": text,
        "page_summary": (
            "The page at %s was read through the browser of this machine. The "
            "state of the page is %s. The collection does not parse the page: "
            "read the product out of the snapshot." % (url, state["state"])),
    }
