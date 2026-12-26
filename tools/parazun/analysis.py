"""Shared analysis over the Parazun Amazon Data API answers.

Every function here reads one documented response shape and returns plain
Python. The shapes come from the published OpenAPI specification:

* ``/search``  -> ``RecommendedSearchResults``
* ``/product`` -> ``Product``
* ``/product/offers``  -> ``Offers``
* ``/bestseller/by-category`` -> ``BestSellers``
* ``/product/summaries`` -> ``BulkProducts``
* ``/seller`` -> ``SellerProfile``
"""

from __future__ import annotations

import re
from statistics import median


def _amount(price):
    """Read the amount out of a ProductPrice or ProductPriceRange block."""
    if not price:
        return None
    if isinstance(price, (int, float)):
        return float(price)
    for key in ("amount", "min"):
        value = price.get(key)
        if value is not None:
            try:
                return float(value)
            except (TypeError, ValueError):
                return None
    return None


def _list_price(price):
    """Read the list price out of a ProductPrice block.

    The list price is the price the retailer had before the current one. It
    is the number a "was and now" line needs, and it is a number of its own:
    a price block that carries none reads as MISSING, never as the current
    price.
    """
    if not isinstance(price, dict):
        return None
    value = price.get("list_price")
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _top_end(price):
    """Read the high end out of a ProductPriceRange block."""
    if not price or not isinstance(price, dict):
        return None
    value = price.get("max")
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _seller_name(value):
    """The name of a seller, in either shape the answers use.

    The answer of ``/product`` carries a seller as an object with a name, a
    link, a seller id and the Amazon fulfilment flag. The row of an offer
    carries the name as a string. One reader reads both shapes, so the two
    answers cannot drift apart.
    """
    if isinstance(value, dict):
        return value.get("name")
    return value


def search_rows(body) -> list[dict]:
    """The result rows of a ``/search`` answer."""
    return list(body.get("results") or [])


def search_stats(body) -> dict:
    """The result statistics of a ``/search`` answer."""
    stats = body.get("result_stats") or {}
    return {
        "total_results": stats.get("total_results"),
        "keyword": stats.get("keyword"),
        "range_start": stats.get("range_start"),
        "range_end": stats.get("range_end"),
    }


def price_series(rows: list[dict]) -> list[float]:
    """Every price in a list of search rows."""
    prices = []
    for row in rows:
        value = _amount(row.get("price"))
        if value is not None:
            prices.append(value)
    return prices


def _row_reviews(row: dict) -> tuple:
    """The rating and the rating count of one search row, in either shape.

    A raw row carries them under "reviews", because that is the block the
    published specification names. A trimmed row carries them at the top
    level, because the trim flattens the block. The band readers read both,
    so the band of the printed sample and the band of the whole page come
    from the same reader and cannot drift apart.
    """
    reviews = row.get("reviews") or {}
    rating = row.get("avg_rating", reviews.get("avg_rating"))
    count = row.get("num_ratings", reviews.get("num_ratings"))
    return rating, count


def rating_series(rows: list[dict]) -> list[float]:
    """Every average rating in a list of search rows."""
    ratings = []
    for row in rows:
        rating, _count = _row_reviews(row)
        try:
            ratings.append(float(rating))
        except (TypeError, ValueError):
            continue
    return ratings


def rating_count_series(rows: list[dict]) -> list[int]:
    """Every rating count in a list of search rows.

    The field is the number of RATINGS, and the published specification names
    it `num_ratings`. A search row carries no count of written reviews, so a
    reader that calls this a review count names a quantity the row does not
    carry.
    """
    counts = []
    for row in rows:
        _rating, count = _row_reviews(row)
        try:
            counts.append(int(count))
        except (TypeError, ValueError):
            continue
    return counts


def band(values: list[float], low: float, high: float) -> str:
    """Label the middle of a list against a low and a high bound."""
    if not values:
        return "MISSING"
    middle = median(values)
    if middle <= low:
        return "low"
    if middle >= high:
        return "high"
    return "mid"


def price_bands(rows: list[dict]) -> dict:
    """The low, median, and high price of a list of search rows."""
    prices = sorted(price_series(rows))
    if not prices:
        return {"low": None, "median": None, "high": None, "count": 0}
    return {
        "low": round(prices[0], 2),
        "median": round(median(prices), 2),
        "high": round(prices[-1], 2),
        "count": len(prices),
    }


def review_bands(rows: list[dict]) -> dict:
    """The median rating and the median rating count of a list of rows.

    The band of the rating count is the band's own vocabulary: low at or
    under fifty, high at or over a thousand, mid between. A reference that
    reads the band names the same two bounds, so the number and the reading
    of the number cannot drift apart.
    """
    ratings = rating_series(rows)
    counts = rating_count_series(rows)
    return {
        "median_rating": round(median(ratings), 2) if ratings else None,
        "median_rating_count": int(median(counts)) if counts else None,
        "rating_band": band(ratings, 3.9, 4.4),
        "rating_count_band": band([float(count) for count in counts], 50, 1000),
    }


def top_rows(body, limit: int = 10) -> list[dict]:
    """The first rows of a ``/search`` answer, trimmed to the fields that matter.

    Every field a skill of the collection names about a search row is carried
    here: the position, the ASIN, the title, the price, the list price, the
    Prime flag, the badge, the sponsored flag, the best seller flag, the
    availability, the rating and the rating count. A field that the collection
    reads is a field a skill can be promised, so the trim carries it and the
    command prints it.
    """
    trimmed = []
    for row in search_rows(body)[:limit]:
        price = row.get("price")
        reviews = row.get("reviews") or {}
        trimmed.append({
            "position": row.get("position"),
            "asin": row.get("asin"),
            "title": row.get("title"),
            "price": _amount(price),
            "list_price": _list_price(price),
            "currency": price.get("currency") if isinstance(price, dict) else None,
            "prime": row.get("prime"),
            "badge": row.get("badge"),
            "sponsored": row.get("sponsored"),
            "best_seller": row.get("best_seller"),
            "availability": row.get("availability"),
            "avg_rating": reviews.get("avg_rating"),
            "num_ratings": reviews.get("num_ratings"),
        })
    return trimmed


def landscape(client, keyword: str, region: str = "US", limit: int = 10) -> dict:
    """The competitive read of one keyword on one marketplace.

    The bands cover the rows the command prints, so the numbers and the table
    beside them are one sample. A band over the whole page would measure a
    population the reader never sees.
    """
    body = client.search(keyword, region=region)
    rows = search_rows(body)
    top = top_rows(body, limit=limit)
    return {
        "keyword": keyword,
        "region": region,
        "stats": search_stats(body),
        "rows_on_the_page": len(rows),
        "sample": len(top),
        "prices": price_bands(top),
        "reviews": review_bands(top),
        "top": top,
    }


# -- reviews -----------------------------------------------------------


def review_rows(body) -> list[dict]:
    """The review rows of a body of reviews.

    A body of reviews is one the agent wrote out of a snapshot, in the shape
    the collection reads. The browser read itself carries no rows: the
    collection does not parse the page.
    """
    return list(body.get("reviews") or [])


def review_paywall(body) -> bool:
    """True when the answer says the review list is cut by a paywall."""
    return bool(body.get("reviews_paywall"))


def review_text(body) -> str:
    """Every review body joined, for term counting."""
    parts = []
    for review in review_rows(body):
        for key in ("title", "review_text"):
            value = review.get(key)
            if value:
                parts.append(str(value))
    return "\n".join(parts)


def rating_histogram(body) -> dict:
    """The count of reviews at each star level."""
    counts: dict[int, int] = {}
    for review in review_rows(body):
        try:
            stars = int(review.get("rating"))
        except (TypeError, ValueError):
            continue
        counts[stars] = counts.get(stars, 0) + 1
    return {star: counts.get(star, 0) for star in (5, 4, 3, 2, 1)}


def top_terms(text: str, limit: int = 25, stop: set[str] | None = None) -> list[tuple[str, int]]:
    """The most frequent words in a block of text, after the stop words."""
    stop = stop or set()
    words = re.findall(r"[a-zA-Z][a-zA-Z'\-]{2,}", text.lower())
    counts: dict[str, int] = {}
    for word in words:
        if word in stop:
            continue
        counts[word] = counts.get(word, 0) + 1
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:limit]


# -- offers ------------------------------------------------------------


def offer_rows(body) -> list[dict]:
    """The offer rows of a ``/product/offers`` answer."""
    return list(body.get("offers") or [])


def offer_summary(body) -> dict:
    """The price, seller, and condition read of an offer list."""
    rows = offer_rows(body)
    priced = []
    sellers = []
    conditions = []
    for row in rows:
        value = _amount(row.get("price"))
        if value is not None:
            priced.append(value)
        seller = _seller_name(row.get("sold_by"))
        if seller:
            sellers.append(seller)
        condition = row.get("condition")
        if condition:
            conditions.append(str(condition))
    return {
        "offer_count": len(rows),
        "price_low": round(min(priced), 2) if priced else None,
        "price_high": round(max(priced), 2) if priced else None,
        "sellers": sorted(set(sellers)),
        "conditions": sorted(set(conditions)),
        "rows": [
            {
                "price": _amount(row.get("price")),
                "sold_by": _seller_name(row.get("sold_by")),
                "ships_from": _seller_name(row.get("ships_from")),
                "condition": row.get("condition"),
                "offer": row.get("offer"),
            }
            for row in rows[:20]
        ],
    }


# -- product -----------------------------------------------------------


def _best_seller_rank(body) -> dict:
    """The best seller rank of a listing, in the shape the live answer uses.

    The live answer carries a list of ranks, one per category, and the first
    one is the rank of the category of the listing. An older answer carried
    one rank as an object, and both shapes are read.
    """
    value = body.get("best_seller_rank")
    if isinstance(value, list):
        if not value:
            return {"rank": None, "categories": []}
        first = value[0] if isinstance(value[0], dict) else {}
        return {
            "rank": first.get("rank"),
            "category": first.get("category"),
            "node_id": first.get("node_id"),
            "categories": [item.get("category") for item in value
                           if isinstance(item, dict)],
        }
    if isinstance(value, dict):
        return {"rank": value.get("rank"), "category": value.get("category"),
                "node_id": value.get("node_id"), "categories": [value.get("category")]}
    return {"rank": None, "category": None, "node_id": None, "categories": []}


def _image_count(images) -> int:
    """The number of images of a listing.

    The live answer carries a list of image blocks, and an older answer
    carried an object with the images inside it.
    """
    if isinstance(images, list):
        return len(images)
    if isinstance(images, dict):
        for key in ("all", "images", "hi_res", "large"):
            value = images.get(key)
            if isinstance(value, list):
                return len(value)
    return 0


def _description_text(value) -> str:
    """The description of a listing, whether it is a string or a list."""
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return "\n".join(str(item) for item in value)
    return ""


def _variant_rows(variants) -> list[dict]:
    """The variation rows of a listing, trimmed to the fields the command prints.

    The answer carries a list of variation blocks: the name, the ASIN, the
    link, the image, the label and the price. The trim carries the name, the
    ASIN, the label and the price, because those are the fields the listing
    command prints. A field the trim carries and no command prints is a
    promise the collection cannot keep, so the trim carries no other field.
    """
    rows = []
    for item in variants or []:
        if not isinstance(item, dict):
            continue
        rows.append({
            "name": item.get("name"),
            "asin": item.get("asin"),
            "label": item.get("label"),
            "price": _amount(item.get("price")),
        })
    return rows


def product_summary(body) -> dict:
    """The listing read of a ``/product`` answer."""
    price = body.get("price") or {}
    reviews = body.get("reviews") or {}
    images = body.get("images") or []
    bullets = body.get("features") or []
    info = body.get("info") or {}
    rank = _best_seller_rank(body)
    description = _description_text(body.get("description"))
    return {
        "asin": body.get("asin"),
        "title": body.get("title"),
        "brand": body.get("brand"),
        "price": _amount(price),
        "currency": price.get("currency"),
        "prime": body.get("prime"),
        "amazons_choice": body.get("amazons_choice"),
        "availability": body.get("availability"),
        "sold_by": _seller_name(body.get("sold_by")),
        "ships_from": _seller_name(body.get("ships_from")),
        "avg_rating": reviews.get("avg_rating"),
        "num_ratings": reviews.get("num_ratings"),
        "title_length": len(body.get("title") or ""),
        "bullet_count": len(bullets),
        "bullet_lengths": [len(str(item)) for item in bullets],
        "image_count": _image_count(images),
        "best_seller_rank": rank["rank"],
        "best_seller_category": rank["category"],
        "best_seller_categories": rank["categories"],
        "dimensions": info.get("dimensions"),
        "weight": info.get("weight"),
        "date_first_available": info.get("date_first_available"),
        "categories": [item.get("name") for item in (body.get("categories") or []) if isinstance(item, dict)],
        "description_length": len(description),
        "features": list(bullets),
        "description": description,
        "variants": _variant_rows(body.get("variants")),
    }


# -- rankings ----------------------------------------------------------


def ranking_rows(body) -> list[dict]:
    """The ranking rows of a ``/bestseller`` answer."""
    return list(body.get("rankings") or [])


def ranking_summary(body) -> dict:
    """The price and rating read of a best-seller ranking."""
    rows = ranking_rows(body)
    lows, highs, ratings = [], [], []
    for row in rows:
        price = row.get("price") or {}
        low = _amount(price)
        high = _top_end(price)
        if low is not None:
            lows.append(low)
        if high is not None:
            highs.append(high)
        reviews = row.get("reviews") or {}
        try:
            ratings.append(float(reviews.get("avg_rating")))
        except (TypeError, ValueError):
            continue
    return {
        "category": body.get("category"),
        "node_id": body.get("node_id"),
        "rank_count": len(rows),
        "price_low": round(min(lows), 2) if lows else None,
        "price_high": round(max(highs), 2) if highs else None,
        "median_rating": round(median(ratings), 2) if ratings else None,
        "rows": [
            {
                "rank": row.get("rank"),
                "asin": row.get("asin"),
                "title": row.get("title"),
                "price_min": _amount(row.get("price") or {}),
                "price_max": _top_end(row.get("price") or {}),
                "avg_rating": (row.get("reviews") or {}).get("avg_rating"),
                "num_ratings": (row.get("reviews") or {}).get("num_ratings"),
            }
            for row in rows[:25]
        ],
    }


# -- sellers -----------------------------------------------------------


def seller_products(body) -> list[dict]:
    """The catalogue rows of a ``/seller`` answer."""
    return list(body.get("products") or [])


def seller_summary(body) -> list[dict]:
    """The catalogue of a seller, trimmed."""
    rows = []
    for row in seller_products(body):
        rows.append({
            "asin": row.get("asin"),
            "title": row.get("title"),
            "price": _amount(row.get("price")),
            "rating": row.get("rating"),
            "num_ratings": row.get("num_ratings"),
        })
    return rows


def seller_profile(body) -> dict:
    """The profile of a seller, trimmed to the fields a reader acts on."""
    return {
        "seller_id": body.get("seller_id"),
        "name": body.get("name"),
        "legal_name": body.get("legal_name"),
        "rating": body.get("rating"),
        "num_reviews": body.get("num_reviews"),
        "rating_text": body.get("rating_text"),
        "rating_thirty": body.get("rating_thirty"),
        "rating_ninety": body.get("rating_ninety"),
        "rating_year": body.get("rating_year"),
        "rating_lifetime": body.get("rating_lifetime"),
        "rating_thirty_count": body.get("rating_thirty_count"),
        "rating_ninety_count": body.get("rating_ninety_count"),
        "rating_year_count": body.get("rating_year_count"),
        "rating_lifetime_count": body.get("rating_lifetime_count"),
        "ratings_data": body.get("ratings_data") or {},
        "about": body.get("about"),
        "returns": body.get("returns"),
        "guarantees": body.get("guarantees"),
        "shipping_policies": body.get("shipping_policies"),
        "marketplace_id": body.get("marketplace_id"),
        "storefront_link": body.get("storefront_link"),
        "product_count": len(seller_products(body)),
        "feedback_count": len(body.get("feedback") or body.get("reviews") or []),
    }


def seller_feedback_rows(body) -> list[dict]:
    """The feedback entries of a seller, trimmed."""
    rows = body.get("feedback") or body.get("reviews") or []
    return [
        {
            "rating": row.get("rating"),
            "text": row.get("text"),
            "rater": row.get("rater"),
            "date": row.get("date"),
            "was_suppressed": row.get("was_suppressed"),
        }
        for row in rows
    ]


# -- the other read surfaces ---------------------------------------------


def summary_rows(body) -> list[dict]:
    """The rows of a ``/product/summaries`` answer."""
    return list(body.get("results") or [])


def summary_table(body) -> list[dict]:
    """The summary rows, trimmed for a table."""
    return [
        {
            "asin": row.get("asin"),
            "title": row.get("title"),
            "price": row.get("price"),
            "currency": row.get("currency"),
            "list_price": row.get("list_price"),
            "availability": row.get("availability"),
            "avg_rating": row.get("avg_rating"),
            "num_ratings": row.get("num_ratings"),
            "prime": bool(row.get("prime")),
            "best_seller": row.get("best_seller"),
        }
        for row in summary_rows(body)
    ]


def category_rows(body) -> list[dict]:
    """The category rows of a ``/category`` answer."""
    return [row for row in (body.get("items") or []) if isinstance(row, dict)]


def department_rows(body) -> list[dict]:
    """The departments of a marketplace."""
    return list(body.get("departments") or [])


def descendant_rows(body) -> list[dict]:
    """The descendants of a category node."""
    return list(body.get("descendants") or [])


def alias_rows(body) -> list[dict]:
    """The search aliases of a marketplace."""
    return list(body.get("aliases") or [])
