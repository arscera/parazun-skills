"""The browser read of the customer review pages.

The read runs on the machine of the customer. The browser is the customer's
own, the Amazon session is the customer's own, and the collection holds no
credential and no password.

The binding is ``patchright-cli`` through ``uvx``, so the machine needs no
install step. The provider reads the review list page of a marketplace and
hands the page to the reader as a snapshot. It does not parse the page: the
markup of the list page is not a contract this collection can hold, so the
agent reads the reviews out of the snapshot.
"""

from .driver import Browser, BrowserError, command_prefix, profile_directory
from . import page as page_reader
from . import remote_signin
from .remote_signin import display_available
from .provider import (
    DEFAULT_MAX_ASINS,
    DEFAULT_MAX_PAGES,
    DEFAULT_SLEEP_SECONDS,
    DEFAULT_WAIT_SECONDS,
    account_line,
    build_body,
    list_page_url,
    read_reviews,
    session_report,
    signin_wait_default,
    signed_in,
    wait_for_the_sign_in,
)

__all__ = [
    "Browser",
    "BrowserError",
    "DEFAULT_MAX_ASINS",
    "DEFAULT_MAX_PAGES",
    "DEFAULT_SLEEP_SECONDS",
    "DEFAULT_WAIT_SECONDS",
    "account_line",
    "build_body",
    "command_prefix",
    "display_available",
    "list_page_url",
    "page_reader",
    "profile_directory",
    "read_reviews",
    "remote_signin",
    "session_report",
    "signin_wait_default",
    "signed_in",
    "wait_for_the_sign_in",
]
