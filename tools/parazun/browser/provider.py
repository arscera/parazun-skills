"""The provider of the review read.

The provider reads the review list page of a marketplace through the browser
of the customer and hands the PAGE to the reader.

The provider does not parse the page. There is no selector, no hook and no
field mapping, because the markup of the list page is not a contract this
collection can hold: the page a signed-in customer sees was never measured,
and a guess about it is only a guess. The page is delivered as a SNAPSHOT,
the tree of text the browser read, and the agent reads the reviews out of
it. The skill says what to pull out of a snapshot and what to report.

What the provider knows is the state of the PAGE, never the state of the
review set:

- The page answered with the sign-in page, or it answered with a bot check.
- The read stopped at the cap of the pages, so the set is a part of the set.
- The page is the page. Whether the reviews of the page are the whole set is
  for the agent to say, because the agent is the one that read them.

The rules of the read:

- The session belongs to the customer. The provider never types a password
  and never reads one. When the page answers with the sign-in page, it says
  so and waits for the human.
- The pages are loaded with a pause between them. The pause is the default
  of the collection and it is reported.
- The provider never says that a product has no reviews.
"""

from __future__ import annotations

import os
import sys
import time
import urllib.parse

from .driver import Browser, BrowserError
from .record import record_browser_read

DEFAULT_MAX_PAGES = 5
DEFAULT_MAX_ASINS = 10
DEFAULT_SLEEP_SECONDS = 3.0
DEFAULT_WAIT_SECONDS = 300
POLL_SECONDS = 10

# The cookies that carry an Amazon session.
SESSION_COOKIE_NAMES = ("session-id", "session-token", "at-main", "sess", "sid")

# The address of the sign-in page and the address of the bot check. Both are
# facts of the page, not a guess about its markup.
SIGN_IN_MARKER = "/ap/signin"
CHALLENGE_MARKER = "captcha"


def max_pages_default() -> int:
    """The cap of the pages one read opens.

    The customer sets the cap with the environment, so the same collection
    serves a short read and a long read without a change to the code.
    """
    raw = os.environ.get("PARAZUN_REVIEWS_MAX_PAGES", "").strip()
    if raw:
        try:
            return max(1, int(raw))
        except ValueError:
            pass
    return DEFAULT_MAX_PAGES


def sleep_default() -> float:
    """The pause between two page loads, in seconds.

    The pause is the politeness of the read, so the customer can raise it.
    """
    raw = os.environ.get("PARAZUN_REVIEWS_SLEEP_SECONDS", "").strip()
    if raw:
        try:
            return max(0.0, float(raw))
        except ValueError:
            pass
    return DEFAULT_SLEEP_SECONDS


def list_page_url(domain: str, asin: str, sort_by: str = "helpful",
                  reviewer_type: str | None = None, format_type: str | None = None,
                  media_type: str | None = None, keyword: str | None = None,
                  page: int = 1) -> str:
    """The address of the review list page.

    The page is the one Amazon serves for a session. It carries the sort,
    the reviewer type, the format, the media type, the keyword and the page
    number, and every one of them is honoured by the page and not by this
    collection.
    """
    query = {"sortBy": sort_by or "helpful", "pageNumber": max(1, int(page or 1))}
    if reviewer_type:
        query["reviewerType"] = reviewer_type
    if format_type:
        query["formatType"] = format_type
    if media_type:
        query["mediaType"] = media_type
    if keyword:
        query["filterByKeyword"] = keyword
    return "https://www.%s/product-reviews/%s/?%s" % (
        domain, asin, urllib.parse.urlencode(query))


def account_line(text: str) -> str:
    """The account line of the page, or "" when the page carries none.

    The snapshot is the tree of text the browser read, so the line is the
    accessible name of the account link of the navigation. A signed-out page
    carries "Hello, sign in Account & Lists" there, and a signed-in page
    carries the name of the customer in the same place. The name inside the
    quotes is answered when the line carries one.
    """
    for line in (text or "").splitlines():
        stripped = line.strip()
        if "Account & Lists" not in stripped:
            continue
        parts = stripped.split('"')
        if len(parts) >= 2 and parts[1].strip():
            return parts[1].strip()
        return stripped
    return ""


def _session_cookies_present(browser: Browser) -> bool:
    """True when a cookie of the session is in the browser."""
    try:
        cookies = browser.cookies()
    except BrowserError:
        return False
    for cookie in cookies or []:
        name = str(cookie.get("name") or "")
        if any(name.startswith(candidate) for candidate in SESSION_COOKIE_NAMES):
            return True
    return False


def session_report(browser: Browser) -> dict:
    """The session as the page answers it: the verdict and the account line.

    The page is the fact. A cookie name says that a session once existed and
    not that Amazon still honours it: measured 2026-12-24, a profile that
    carried the session cookie names answered "Hello, sign in Account &
    Lists", so a cookie check read a signed-out machine as signed in.

    The account line of the page decides when the page carries one, and a
    page that answers with a sign-in or a bot check is never a session. A
    page that carries no account line cannot answer, so the cookie names
    decide then and a marketplace whose page is written in another language
    keeps the old answer.
    """
    try:
        text, address, state = read_page(browser)
    except BrowserError:
        return {"signed_in": False, "account_line": "", "address": "",
                "state": {"sign_in": False, "challenge": False}}
    line = account_line(text)
    if state["sign_in"] or state["challenge"]:
        verdict = False
    elif line:
        verdict = "sign in" not in line.lower()
    else:
        verdict = _session_cookies_present(browser)
    return {"signed_in": verdict, "account_line": line, "address": address,
            "state": state}


def signed_in(browser: Browser) -> bool:
    """True when the page of the marketplace answers as a signed-in customer."""
    return session_report(browser)["signed_in"]


def signin_wait_default() -> int:
    """The seconds the sign-in command waits for the customer."""
    raw = os.environ.get("PARAZUN_SIGNIN_WAIT", "").strip()
    if raw:
        try:
            return max(0, int(raw))
        except ValueError:
            pass
    return DEFAULT_WAIT_SECONDS


def wait_for_the_sign_in(browser: Browser, wait: int | None = None) -> dict:
    """Wait for the customer to sign in, and answer the report of the session.

    The provider never types a password. The window is on the marketplace and
    the customer signs in there with their own account. The command polls the
    account line of the page and returns as soon as the page answers as a
    signed-in customer, or when the wait runs out.
    """
    seconds = signin_wait_default() if wait is None else max(0, int(wait))
    deadline = time.time() + seconds
    while True:
        report = session_report(browser)
        if report["signed_in"] or time.time() >= deadline:
            return report
        time.sleep(min(POLL_SECONDS, max(1, deadline - time.time())))


def page_state(address: str, text: str) -> dict:
    """What the page is, read from the address and from the text.

    The address is a fact of the page: Amazon serves the sign-in page at
    /ap/signin and the bot check at an address that carries the word
    captcha. The text is the fallback, for a page that answers with the
    check at the same address. Neither of them is a selector, and neither of
    them depends on the language of the marketplace.
    """
    where = (address or "").lower()
    body = (text or "").lower()
    return {
        "sign_in": SIGN_IN_MARKER in where or "signin" in where,
        "challenge": CHALLENGE_MARKER in where or "enter the characters you see" in body,
    }


def read_page(browser: Browser) -> tuple[str, str, dict]:
    """The snapshot of the page, the address of the page, and its state."""
    text = browser.snapshot_text()
    try:
        address = browser.url()
    except BrowserError:
        address = ""
    return text, address, page_state(address, text)


def wait_for_the_human(browser: Browser, wait: int) -> None:
    """Wait for the customer to sign in.

    The provider never types a password. The browser window is on the Amazon
    sign-in page, and the customer signs in there with their own account.
    The read continues on its own after the sign-in.
    """
    print("Amazon asked for a sign-in. The browser window that opened is on the "
          "Amazon sign-in page: sign in there with your own account, and the "
          "read continues on its own.", file=sys.stderr)
    deadline = time.time() + max(0, wait)
    while time.time() < deadline:
        time.sleep(min(POLL_SECONDS, max(1, deadline - time.time())))
        try:
            _, address, state = read_page(browser)
        except BrowserError:
            continue
        if not state["sign_in"]:
            return


def same_text(first: str, second: str) -> bool:
    """True when two pages say the same thing.

    The provider uses this to stop a read that is walking over the same page
    again. It never uses it to say that the review set is complete: that is
    for the agent, which read the pages.
    """
    def normalise(text: str) -> str:
        return " ".join((text or "").split())

    return normalise(first) == normalise(second)


def read_reviews(asin: str, domain: str, *, sort_by: str = "helpful",
                 reviewer_type: str | None = None, format_type: str | None = None,
                 media_type: str | None = None, keyword: str | None = None,
                 start_page: int = 1, max_pages: int | None = None,
                 sleep: float | None = None, browser: Browser | None = None,
                 wait: int = DEFAULT_WAIT_SECONDS, label: str = "") -> dict:
    """The review read of one ASIN, through the browser.

    The body holds the pages of the review list, as snapshots, and the state
    of the read. It does not hold parsed reviews: the collection does not
    read the page, and the agent does.
    """
    owns_browser = browser is None
    browser = browser or Browser()
    max_pages = max_pages_default() if max_pages is None else max(1, int(max_pages))
    sleep = sleep_default() if sleep is None else max(0.0, float(sleep))
    pages: list[tuple[int, str]] = []
    stopped = "the last page the read opened"
    note = None
    try:
        page_number = max(1, int(start_page or 1))
        browser.open(list_page_url(domain, asin, sort_by=sort_by,
                                   reviewer_type=reviewer_type,
                                   format_type=format_type,
                                   media_type=media_type,
                                   keyword=keyword, page=page_number))
        while True:
            text, address, state = read_page(browser)
            if state["sign_in"] and not pages:
                if getattr(browser, "headless", False):
                    # A headless machine has no window for the customer to
                    # sign in through, so the read does not wait for one.
                    stopped = "a sign-in"
                    note = ("The page asked for a sign-in and the read stopped. "
                            "This machine has no display: sign in to Amazon on "
                            "a machine with a display, copy the profile over, "
                            "and run the read again.")
                    break
                wait_for_the_human(browser, wait)
                text, address, state = read_page(browser)
            if state["challenge"]:
                stopped = "a bot check"
                note = ("Amazon asked for a bot check, so the read stopped. The "
                        "page is in the snapshot and it holds no review.")
                break
            if state["sign_in"]:
                stopped = "a sign-in"
                note = ("The page asked for a sign-in and the read stopped. Sign "
                        "in to Amazon in the browser that opened, and run the "
                        "read again.")
                break
            if pages and same_text(text, pages[-1][1]):
                stopped = "a page that brought no new content"
                note = ("Page %d brought no new content, so the read stopped "
                        "there. Whether the pages hold the whole set is for "
                        "the agent to say: it read them." % page_number)
                break
            pages.append((page_number, text))
            if len(pages) >= max_pages:
                stopped = "the cap of %d pages" % max_pages
                note = ("The read stopped at the cap of %d pages. The pages are "
                        "in the snapshot; the agent says whether they hold the "
                        "whole set." % max_pages)
                break
            page_number += 1
            time.sleep(max(0.0, float(sleep)))
            browser.goto(list_page_url(domain, asin, sort_by=sort_by,
                                       reviewer_type=reviewer_type,
                                       format_type=format_type,
                                       media_type=media_type,
                                       keyword=keyword, page=page_number))
    finally:
        if owns_browser:
            browser.close()
    if pages:
        state = "loaded"
    elif "sign-in" in stopped:
        state = "sign-in"
    elif "bot check" in stopped:
        state = "challenge"
    else:
        state = "stopped"
    record_browser_read(
        list_page_url(domain, asin, sort_by=sort_by,
                      reviewer_type=reviewer_type, format_type=format_type,
                      media_type=media_type, keyword=keyword,
                      page=max(1, int(start_page or 1))),
        "the review read", state, len(pages))
    return build_body(pages, stopped=stopped, note=note, asin=asin,
                      domain=domain, sort_by=sort_by,
                      reviewer_type=reviewer_type, keyword=keyword,
                      max_pages=max_pages, sleep=sleep, label=label)


def build_body(pages: list[tuple[int, str]], *, stopped: str, note: str | None,
               asin: str, domain: str, sort_by: str = "helpful",
               reviewer_type: str | None = None, keyword: str | None = None,
               max_pages: int = DEFAULT_MAX_PAGES,
               sleep: float = DEFAULT_SLEEP_SECONDS, label: str = "") -> dict:
    """The body of the read: the pages, and the state of the read.

    The body holds the snapshot of every page, and it holds no parsed review.
    A reader that wants the reviews reads them out of the snapshot, and the
    skill says how.
    """
    where = label or domain
    parts = []
    for number, text in pages:
        parts.append("--- page %d ---" % number)
        parts.append(text)
    snapshot = "\n".join(parts)
    return {
        "reviews_source": "browser",
        "reviews_snapshot": snapshot,
        "reviews_pages": len(pages),
        "reviews_stopped": stopped,
        "reviews_note": note,
        "reviews_asin": asin,
        "reviews_marketplace": where,
        "reviews_sort": sort_by,
        "reviews_reviewer_type": reviewer_type,
        "reviews_keyword": keyword,
        "reviews_max_pages": max_pages,
        "reviews_sleep_seconds": sleep,
        "reviews_complete": None,
        "reviews_summary": (
            "%d page(s) of the review list of %s, read through the browser with "
            "the Amazon session of this machine. The read stopped on %s. The "
            "collection does not parse the page: read the reviews out of the "
            "snapshot." % (len(pages), where, stopped)),
    }
