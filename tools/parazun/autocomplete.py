"""The Amazon autocomplete expansion, read through the Parazun API.

The ``GET /autocomplete`` operation of the API answers with the suggestions
Amazon shows under the search box for one prefix and one region. The
expansion rules are in
skills/amazon-keyword-research/references/autocomplete-expansion.md.
"""

from __future__ import annotations

PREFIXES = ("", "best ", "cheap ", "top ")
SUFFIXES = tuple(" " + letter for letter in "abcdefghijklmnopqrstuvwxyz")


def suggestions(api, prefix: str, region: str = "US") -> list[str]:
    """The suggestions one autocomplete call returns for one prefix.

    The answer carries a ``suggestions`` list of items with a ``value`` and a
    ``type``. The expansion keeps the values: the type is not a term. A
    refusal of the API is not an empty set, so it is raised and never
    swallowed.
    """
    payload = api.autocomplete(prefix, region=region)
    values: list[str] = []
    for item in (payload or {}).get("suggestions") or []:
        value = item.get("value") if isinstance(item, dict) else None
        if value:
            values.append(str(value))
    return values


def mine(api, keyword: str, region: str = "US") -> list[str]:
    """The expanded, deduplicated, sorted term set for one seed keyword."""
    terms: list[str] = []
    seen: set[str] = set()
    for prefix in PREFIXES:
        for value in suggestions(api, prefix + keyword, region):
            key = value.lower()
            if key not in seen:
                seen.add(key)
                terms.append(value)
    for suffix in SUFFIXES:
        for value in suggestions(api, keyword + suffix, region):
            key = value.lower()
            if key not in seen:
                seen.add(key)
                terms.append(value)
    terms.sort(key=lambda value: value.lower())
    return terms
