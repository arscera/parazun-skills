"""The composite reads of the collection.

A composite read is a read that needs more than one operation of the API:
the competitor set and the listing of every competitor, the term set and the
search page of every head term, the price snapshot of many products.

Each one returns a plain dictionary. The command line prints it.
"""
from __future__ import annotations

from . import analysis
from .browser.driver import BrowserError
from .parazun_api import (ParazunError, browser_pages, DEFAULT_MIN_REVIEWS,
                          is_missing_asin)

# The state of the brand set of a head term. A search row carries no brand, so
# a read that reported an empty brand set would state that the page holds no
# brands, which is a fact about the market the read never measured.
BRANDS_NOTE = ("A search row carries no brand, so this read carries no brand "
               "set. The brand of a row is read one product at a time with "
               "the product read.")


def _leader_rows(body, limit: int) -> list[dict]:
    return analysis.top_rows(body, limit=limit)


def _review_read_state(body: dict) -> dict:
    """What the review read covered, so an empty read is never a clean set.

    The browser read hands over a page, so it cannot say that a product has
    no reviews and it cannot say that the set is complete. It says where the
    read stopped, and the agent says what the page holds.

    The archive read answers the review items themselves, so its state comes
    from the provider the answer names and from the note it carries.

    The states:

    - ``empty``: the read stopped on a sign-in or on a bot check, so no page
      was read.
    - ``partial``: the read stopped at the cap of the pages, so what it read
      is a part of the set.
    - ``snapshot``: the pages were delivered and the agent reads the reviews
      out of the snapshot.
    - ``archive``: the answer came from the 2023 archive, and it names the
      vintage in its note.
    - ``fallback``: the archive did not answer with enough reviews, and the
      browser of the customer answered instead.
    - ``not-covered``: the archive does not hold the product, and the browser
      of the customer added nothing. The product is not a product with no
      reviews.
    """
    source = str(body.get("reviews_source") or "")
    note = str(body.get("reviews_note") or "")
    stopped = str(body.get("reviews_stopped") or "")
    fallback = str(body.get("reviews_fallback") or "")
    if fallback and browser_pages(body) >= 1:
        state = "fallback"
    elif source == "archive-2023":
        state = "archive"
    elif "does not cover" in note.lower():
        state = "not-covered"
    elif stopped.startswith("a sign-in") or stopped.startswith("a bot check"):
        state = "empty"
    elif stopped.startswith("the cap"):
        state = "partial"
    else:
        state = "snapshot"
    return {
        "reviews_source": source or "browser",
        "reviews_pages": body.get("reviews_pages"),
        "reviews_total": body.get("reviews_total"),
        "reviews_stopped": body.get("reviews_stopped"),
        "reviews_complete": body.get("reviews_complete"),
        "reviews_note": body.get("reviews_note"),
        "reviews_fallback": body.get("reviews_fallback"),
        "reviews_read_state": state,
    }


def competitor_set(api, keyword: str, region: str, top: int = 5) -> dict:
    """The competitor set of a keyword, and the listing of every competitor."""
    body = api.search(keyword, region=region)
    rows = _leader_rows(body, top)
    competitors = []
    for row in rows:
        asin = row.get("asin")
        if not asin:
            continue
        entry = {"asin": asin, "position": row.get("position"),
                 "sponsored": row.get("sponsored"), "title": row.get("title"),
                 "search_price": row.get("price"), "search_rating": row.get("avg_rating"),
                 "search_reviews": row.get("num_ratings")}
        try:
            summary = analysis.product_summary(api.product(asin, region=region))
        except ParazunError as error:
            entry["error"] = str(error)
            competitors.append(entry)
            continue
        entry.update({
            "price": summary.get("price"),
            "avg_rating": summary.get("avg_rating"),
            "num_ratings": summary.get("num_ratings"),
            "prime": summary.get("prime"),
            "availability": summary.get("availability"),
            "best_seller_rank": summary.get("best_seller_rank"),
            "categories": summary.get("categories"),
            "brand": summary.get("brand"),
            "image_count": summary.get("image_count"),
        })
        competitors.append(entry)
    stats = analysis.search_stats(body)
    prices = analysis.price_bands(rows)
    reviews = analysis.review_bands(rows)
    return {
        "keyword": keyword,
        "region": region,
        "total_results": stats.get("total_results"),
        # The statistics block travels with the count, for the same reason as
        # the head term read above.
        "stats": stats,
        "price_band": prices,
        "rating_bands": reviews,
        "competitors": competitors,
    }


def competitor_reviews(api, asins: list[str], region: str,
                       source: str | None = None,
                       min_reviews: int = DEFAULT_MIN_REVIEWS) -> list[dict]:
    """The review pages of every ASIN of the list.

    The browser read hands the page to the reader. It does not parse the
    page, so the entry carries the snapshot of the page and the state of the
    read, and the agent reads the reviews out of it. The archive read
    answers the review items themselves, so the entry carries the rows as
    well.
    """
    out = []
    for asin in asins:
        entry = {"asin": asin}
        try:
            body = api.reviews(asin, region=region, source=source,
                               min_reviews=min_reviews)
        except (ParazunError, BrowserError) as error:
            entry["error"] = str(error)
            out.append(entry)
            continue
        entry.update(_review_read_state(body))
        entry["reviews_snapshot"] = body.get("reviews_snapshot") or ""
        entry["reviews"] = body.get("reviews") or []
        out.append(entry)
    return out


def niche_read(api, seed: str, region: str, heads: int = 3) -> dict:
    """The term set of a seed, from the autocomplete read, and the search page
    of every head term.

    A search row carries no brand, so this read carries no brand set: the
    brand of a row is a fact of the product read, and a read that reported an
    empty brand set would state that the page holds no brands. The report
    carries the note instead, and the command prints it.

    The head terms are the seed and the first terms of the sorted set. The set
    is sorted alphabetically, so the head terms are not a ranking.

    The term set comes from the autocomplete operation of the API. A refusal
    of that read propagates, because an empty set is not a market with no
    terms.
    """
    from . import autocomplete

    terms = autocomplete.mine(api, seed, region)
    head_terms = [seed] + [term for term in terms if term != seed][:heads]
    reads = []
    for term in head_terms:
        try:
            body = api.search(term, region=region)
        except ParazunError as error:
            reads.append({"term": term, "error": str(error)})
            continue
        rows = _leader_rows(body, limit=10)
        stats = analysis.search_stats(body)
        prices = analysis.price_bands(rows)
        reviews = analysis.review_bands(rows)
        reads.append({
            "term": term,
            "total_results": stats.get("total_results"),
            # The statistics block travels with the count, so the command can
            # say WHICH count it prints. The count has three sources in the
            # producer, and a reader that is not told which one it holds can
            # read a default of ten as a market of ten products.
            "stats": stats,
            "price_band": prices,
            "rating_bands": reviews,
        })
    return {"seed": seed, "region": region, "term_count": len(terms),
            "terms": terms, "reads": reads, "brands_note": BRANDS_NOTE}


def trending_read(api, node_id: int, region: str, with_deals: bool = True) -> dict:
    """The new releases and the best sellers of a node, and the deals."""
    out = {"node_id": node_id, "region": region}
    try:
        out["new_releases"] = analysis.ranking_summary(
            api.new_releases_by_category(node_id, region=region))
    except ParazunError as error:
        out["new_releases_error"] = str(error)
    try:
        out["best_sellers"] = analysis.ranking_summary(
            api.bestsellers_by_category(node_id, region=region))
    except ParazunError as error:
        out["best_sellers_error"] = str(error)
    if with_deals:
        try:
            body = api.deals(region=region)
            out["deals"] = [
                {"asin": row.get("asin"), "title": row.get("title"),
                 "discount": row.get("percentage_discount_off")}
                for row in (body.get("results") or [])
            ]
        except ParazunError as error:
            out["deals_error"] = str(error)
    return out


def estimate_read(api, asin: str, region: str) -> dict:
    """The read behind a sales estimate: the rank of the product and the set."""
    try:
        body = api.product(asin, region=region)
    except ParazunError as error:
        return {"asin": asin, "error": str(error)}
    summary = analysis.product_summary(body)
    return {
        "asin": asin,
        "title": summary.get("title"),
        "price": summary.get("price"),
        "avg_rating": summary.get("avg_rating"),
        "num_ratings": summary.get("num_ratings"),
        "best_seller_rank": summary.get("best_seller_rank"),
        "categories": summary.get("categories"),
        "dimensions": summary.get("dimensions"),
        "weight": summary.get("weight"),
    }


def authenticity_read(api, asin: str, region: str,
                      source: str | None = None,
                      min_reviews: int = DEFAULT_MIN_REVIEWS) -> dict:
    """The read that catches a manipulated review set.

    The page comes as a snapshot, and the agent reads the reviews out of it.
    What it looks for is written in the skill: the rating mix, the share of
    verified purchases, the reviews that share one day, and the length of
    the review bodies. The read itself cannot answer any of it, because the
    read does not parse the page.

    The archive read answers the review items themselves, so the rows are in
    the report and the size of the set is with them.
    """
    try:
        body = api.reviews(asin, region=region, source=source,
                           min_reviews=min_reviews)
    except (ParazunError, BrowserError) as error:
        return {"asin": asin, "error": str(error)}
    report = {"asin": asin,
              "reviews_snapshot": body.get("reviews_snapshot") or ""}
    report.update(_review_read_state(body))
    report["reviews"] = body.get("reviews") or []
    return report


def watch_read(api, asins: list[str], region: str) -> dict:
    """The price and the rating of many products, in one bulk read."""
    try:
        body = api.summaries_all(asins, region=region)
    except ParazunError as error:
        report = {"asins": asins, "error": str(error)}
        if is_missing_asin(error):
            # The bulk endpoint answers one status for the whole query, so the
            # refusal names no subject. The probe names the ASINs the origin
            # refuses, so a dead ASIN is never reported as a query that
            # returned nothing.
            probe = api.refused_asins(asins, region=region)
            report["refused"] = probe["refused"]
            report["unprobed"] = probe["unprobed"]
            if probe["refused"]:
                report["error"] = ("%s The origin refuses these ASINs: %s."
                                   % (error, ", ".join(probe["refused"])))
        return report
    return {"region": region, "rows": analysis.summary_table(body)}


def hijackers_read(api, asin: str, region: str, with_sellers: bool = True) -> dict:
    """The offers of a listing, and the profile of every seller that offers it.

    The live answer of the offers carries the name of the seller and not the
    id of the seller, so the profile of a seller is read only when the answer
    carries the id. The report says which is which.
    """
    try:
        body = api.offers(asin, region=region)
    except ParazunError as error:
        return {"asin": asin, "error": str(error)}
    summary = analysis.offer_summary(body)
    sellers = []
    ids_seen = 0
    for row in summary["rows"]:
        seller_id = row.get("seller_id")
        entry = {"seller_id": seller_id, "sold_by": row.get("sold_by"),
                 "price": row.get("price"), "condition": row.get("condition"),
                 "ships_from": row.get("ships_from")}
        if seller_id:
            ids_seen += 1
            if with_sellers:
                try:
                    profile = analysis.seller_profile(api.seller(seller_id, region=region))
                    entry["seller"] = {
                        "name": profile.get("name"),
                        "rating": profile.get("rating"),
                        "num_reviews": profile.get("num_reviews"),
                        "rating_lifetime": profile.get("rating_lifetime"),
                        "rating_thirty": profile.get("rating_thirty"),
                        "rating_year": profile.get("rating_year"),
                        "legal_name": profile.get("legal_name"),
                        "product_count": profile.get("product_count"),
                        "returns": profile.get("returns"),
                    }
                except ParazunError as error:
                    entry["seller_error"] = str(error)
        sellers.append(entry)
    report = {"asin": asin, "offer_count": summary["offer_count"],
              "price_low": summary["price_low"], "price_high": summary["price_high"],
              "conditions": summary["conditions"], "sellers": sellers,
              "seller_ids_in_the_answer": ids_seen}
    if not ids_seen:
        report["seller_note"] = (
            "The offer of the live answer carries the name of the seller and not the "
            "id of the seller, so the profile of a seller is not in this read. "
            "A seller id is needed for the profile, and the read says so rather "
            "than naming a seller it did not read.")
    return report


def compare_read(api, asins: list[str], region: str,
                 source: str | None = None,
                 min_reviews: int = DEFAULT_MIN_REVIEWS) -> dict:
    """Two or more listings side by side, with the review read of each."""
    listings = []
    for asin in asins:
        entry = {"asin": asin}
        try:
            summary = analysis.product_summary(api.product(asin, region=region))
        except ParazunError as error:
            entry["error"] = str(error)
            listings.append(entry)
            continue
        entry.update({
            "title": summary.get("title"),
            "brand": summary.get("brand"),
            "price": summary.get("price"),
            "avg_rating": summary.get("avg_rating"),
            "num_ratings": summary.get("num_ratings"),
            "bullet_count": summary.get("bullet_count"),
            "description_length": summary.get("description_length"),
            "image_count": summary.get("image_count"),
            "best_seller_rank": summary.get("best_seller_rank"),
            "categories": summary.get("categories"),
        })
        try:
            reviews = api.reviews(asin, region=region, source=source,
                                  min_reviews=min_reviews)
            entry["reviews_snapshot"] = reviews.get("reviews_snapshot") or ""
            entry["reviews"] = reviews.get("reviews") or []
            entry.update(_review_read_state(reviews))
        except (ParazunError, BrowserError) as error:
            entry["reviews_error"] = str(error)
        listings.append(entry)
    return {"region": region, "listings": listings}
