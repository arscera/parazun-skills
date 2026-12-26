"""Small formatting helpers shared by the scripts of this collection."""

from __future__ import annotations

import json
import sys


def table(headers: list[str], rows: list[list]) -> str:
    """Render a GitHub-flavoured Markdown table."""
    widths = [len(str(header)) for header in headers]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(str(cell)))
    def line(cells):
        return "| " + " | ".join(str(cell).ljust(widths[index]) for index, cell in enumerate(cells)) + " |"
    out = [line(headers), "|" + "|".join("-" * (width + 2) for width in widths) + "|"]
    out.extend(line(row) for row in rows)
    return "\n".join(out)


def money(value, symbol: str = "$") -> str:
    """Format a number as money. A missing value reads as MISSING.

    A currency code is written after the amount, so a code never fuses
    with the number it belongs to.
    """
    if value is None or value == "":
        return "MISSING"
    try:
        amount = f"{float(value):,.2f}"
        if len(symbol) > 1:
            return f"{amount} {symbol}"
        return f"{symbol}{amount}"
    except (TypeError, ValueError):
        return str(value)


def number(value) -> str:
    if value is None or value == "":
        return "MISSING"
    try:
        return f"{float(value):,.0f}"
    except (TypeError, ValueError):
        return str(value)


def percent(value) -> str:
    """Format a whole number as a percentage. A missing value reads as MISSING.

    A discount that was not read is a gap, so it never prints as a number and
    never prints as the word of a missing value with a sign after it.
    """
    if value is None or value == "":
        return "MISSING"
    try:
        return f"{float(value):,.0f}%"
    except (TypeError, ValueError):
        return str(value)


def price_band(prices: list[float]) -> str:
    """The low, median, and high of a price list, rounded to two decimals."""
    values = sorted(float(price) for price in prices if price is not None)
    if not values:
        return "MISSING"
    middle = len(values) // 2
    if len(values) % 2:
        median = values[middle]
    else:
        median = (values[middle - 1] + values[middle]) / 2
    return f"{values[0]:.2f} / {median:.2f} / {values[-1]:.2f}"


def band(value, low: float, high: float) -> str:
    """Label a number against a low and a high bound."""
    if value is None:
        return "MISSING"
    if value <= low:
        return "low"
    if value >= high:
        return "high"
    return "mid"


def emit(payload, as_json: bool = False) -> None:
    """Print a result. JSON goes to stdout, and a summary goes to stderr."""
    if as_json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return
    if isinstance(payload, str):
        print(payload)
        return
    print(json.dumps(payload, indent=2, ensure_ascii=False))


def fail(message: str, code: int = 1) -> None:
    """Write a failure to stderr and stop. The body never goes to stdout."""
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(code)
