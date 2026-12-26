"""Marketplace table for the Amazon marketplaces this collection covers.

Each row carries the Amazon domain, the completion-endpoint market id, and
the region code that the Parazun Amazon Data API uses. The domain and the
market id belong to the Amazon completion endpoint, which is a separate
surface from the Parazun API.
"""

MARKETPLACES = {
    "us": {"domain": "amazon.com", "market_id": "ATVPDKIKX0DER", "region": "US", "label": "Amazon.com", "currency": "USD"},
    "uk": {"domain": "amazon.co.uk", "market_id": "A1F83G8C2ARO7P", "region": "GB", "label": "Amazon.co.uk", "currency": "GBP"},
    "de": {"domain": "amazon.de", "market_id": "A1PA6795UKMFR9", "region": "DE", "label": "Amazon.de", "currency": "EUR"},
    "fr": {"domain": "amazon.fr", "market_id": "A13V1IB3VIYZZH", "region": "FR", "label": "Amazon.fr", "currency": "EUR"},
    "it": {"domain": "amazon.it", "market_id": "APJ6JRA9NG5V4", "region": "IT", "label": "Amazon.it", "currency": "EUR"},
    "es": {"domain": "amazon.es", "market_id": "A1RKKUPIHCS9HS", "region": "ES", "label": "Amazon.es", "currency": "EUR"},
    "jp": {"domain": "amazon.co.jp", "market_id": "A1VC38T7YXB528", "region": "JP", "label": "Amazon.co.jp", "currency": "JPY"},
    "ca": {"domain": "amazon.ca", "market_id": "A2EUQ1WTGCTBG2", "region": "CA", "label": "Amazon.ca", "currency": "CAD"},
    "au": {"domain": "amazon.com.au", "market_id": "A39IBJ37TRP1C6", "region": "AU", "label": "Amazon.com.au", "currency": "AUD"},
    "in": {"domain": "amazon.in", "market_id": "A21TJRUUN4KGV", "region": "IN", "label": "Amazon.in", "currency": "INR"},
    "mx": {"domain": "amazon.com.mx", "market_id": "A1AM78C64UM0Y8", "region": "MX", "label": "Amazon.com.mx", "currency": "MXN"},
    "br": {"domain": "amazon.com.br", "market_id": "A2Q3Y263D00KWC", "region": "BR", "label": "Amazon.com.br", "currency": "BRL"},
}


def resolve(code: str) -> dict:
    """Return the marketplace row for a code, or raise with the valid codes."""
    key = (code or "us").strip().lower()
    if key not in MARKETPLACES:
        valid = ", ".join(sorted(MARKETPLACES))
        raise SystemExit(f"Unknown marketplace '{code}'. Valid codes: {valid}")
    return MARKETPLACES[key]


def region_for(code: str) -> str:
    return resolve(code)["region"]


def domain_for_region(region: str) -> str:
    """The Amazon domain of an API region code.

    The browser read builds its own address, so it needs the domain and not
    the region. The two are different values for the same marketplace.
    """
    key = (region or "").strip().upper()
    for row in MARKETPLACES.values():
        if row["region"] == key:
            return row["domain"]
    regions = ", ".join(sorted({row["region"] for row in MARKETPLACES.values()}))
    raise SystemExit(f"Unknown region '{region}'. The regions of the API are: {regions}")


def currency_for(region: str) -> str:
    """The ISO currency code of a marketplace region.

    A region the table does not hold has no currency this collection can
    name, and the caller falls back to the bare symbol it printed before.
    """
    key = (region or "").strip().upper()
    for row in MARKETPLACES.values():
        if row["region"] == key:
            return row["currency"]
    return "$"
