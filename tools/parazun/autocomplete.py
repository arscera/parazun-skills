"""The Amazon autocomplete expansion, ported from the shell to Python.

The completion endpoint of a marketplace answers with the suggestions Amazon
shows under the search box. The expansion rules are in
skills/amazon-keyword-research/references/autocomplete-expansion.md.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
)
PREFIXES = ("", "best ", "cheap ", "top ")
SUFFIXES = tuple(" " + letter for letter in "abcdefghijklmnopqrstuvwxyz")


def suggestions(domain: str, market_id: str, prefix: str, timeout: int = 15) -> list[str]:
    """The suggestions one completion call returns for one prefix."""
    url = (
        f"https://completion.{domain}/api/2017/suggestions"
        f"?mid={market_id}&alias=aps&prefix={urllib.parse.quote(prefix)}"
    )
    request = urllib.request.Request(url)
    request.add_header("User-Agent", USER_AGENT)
    request.add_header("Accept", "application/json")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8", "replace")
    except (urllib.error.HTTPError, urllib.error.URLError, OSError):
        return []
    try:
        payload = json.loads(body)
    except ValueError:
        return []
    values = []
    for item in payload.get("suggestions") or []:
        value = item.get("value")
        if value:
            values.append(str(value))
    return values


def mine(keyword: str, domain: str, market_id: str, timeout: int = 15) -> list[str]:
    """The expanded, deduplicated, sorted term set for one seed keyword."""
    terms: list[str] = []
    seen: set[str] = set()
    for prefix in PREFIXES:
        for value in suggestions(domain, market_id, prefix + keyword, timeout):
            key = value.lower()
            if key not in seen:
                seen.add(key)
                terms.append(value)
    for suffix in SUFFIXES:
        for value in suggestions(domain, market_id, keyword + suffix, timeout):
            key = value.lower()
            if key not in seen:
                seen.add(key)
                terms.append(value)
    terms.sort(key=lambda value: value.lower())
    return terms
