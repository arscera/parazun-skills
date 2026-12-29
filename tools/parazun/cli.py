"""The shared command line of this collection.

Every skill script in this collection is a thin wrapper over one command of
this module. The commands read the marketplace through the Parazun Amazon
Data API and print a readable report. The body of the answer goes to stdout
and the status goes to stderr.

Commands:

    autocomplete   the expanded autocomplete term set for a seed keyword
    landscape      the competitive read of one keyword
    listing        the listing read of one ASIN
    offers         the offer list of one ASIN
    reviews        the review scan of one ASIN
    rankings       the best sellers of a category
    related        the related products of one ASIN
    snapshot       the price snapshot of many ASINs, one request per ASIN
    categories     the category tree of a marketplace
    deals          the deals of the day
    seller         the profile of one seller
    newreleases    the new releases of a category
    departments    the departments of a marketplace
    descendants    the descendants of a category node
    snapshots      the price snapshot of many ASINs, one bulk read
    aliases        the search aliases of a marketplace
    auth           the credential of this machine

Every call to the API goes through the ``parazun`` command line client, which
owns the credential (the API key of the environment, the host environment
file, or the token of the sign in), the refresh of the token, the transport
and the timeout.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys

if __package__ in (None, ""):
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from parazun import analysis, autocomplete, marketplaces, reads, tables  # noqa: E402
from parazun.browser import (  # noqa: E402
    Browser,
    BrowserError,
    display_available,
    list_page_url,
    page_reader,
    provider,
    remote_signin,
    session_report,
    wait_for_the_sign_in,
)
from parazun.parazun_api import (  # noqa: E402
    DEFAULT_MIN_REVIEWS,
    Parazun,
    ParazunError,
    SUMMARIES_MAX_ASINS,
    SUMMARIES_PAGE_SIZE,
    SOURCE_ARCHIVE,
    SOURCE_BROWSER,
    default_review_source,
    is_missing_asin,
)

# The sources of a review read. "auto" lets the region choose, and the rule
# of that choice is in the client, so the command line holds no copy of it.
REVIEW_SOURCES = ("auto", SOURCE_ARCHIVE, SOURCE_BROWSER)

# The columns the landscape command prints. They live here, and not inside the
# command, so a gate can read what the command delivers and hold a skill to
# the fields it promises. One implementation, two callers.
#
# The column that holds the rating count is named "Ratings", because that is
# the quantity a search row carries. The published specification names the
# field `num_ratings`, and a search row carries no count of written reviews.
LANDSCAPE_COLUMNS = (
    "#", "ASIN", "Price", "List", "Rating", "Ratings",
    "Prime", "Badge", "Sponsored", "Stock", "Title",
)

# How many variation rows the listing command prints. The trim carries every
# variation, so the JSON report is complete. The table is a sample, and the
# command says so, so a reader never mistakes the table for the whole family.
VARIANT_ROWS = 20


def client() -> Parazun:
    return Parazun()


def _market(code: str) -> dict:
    return marketplaces.resolve(code)


def _money(market: dict):
    """The money formatter of one marketplace, so a price names its unit."""
    code = market.get("currency") or "$"
    return lambda value: tables.money(value, code)


def _review_source(named: str | None, region: str) -> str | None:
    """The source of a review read, or None when the region chooses it.

    "auto" is the region default, and the rule of that default lives in the
    client. The command line does not hold a second copy of it.
    """
    chosen = (named or "auto").strip().lower()
    if chosen == "auto":
        return default_review_source(region)
    return chosen


# -- the commands ------------------------------------------------------


def cmd_autocomplete(args) -> int:
    market = _market(args.marketplace)
    try:
        terms = autocomplete.mine(client(), args.keyword, market["region"])
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    if args.limit:
        terms = terms[: args.limit]
    if args.json:
        tables.emit({"keyword": args.keyword, "marketplace": args.marketplace,
                     "domain": market["domain"], "count": len(terms), "terms": terms})
        return 0
    print(f"# Autocomplete terms for '{args.keyword}' on {market['label']}")
    print(f"# marketplace: {args.marketplace} | domain: {market['domain']} | terms: {len(terms)}")
    print()
    for value in terms:
        print(value)
    return 0


def count_note(stats: dict) -> str:
    """The note that says what the count of the page is.

    The count Amazon reports has three sources in the producer: the real
    total, the count Amazon displays, which it caps at a thousand, and a
    default of ten when the page carries no statistics for the phrase. The
    answer cannot tell the first from the second, so it says so, and a
    statistics block that names no phrase carries no count at all. A default
    never reads as a market of ten products.
    """
    if stats.get("total_results") is None:
        return "the page carried no result statistics, so there is no count"
    if not (stats.get("keyword") or "").strip():
        return ("a default of the page and not a count: the statistics name no "
                "phrase, so they do not describe this search")
    return ("the count Amazon reports: the real total when the page carries "
            "it, the count Amazon displays otherwise. Amazon caps the count it "
            "displays at 1,000, so a count of 1,000 means 1,000 or more")


def cmd_landscape(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    try:
        body = client().search(args.keyword, region=market["region"])
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    rows = analysis.search_rows(body)
    stats = analysis.search_stats(body)
    top = analysis.top_rows(body, limit=args.limit)
    # The bands cover the rows the table prints, so the numbers and the table
    # beside them are one sample. A band over the whole page would measure a
    # population the reader never sees.
    prices = analysis.price_bands(top)
    reviews = analysis.review_bands(top)
    if args.json:
        tables.emit({"keyword": args.keyword, "marketplace": args.marketplace,
                     "region": market["region"], "stats": stats,
                     "rows_on_the_page": len(rows), "sample": len(top),
                     "prices": prices, "reviews": reviews, "top": top})
        return 0
    print(f"# Landscape: '{args.keyword}' on {market['label']}")
    print()
    print(f"Total results: {tables.number(stats.get('total_results'))} "
          f"({count_note(stats)})")
    print(f"Products on the page: {len(rows)}")
    print(f"Sample: the {len(top)} products of the table below. The price band, "
          f"the median rating and the median rating count cover these {len(top)}.")
    print(f"Price band (low / median / high): {money(prices['low'])} / "
          f"{money(prices['median'])} / {money(prices['high'])}")
    print(f"Median rating: {reviews['median_rating']} | rating band: {reviews['rating_band']}")
    print(f"Median rating count: {tables.number(reviews['median_rating_count'])} | "
          f"rating count band: {reviews['rating_count_band']}")
    print()
    print(tables.table(
        list(LANDSCAPE_COLUMNS),
        [[row.get("position"), row.get("asin"), money(row.get("price")),
          money(row.get("list_price")), row.get("avg_rating"),
          tables.number(row.get("num_ratings")),
          "yes" if row.get("prime") else "no",
          row.get("badge") or "",
          "yes" if row.get("sponsored") else "no",
          row.get("availability") or "",
          (row.get("title") or "")[:60]] for row in top],
    ))
    return 0


def cmd_listing(args) -> int:
    market = _market(args.marketplace)
    try:
        body = client().product(args.asin, region=market["region"])
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    summary = analysis.product_summary(body)
    if args.json:
        tables.emit(summary)
        return 0
    print(f"# Listing: {summary.get('asin')} on {market['label']}")
    print()
    print(f"Title: {summary.get('title')}")
    print(f"Brand: {summary.get('brand')}")
    currency = summary.get('currency') or market['currency']
    print(f"Price: {tables.money(summary.get('price'), currency)}")
    print(f"Rating: {summary.get('avg_rating')} from {tables.number(summary.get('num_ratings'))} ratings")
    print(f"Prime: {'yes' if summary.get('prime') else 'no'} | Amazon's Choice: {'yes' if summary.get('amazons_choice') else 'no'}")
    print(f"Availability: {summary.get('availability')}")
    print(f"Sold by: {summary.get('sold_by') or 'MISSING'}")
    print(f"Ships from: {summary.get('ships_from') or 'MISSING'}")
    print(f"Title length: {summary.get('title_length')} characters")
    print(f"Bullets: {summary.get('bullet_count')}")
    print(f"Description length: {summary.get('description_length')} characters")
    print(f"Description: {summary.get('description') or 'MISSING'}")
    print(f"Images: {summary.get('image_count')}")
    print(f"Best seller rank: {summary.get('best_seller_rank')}")
    print(f"Date first available: {summary.get('date_first_available') or 'MISSING'}")
    # The measurements the shared reader already carries. The text report
    # printed neither, so a skill that prescribes the text form could not read
    # the package dimensions or the weight the reader holds (F-11).
    print(f"Dimensions: {summary.get('dimensions') or 'MISSING'}")
    print(f"Weight: {summary.get('weight') or 'MISSING'}")
    print(f"Category path: {' > '.join(summary.get('categories') or [])}")
    variants = summary.get("variants") or []
    print(f"Variants: {len(variants)}")
    if variants:
        shown = variants[:VARIANT_ROWS]
        print(f"Variant table: the first {len(shown)} of the {len(variants)} "
              f"variations of this listing.")
        print()
        print(tables.table(
            ["Name", "ASIN", "Label", "Price"],
            [[(row.get("name") or "")[:40], row.get("asin"),
              row.get("label") or "",
              tables.money(row.get("price"), summary.get("currency") or "$")]
             for row in shown],
        ))
    print()
    for index, feature in enumerate(summary.get("features") or [], start=1):
        print(f"Bullet {index}: {feature}")
    return 0


def cmd_offers(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    try:
        body = client().offers(args.asin, region=market["region"])
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    summary = analysis.offer_summary(body)
    if args.json:
        tables.emit(summary)
        return 0
    print(f"# Offers: {args.asin} on {market['label']}")
    print()
    print(f"Offer count: {summary['offer_count']}")
    print(f"Price low / high: {money(summary['price_low'])} / {money(summary['price_high'])}")
    print(f"Conditions: {', '.join(summary['conditions']) or 'MISSING'}")
    print()
    print(tables.table(
        ["Price", "Sold by", "Ships from", "Condition", "Offer"],
        [[money(row.get("price")), row.get("sold_by"), row.get("ships_from"),
          row.get("condition"), (row.get("offer") or "")[:40]] for row in summary["rows"]],
    ))
    return 0


def cmd_reviews(args) -> int:
    """The review read: the pages of the review list, or the archive rows.

    The archive answers the US region, and the browser of the machine answers
    when the archive does not answer with enough reviews. The read of every
    other region is the browser read.
    """
    market = _market(args.marketplace)
    sort_by = args.sort_by
    source = _review_source(args.source, market["region"])
    if args.from_file:
        body = read_body_file(args.from_file)
    else:
        try:
            body = client().reviews(
                args.asin, market["region"], sort_by=sort_by, source=source,
                page=args.page, min_reviews=args.min_reviews,
                reviewer_type=args.reviewer_type, keyword=args.keyword,
                max_pages=args.pages, sleep=args.sleep, label=market["label"])
        except (ParazunError, BrowserError) as error:
            tables.fail(str(error))
            return 1
    if args.json:
        tables.emit(body)
        return 0
    if body.get("reviews_snapshot") is not None:
        print_snapshot_read(args.asin, market["label"], sort_by, body)
        return 0
    print_body_report(args.asin, market["label"], sort_by, body)
    return 0


def print_snapshot_read(asin: str, label: str, sort_by: str, body: dict) -> None:
    """Print the pages of a review read, and the state of the read.

    The read is a page, not a set of parsed reviews. The report says what the
    page was, so a reader never mistakes a stopped read for a clean set.
    """
    marketplace = body.get("reviews_marketplace") or label
    sort = body.get("reviews_sort") or sort_by
    reviewer_type = body.get("reviews_reviewer_type")
    keyword = body.get("reviews_keyword")
    print(f"# Reviews: {body.get('reviews_asin') or asin} on {marketplace} "
          f"(sorted by {sort}"
          + (f", {reviewer_type}" if reviewer_type else "")
          + (f", filtered by {keyword}" if keyword else "")
          + ")")
    print()
    print(f"Source: the browser of this machine | "
          f"pages: {body.get('reviews_pages')} | "
          f"stopped on: {body.get('reviews_stopped')} | "
          f"cap: {body.get('reviews_max_pages')} pages | "
          f"pause: {body.get('reviews_sleep_seconds')} s")
    note = body.get("reviews_note")
    if note:
        print(f"Note: {note}")
    summary = body.get("reviews_summary")
    if summary:
        print(summary)
    print("The collection does not parse the page. Read the reviews out of the "
          "snapshot below: the rating, the title, the date, the verified purchase "
          "flag, the review text, the helpful count and the profile name. A "
          "snapshot that holds no review says nothing about the review set of "
          "the product.")
    print()
    print(body.get("reviews_snapshot") or "")


def print_review_rows(rows: list) -> None:
    """The review rows of a read that answers the items themselves."""
    for review in rows:
        print(f"--- {review.get('rating')} star | {review.get('title')}")
        print(f"    date: {review.get('review_date')} | verified: {review.get('verified_purchase')}")
        print(f"    {str(review.get('review_text') or '')[:400]}")


def print_body_report(asin: str, label: str, sort_by: str, body: dict) -> None:
    """Print the report of a body of reviews.

    The body is either the answer of the API or a body the agent wrote out
    of a snapshot, and the report names which one it is. The source of the
    read is named, because an archive answer and a live answer carry
    different things, and the rating bands of the set are printed beside the
    histogram of the page, because they are different numbers.
    """
    reviews = analysis.review_rows(body)
    histogram = analysis.rating_histogram(body)
    note = body.get("reviews_note")
    source = str(body.get("reviews_source") or "")
    from_archive = source == "archive-2023"
    # the archive does not hold the product: the body names the live path as
    # its source, because the live path answered with no review item, and the
    # note says the archive does not cover it. The report names both.
    not_covered = (not reviews) and ("does not cover" in str(note or "").lower())
    print(f"# Reviews: {asin} on {label} (sorted by {sort_by})")
    print()
    print(f"Reviews read: {len(reviews)}")
    if not_covered:
        print("Source: the 2023 Amazon archive does not hold this product | "
              "the live path answered with no review item")
    elif from_archive:
        print(f"Source: the 2023 Amazon archive | "
              f"reviews in the set: {tables.number(body.get('reviews_total'))} | "
              f"pages at 20 a page: {tables.number(body.get('reviews_pages'))} | "
              f"complete: {'yes' if body.get('reviews_complete') else 'no'}")
    elif source:
        print(f"Source: {source} | "
              f"reviews in the set: {tables.number(body.get('reviews_total'))} | "
              f"complete: {'yes' if body.get('reviews_complete') else 'no'}")
    else:
        print(f"Source: the body the agent wrote from the snapshot | "
              f"complete: {'yes' if body.get('reviews_complete') else 'no'}")
    if note:
        print(f"Note: {note}")
    fallback = body.get("reviews_fallback")
    if fallback:
        print(f"Fallback: {fallback}")
    if analysis.review_paywall(body) and not not_covered:
        # a product the archive does not hold has no list that was cut, so the
        # paywall line would name a list that was never there
        print("Paywall: the review list is cut. The sample is partial.")
    if not reviews:
        if not_covered:
            print("The 2023 archive does not hold this product, and the live "
                  "path answered with no review item. That is not a product "
                  "with no reviews. Say that the read covered nothing.")
        else:
            print("The body covered no review. Say so in the report; do not "
                  "report a product with no reviews.")
    bands = body.get("insights") or []
    if bands:
        # The archive names the rating bands of the set, and the live path
        # names the aspects. The label follows the provider.
        print("Rating bands of the set:" if from_archive else "Bands of the set:")
        for band in bands:
            print(f"  {band.get('name')}")
    print("Rating histogram of the page read:")
    for star in (5, 4, 3, 2, 1):
        print(f"  {star} star: {histogram.get(star, 0)}")
    print()
    print_review_rows(reviews)
    return 0


def read_body_file(path: str) -> dict:
    """The body of a read that the agent wrote from a snapshot."""
    try:
        with open(path, encoding="utf-8") as handle:
            body = json.load(handle)
    except (OSError, ValueError) as error:
        tables.fail("The body file could not be read: %s" % error)
        raise SystemExit(1)
    if not isinstance(body, dict):
        tables.fail("The body file does not hold a review body.")
        raise SystemExit(1)
    return body


def _remote_signin_wanted() -> bool:
    """True when the sign-in must go through the bridge of a headless host.

    A host with no display cannot open the window the owner ruled the sign-in
    happens in, so the command takes the bridge route by itself. An explicit
    PARAZUN_BROWSER_REMOTE=0 keeps the direct path, and =1 forces the bridge on
    a host that does have a display.
    """
    override = os.environ.get("PARAZUN_BROWSER_REMOTE", "").strip().lower()
    if override in ("0", "false", "no", "off"):
        return False
    if override in ("1", "true", "yes", "on"):
        return True
    return not display_available()


def cmd_browser(args) -> int:
    """The browser of this machine: the session, the snapshot, the probe."""
    market = _market(args.marketplace)
    domain = market["domain"]
    if args.browser_command == "signin":
        if _remote_signin_wanted():
            return remote_signin.main(domain, market["label"])
        browser = Browser()
        try:
            browser.open("https://www.%s/" % domain)
            report = session_report(browser)
            if not report["signed_in"]:
                print("The browser window is open on %s. Sign in there with your "
                      "own account: the command waits for the session and never "
                      "types a password." % market["label"])
                report = wait_for_the_sign_in(browser)
        finally:
            browser.close()
        print("Amazon session of %s: %s"
              % (market["label"], "signed in" if report["signed_in"] else "not signed in"))
        print(f"Profile: {browser.profile}")
        if report["account_line"]:
            print("Account line: %s" % report["account_line"])
        if not report["signed_in"]:
            print("The wait ran out before the page answered as a signed-in "
                  "customer. Run the command again and sign in while it waits.")
        return 0 if report["signed_in"] else 1

    url = list_page_url(domain, args.asin, sort_by=args.sort_by, page=args.page,
                        keyword=args.keyword)
    browser = Browser()
    try:
        browser.open(url)
        text = browser.snapshot_text()
        address = browser.url()
        state = provider.page_state(address, text)
        if args.browser_command == "snapshot":
            path = browser.snapshot()
        else:
            path = ""
    finally:
        browser.close()
    if args.browser_command == "snapshot":
        target = args.snapshot_out or path
        written = write_snapshot_file(target, url, text, state)
        print(f"# Snapshot of {url}")
        print(f"# sign-in page: {'yes' if state['sign_in'] else 'no'} | "
              f"bot check: {'yes' if state['challenge'] else 'no'}")
        print()
        print(written)
        return 0
    # the probe: the page, as the browser read it
    print(f"# Probe of {url}")
    print(f"# sign-in page: {'yes' if state['sign_in'] else 'no'} | "
          f"bot check: {'yes' if state['challenge'] else 'no'}")
    print()
    print(text)
    return 0


def cmd_page(args) -> int:
    """The read of any page through the browser of this machine.

    The page of a retailer that is not Amazon, and the review page of that
    retailer. The read gives the agent the page as a snapshot and the state of
    the page, and the collection parses nothing.
    """
    body = page_reader.read_page(args.url)
    if args.json:
        tables.emit(body)
    else:
        print(f"# Page: {body['page_address']}")
        print(f"# requested: {body['page_requested']}")
        print(f"# state: {body['page_state']}")
        if body["page_note"]:
            print(f"# note: {body['page_note']}")
        print()
        print(body["page_snapshot"])
    # a page the read could not open is a failure of the read, and the exit
    # code says so, so a shell caller never reads an empty page as a success.
    return 1 if body["page_state"] == "failed" else 0


def write_snapshot_file(path: str, url: str, text: str, state: dict) -> str:
    """Write the snapshot of a page to a file, with its state in the header.

    The file is the page as the browser read it, and the header says what
    the page was. A file that cannot be written is an error, never a silent
    empty file.
    """
    header = [
        "# The review list page, as the browser read it.",
        "# url: %s" % url,
        "# sign-in page: %s | bot check: %s"
        % ("yes" if state.get("sign_in") else "no",
           "yes" if state.get("challenge") else "no"),
        "# The collection does not parse this page. Read the reviews out of it.",
        "",
    ]
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(header))
            handle.write(text)
    except OSError as error:
        tables.fail("The snapshot file could not be written: %s" % error)
        raise SystemExit(1)
    return path


def cmd_rankings(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    try:
        body = client().bestsellers_by_category(args.node_id, region=market["region"])
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    summary = analysis.ranking_summary(body)
    if args.json:
        tables.emit(summary)
        return 0
    name = summary.get("category")
    where = ("%s (node %s)" % (name, args.node_id) if name
             else "node %s" % args.node_id)
    print(f"# Best sellers of {where} on {market['label']}")
    print()
    print(f"Ranks read: {summary['rank_count']}")
    print(f"Price low / high: {money(summary['price_low'])} / {money(summary['price_high'])}")
    print(f"Median rating: {summary['median_rating']}")
    print()
    print(tables.table(
        ["Rank", "ASIN", "Price min", "Price max", "Rating", "Ratings", "Title"],
        [[row.get("rank"), row.get("asin"), money(row.get("price_min")),
          money(row.get("price_max")), row.get("avg_rating"),
          tables.number(row.get("num_ratings")), (row.get("title") or "")[:50]]
         for row in summary["rows"]],
    ))
    return 0


def cmd_related(args) -> int:
    market = _market(args.marketplace)
    try:
        body = client().related(args.asin, region=market["region"])
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    tables.emit(body)
    return 0


def cmd_snapshot(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    api = client()
    rows = []
    for asin in args.asins:
        try:
            body = api.product(asin, region=market["region"])
        except ParazunError as error:
            rows.append({"asin": asin, "error": str(error)})
            continue
        summary = analysis.product_summary(body)
        rows.append({
            "asin": asin,
            "title": summary.get("title"),
            "price": summary.get("price"),
            "availability": summary.get("availability"),
            "avg_rating": summary.get("avg_rating"),
            "num_ratings": summary.get("num_ratings"),
            "best_seller_rank": summary.get("best_seller_rank"),
        })
    # A listing that was not read is not a product with no price. The row it
    # would have printed leaves the table, the count says what was read, and
    # the command names every product it dropped and stops.
    unread = [row for row in rows if row.get("error")]
    read = [row for row in rows if not row.get("error")]
    if args.json:
        tables.emit({"marketplace": args.marketplace, "rows": rows,
                     "unread": unread})
    else:
        print(f"# Price snapshot of {len(read)} of {len(rows)} products on "
              f"{market['label']} (one request per ASIN)")
        print()
        print(tables.table(
            ["ASIN", "Price", "Availability", "Rating", "Ratings", "BSR", "Title"],
            [[row.get("asin"), money(row.get("price")), row.get("availability"),
              row.get("avg_rating"), tables.number(row.get("num_ratings")),
              row.get("best_seller_rank"), (row.get("title") or "")[:45]]
             for row in read],
        ))
    if unread:
        tables.fail(
            "The listing read of %d of %d products failed: %s. A product whose "
            "listing was not read is not a product with no price."
            % (len(unread), len(rows),
               "; ".join("%s (%s)" % (row.get("asin"), row.get("error"))
                         for row in unread)))
    return 0


def cmd_categories(args) -> int:
    market = _market(args.marketplace)
    try:
        body = client().categories(region=market["region"], parent_id=args.parent)
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    if args.json:
        tables.emit(body)
        return 0
    rows = analysis.category_rows(body)
    total = body.get("total")
    parent = "the marketplace" if args.parent is None else "node %s" % args.parent
    print(f"# The categories of {parent} on {market['label']}")
    print()
    print("Categories read: %d%s"
          % (len(rows), "" if total in (None, len(rows)) else " of %s" % total))
    print()
    print(tables.table(["Node id", "Name"],
                       [[row.get("node_id"), row.get("name")] for row in rows]))
    return 0


def cmd_deals(args) -> int:
    market = _market(args.marketplace)
    try:
        body = client().deals(region=market["region"], page=args.page)
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    rows = body.get("results") or []
    if args.json:
        tables.emit(body)
        return 0
    print(f"# Deals of the day on {market['label']}")
    print()
    print(tables.table(
        ["ASIN", "Discount", "Title"],
        [[row.get("asin"), tables.percent(row.get("percentage_discount_off")), (row.get("title") or "")[:60]] for row in rows],
    ))
    return 0


def cmd_seller(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    limits = {}
    if getattr(args, "products_limit", None) is not None:
        limits["products_limit"] = args.products_limit
    if getattr(args, "feedback_limit", None) is not None:
        limits["feedback_limit"] = args.feedback_limit
    try:
        body = client().seller(args.seller_id, region=market["region"],
                               include_products=args.include_products,
                               include_feedback=args.include_feedback, **limits)
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    profile = analysis.seller_profile(body)
    products = analysis.seller_summary(body)
    feedback = analysis.seller_feedback_rows(body)
    if args.json:
        tables.emit({"profile": profile, "products": products, "feedback": feedback})
        return 0
    print(f"# Seller: {profile.get('name') or args.seller_id} on {market['label']}")
    print()
    print(f"Seller id: {profile.get('seller_id')}")
    print(f"Rating: {profile.get('rating')} | reviews: {tables.number(profile.get('num_reviews'))}"
          f" | {profile.get('rating_text') or ''}")
    print(f"Rating last 30 days: {profile.get('rating_thirty')}"
          f" ({tables.number(profile.get('rating_thirty_count'))} ratings)")
    print(f"Rating last 90 days: {profile.get('rating_ninety')}"
          f" ({tables.number(profile.get('rating_ninety_count'))} ratings)")
    print(f"Rating last year: {profile.get('rating_year')}"
          f" ({tables.number(profile.get('rating_year_count'))} ratings)")
    print(f"Rating lifetime: {profile.get('rating_lifetime')}"
          f" ({tables.number(profile.get('rating_lifetime_count'))} ratings)")
    print(f"Products in the catalogue: {profile.get('product_count')}")
    print(f"Feedback entries read: {profile.get('feedback_count')}")
    if profile.get("returns"):
        print(f"Returns: {profile['returns'][:180]}")
    if profile.get("shipping_policies"):
        print(f"Shipping: {profile['shipping_policies'][:180]}")
    print()
    if products:
        print(tables.table(
            ["ASIN", "Price", "Rating", "Ratings", "Title"],
            [[row.get("asin"), money(row.get("price")), row.get("rating"),
              tables.number(row.get("num_ratings")), (row.get("title") or "")[:50]]
             for row in products],
        ))
    return 0


def cmd_newreleases(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    try:
        body = client().new_releases_by_category(args.node_id, region=market["region"])
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    summary = analysis.ranking_summary(body)
    if args.json:
        tables.emit(summary)
        return 0
    name = summary.get("category")
    where = ("%s (node %s)" % (name, args.node_id) if name
             else "node %s" % args.node_id)
    print(f"# New releases of {where} on {market['label']}")
    print()
    print(f"Ranks read: {summary['rank_count']}")
    print(f"Price low / high: {money(summary['price_low'])} / "
          f"{money(summary['price_high'])}")
    print(f"Median rating: {summary['median_rating']}")
    print()
    print(tables.table(
        ["Rank", "ASIN", "Price min", "Price max", "Rating", "Ratings", "Title"],
        [[row.get("rank"), row.get("asin"), money(row.get("price_min")),
          money(row.get("price_max")), row.get("avg_rating"),
          tables.number(row.get("num_ratings")), (row.get("title") or "")[:50]]
         for row in summary["rows"]],
    ))
    return 0


def cmd_departments(args) -> int:
    market = _market(args.marketplace)
    try:
        body = client().departments(region=market["region"])
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    rows = analysis.department_rows(body)
    if args.json:
        tables.emit({"marketplace": args.marketplace, "departments": rows})
        return 0
    print(f"# Departments on {market['label']}")
    print()
    print(tables.table(["Alias", "Name"],
                       [[row.get("alias"), row.get("name")] for row in rows]))
    return 0


def cmd_descendants(args) -> int:
    try:
        body = client().descendants(args.node_id, level=args.level)
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    rows = analysis.descendant_rows(body)
    if args.json:
        tables.emit({"node_id": args.node_id, "descendants": rows})
        return 0
    print(f"# Descendants of node {args.node_id}")
    print()
    print(f"Descendants read: {len(rows)}")
    print()
    print(tables.table(["Node id", "Name"],
                       [[row.get("node_id"), row.get("name")] for row in rows]))
    return 0


def cmd_snapshots(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    try:
        body = client().summaries_all(args.asins, region=market["region"])
    except ParazunError as error:
        if not is_missing_asin(error):
            tables.fail(str(error))
        # The bulk endpoint answers ONE status for the whole query, so a dead
        # ASIN refuses every ASIN of the query and the refusal names no subject.
        # The command probes the ASINs on their own and names the ones the
        # origin refuses, so the operator learns which subject is dead and not
        # only that the query returned nothing.
        probe = client().refused_asins(args.asins, region=market["region"])
        parts = ["The bulk read of %d ASIN(s) was refused: %s"
                 % (len(args.asins), error)]
        if probe["refused"]:
            parts.append("The origin refuses these ASINs: %s."
                         % ", ".join(probe["refused"]))
        if probe["unprobed"]:
            parts.append("These ASINs were not probed: %s."
                         % ", ".join(probe["unprobed"]))
        if probe["stopped"]:
            parts.append("The probe stopped on a refusal that is not a missing "
                         "ASIN: %s" % probe["stopped"])
        tables.fail(" ".join(parts))
        return 1
    rows = analysis.summary_table(body)
    # A row that carries no price is NOT a price. Measured 2026-12-07: a bulk
    # read can answer HTTP 200 with a full card and a null price, and the
    # coverage gate of the client does not catch it, because it raises only
    # when a requested ASIN is MISSING. The command names the ASINs it could
    # not price and exits non-zero, so a caller never reads a null as a
    # measured price.
    unpriced = [row.get("asin") for row in rows if row.get("price") is None]
    if args.json:
        tables.emit({"marketplace": args.marketplace, "count": len(rows),
                     "rows": rows, "unpriced": unpriced})
    else:
        print(f"# Price snapshot of {len(rows)} products on {market['label']} "
              f"(one request per page, a page holds {SUMMARIES_PAGE_SIZE} ASINs, "
              f"a request carries {SUMMARIES_MAX_ASINS} ASINs at most)")
        print()
        print(tables.table(
            ["ASIN", "Price", "List price", "Availability", "Rating", "Ratings",
             "best_seller", "Title"],
            [[row.get("asin"), money(row.get("price")), money(row.get("list_price")),
              row.get("availability"),
              row.get("avg_rating"), tables.number(row.get("num_ratings")),
              row.get("best_seller"), (row.get("title") or "")[:45]] for row in rows],
        ))
    if unpriced:
        tables.fail(
            f"No price was read for {len(unpriced)} of {len(rows)} products on "
            f"{market['label']}: {', '.join(str(asin) for asin in unpriced)}. "
            "The read did not price these products for this marketplace."
        )
    return 0


def cmd_aliases(args) -> int:
    market = _market(args.marketplace)
    try:
        body = client().search_aliases(region=market["region"])
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    rows = analysis.alias_rows(body)
    if args.json:
        tables.emit({"marketplace": args.marketplace, "aliases": rows})
        return 0
    print(f"# Search aliases on {market['label']}")
    print()
    print(f"Aliases read: {len(rows)}")
    print()
    print(tables.table(["Alias", "Name"],
                       [[row.get("search_alias"), row.get("name")] for row in rows]))
    return 0


def _credentials_path() -> str:
    """The path of the credentials file of the Parazun CLI."""
    directory = os.environ.get("PARAZUN_CONFIG_DIR", "").strip()
    if not directory:
        directory = os.path.expanduser("~/.config/parazun")
    return os.path.join(directory, "credentials.json")


def _host_file_has_key() -> bool:
    """True when the host environment file carries the API key."""
    try:
        with open(os.path.expanduser("~/.env"), encoding="utf-8") as handle:
            for line in handle:
                if line.startswith("PARAZUN_API_KEY="):
                    value = line.split("=", 1)[1].strip().strip('"').strip("'")
                    if value:
                        return True
    except OSError:
        pass
    return False


def cmd_auth(args) -> int:
    binary = shutil.which("parazun")
    signed_in = False
    token_expired = None
    credentials_file = _credentials_path()
    if binary:
        try:
            result = subprocess.run([binary, "auth", "status"],
                                    capture_output=True, text=True, timeout=30)
        except (OSError, subprocess.TimeoutExpired):
            result = None
        if result is not None:
            signed_in = result.returncode == 0
            output = result.stdout + result.stderr
            if signed_in:
                for line in output.splitlines():
                    text = line.strip()
                    if text.startswith("File:"):
                        credentials_file = text.split(":", 1)[1].strip()
                if "The token is past its hour" in output:
                    token_expired = True
                elif "The token is alive" in output:
                    token_expired = False
    in_the_environment = bool(os.environ.get("PARAZUN_API_KEY", "").strip())
    host_file = _host_file_has_key() if not in_the_environment else False
    if in_the_environment:
        key_source = "the environment"
    elif host_file:
        key_source = "the host environment file"
    else:
        key_source = "nowhere"
    has_key = in_the_environment or host_file
    if has_key:
        credential = "the API key of the machine"
    elif signed_in:
        credential = "the token of the sign in"
    else:
        credential = "none"
    state = {
        "api_key": bool(has_key),
        "api_key_source": key_source,
        "api_key_in_the_environment": in_the_environment,
        "credentials_file": credentials_file,
        "signed_in": signed_in,
        "token_expired": token_expired if signed_in else None,
        "cli_on_the_path": binary is not None,
        "credential": credential,
    }
    if args.json:
        tables.emit(state)
        return 0
    print("# The credential of this machine")
    print()
    print(f"Credential in use   : {state['credential']}")
    print(f"API key of the box  : {'yes' if state['api_key'] else 'no'}"
          f" ({state['api_key_source']})")
    print(f"Signed in           : {'yes' if state['signed_in'] else 'no'}")
    if state["signed_in"]:
        print(f"Token expired       : {'yes' if state['token_expired'] else 'no'}")
    print(f"Credentials file    : {state['credentials_file']}")
    print(f"Parazun CLI on path : {'yes' if state['cli_on_the_path'] else 'no'}")
    print()
    print("Sign in with the device grant: parazun auth login")
    print("A machine caller carries the key instead: PARAZUN_API_KEY")
    print("The key of the environment wins over the token of the sign in.")
    return 0


# -- the composite reads ------------------------------------------------


def cmd_competitors(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    try:
        report = reads.competitor_set(client(), args.keyword, market["region"], args.top)
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    if args.reviews:
        asins = [row["asin"] for row in report["competitors"] if row.get("asin")][:args.top]
        report["reviews"] = reads.competitor_reviews(
            client(), asins, market["region"],
            source=_review_source(args.source, market["region"]),
            min_reviews=args.min_reviews)
    # A competitor whose listing was not read is not a competitor with no
    # price. The row leaves the table, the count says what was read, and the
    # command names every competitor it dropped and stops.
    # A competitor whose listing was not read is not a competitor with no
    # price. The row LEAVES the set, the count says what was read, the bands
    # are the bands of the set that is printed, and the command names every
    # competitor it dropped and stops.
    attempted = len(report["competitors"])
    unread = [row for row in report["competitors"] if row.get("error")]
    read = [row for row in report["competitors"] if not row.get("error")]
    report["competitors"] = read
    report["unread"] = unread
    report["competitors_attempted"] = attempted
    if read:
        report["price_band"] = analysis.price_bands(
            [{"price": row.get("search_price")} for row in read])
        report["rating_bands"] = analysis.review_bands(
            [{"avg_rating": row.get("search_rating"),
              "num_ratings": row.get("search_reviews")} for row in read])
    if args.json:
        tables.emit(report)
    else:
        print(f"# Competitors of '{args.keyword}' on {market['label']}")
        print()
        print(f"Results on the page: {tables.number(report.get('total_results'))} "
              f"({count_note(report.get('stats') or {})})")
        print(f"Competitors read: {len(read)} of {attempted}")
        band = report.get("price_band") or {}
        print(f"Price band of the set: {money(band.get('low'))} / "
              f"{money(band.get('median'))} / {money(band.get('high'))}")
        rating = report.get("rating_bands") or {}
        median_rating = rating.get("median_rating")
        print(f"Rating band of the set: median rating "
              f"{'MISSING' if median_rating is None else median_rating} / "
              f"median rating count {tables.number(rating.get('median_rating_count'))} "
              f"({rating.get('rating_band') or 'no band'} / "
              f"{rating.get('rating_count_band') or 'no band'})")
        print()
        print(tables.table(
            ["#", "ASIN", "Price", "Rating", "Ratings", "Prime", "Sponsored", "BSR", "Title"],
            [[row.get("position"), row.get("asin"), money(row.get("price")),
              row.get("avg_rating"), tables.number(row.get("num_ratings")),
              "yes" if row.get("prime") else "no",
              "yes" if row.get("sponsored") else "no", row.get("best_seller_rank"),
              (row.get("title") or "")[:45]] for row in read],
        ))
        for entry in report.get("reviews") or []:
            if entry.get("error"):
                # A failed review read is a fact about the machine, and the
                # report says so. It is never an empty review section, because
                # an empty section reads as "this product has no reviews".
                tables.fail("The review read of %s failed: %s"
                            % (entry.get("asin"), entry["error"]))
                return 1
            print()
            print(f"--- {entry.get('asin')} | the review read | "
                  f"source: {entry.get('reviews_source')} | "
                  f"pages: {entry.get('reviews_pages')} | "
                  f"reviews in the set: {entry.get('reviews_total')} | "
                  f"read state: {entry.get('reviews_read_state')} | "
                  f"stopped on: {entry.get('reviews_stopped')}")
            if entry.get("reviews_note"):
                print(f"    {entry['reviews_note']}")
            if entry.get("reviews"):
                print_review_rows(entry["reviews"])
            else:
                print(entry.get("reviews_snapshot") or "")
    if unread:
        tables.fail(
            "The listing read of %d of %d competitors failed: %s. A competitor "
            "whose listing was not read is not a competitor with no price."
            % (len(unread), attempted,
               "; ".join("%s (%s)" % (row.get("asin"), row.get("error"))
                         for row in unread)))
    return 0


def cmd_niche(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    try:
        report = reads.niche_read(client(), args.seed, market["region"], args.heads)
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    if args.json:
        tables.emit(report)
        return 0
    print(f"# Terms of '{args.seed}' on {market['label']}")
    print()
    print(f"Terms read: {report.get('term_count')}")
    print()
    for term in report.get("terms") or []:
        print(term)
    if report.get("reads"):
        print()
        print(tables.table(
            ["Term", "Results", "Price low", "Price median", "Price high",
             "Median rating", "Median ratings"],
            [[read.get("term"), tables.number(read.get("total_results")),
              money((read.get("price_band") or {}).get("low")),
              money((read.get("price_band") or {}).get("median")),
              money((read.get("price_band") or {}).get("high")),
              (read.get("rating_bands") or {}).get("median_rating"),
              tables.number((read.get("rating_bands") or {}).get("median_rating_count"))]
             for read in report["reads"]],
        ))
        print()
        print("The head terms are the seed and the first terms of the sorted "
              "term set. The set is sorted alphabetically, so the head terms "
              "are not a ranking.")
        if report.get("brands_note"):
            print(report["brands_note"])
        for read in report["reads"]:
            # A failed read is a state and never a row of dashes. The table
            # prints nothing for a read that failed, so the reason is printed
            # here, and the count note of a failed read is not printed because
            # there is no count.
            if read.get("error"):
                print(f"The read of '{read.get('term')}' failed: {read['error']}")
                continue
            print(f"The result count of '{read.get('term')}' "
                  f"({count_note(read.get('stats') or {})})")
    return 0


def cmd_trending(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    try:
        report = reads.trending_read(client(), args.node_id, market["region"])
    except ParazunError as error:
        tables.fail(str(error))
        return 1
    if args.json:
        tables.emit(report)
        return 0
    name = ((report.get("new_releases") or {}).get("category")
            or (report.get("best_sellers") or {}).get("category"))
    where = ("%s (node %s)" % (name, args.node_id) if name
             else "node %s" % args.node_id)
    print(f"# What is rising in {where} on {market['label']}")
    print()
    for key, title in (("new_releases", "New releases"), ("best_sellers", "Best sellers")):
        section = report.get(key)
        if not section:
            print(f"{title}: {report.get(key + '_error', 'nothing read')}")
            continue
        print(f"## {title}: {section.get('rank_count')} ranks"
              f" | price {money(section.get('price_low'))} to"
              f" {money(section.get('price_high'))}")
        print()
        print(tables.table(
            ["Rank", "ASIN", "Price min", "Price max", "Rating", "Ratings", "Title"],
            [[row.get("rank"), row.get("asin"), money(row.get("price_min")),
              money(row.get("price_max")), row.get("avg_rating"),
              tables.number(row.get("num_ratings")), (row.get("title") or "")[:50]]
             for row in section.get("rows") or []],
        ))
        print()
    if report.get("deals"):
        print(f"## The deals of the day: {len(report['deals'])}")
        print()
        print(tables.table(["ASIN", "Discount", "Title"],
                           [[row.get("asin"), tables.percent(row.get("discount")),
                             (row.get("title") or "")[:55]] for row in report["deals"]]))
    return 0


def cmd_estimate(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    report = reads.estimate_read(client(), args.asin, market["region"])
    if report.get("error"):
        tables.fail(report["error"])
        return 1
    if args.json:
        tables.emit(report)
        return 0
    print(f"# Estimate read of {args.asin} on {market['label']}")
    print()
    print(f"Title: {report.get('title')}")
    print(f"Price: {money(report.get('price'))}")
    print(f"Rating: {report.get('avg_rating')} from {tables.number(report.get('num_ratings'))} ratings")
    print(f"Best seller rank: {report.get('best_seller_rank')}")
    print(f"Category path: {' > '.join(report.get('categories') or [])}")
    print(f"Dimensions: {report.get('dimensions')}")
    print(f"Weight: {report.get('weight')}")
    print()
    print("The API carries the rank. It carries no sales figure and no volume.")
    return 0


def cmd_authenticity(args) -> int:
    market = _market(args.marketplace)
    report = reads.authenticity_read(client(), args.asin, market["region"],
                                     source=_review_source(args.source,
                                                          market["region"]),
                                     min_reviews=args.min_reviews)
    if report.get("error"):
        tables.fail(report["error"])
        return 1
    if args.json:
        tables.emit(report)
        return 0
    print(f"# Review authenticity read of {args.asin} on {market['label']}")
    print()
    print(f"Review source: {report.get('reviews_source') or 'browser'} | "
          f"read state: {report.get('reviews_read_state') or 'unknown'} | "
          f"pages: {report.get('reviews_pages')} | "
          f"reviews in the set: {report.get('reviews_total')} | "
          f"stopped on: {report.get('reviews_stopped')}")
    if report.get("reviews_note"):
        print()
        print(report["reviews_note"])
    print()
    if report.get("reviews_read_state") == "archive":
        print("The read answered the review items themselves. Answer what the "
              "skill asks for: the rating mix, the share of verified "
              "purchases, the reviews that share one day, and the length of "
              "the review bodies. The set is the 2023 archive, so say the "
              "vintage with every number.")
        print()
        print_review_rows(report.get("reviews") or [])
        return 0
    if report.get("reviews_read_state") == "not-covered":
        print("The 2023 archive does not hold this product and the browser of "
              "the machine added nothing. That is not a product with no "
              "reviews. Say the read covered nothing.")
        return 0
    if report.get("reviews_read_state") == "fallback":
        print("The 2023 archive did not answer with enough reviews, so the "
              "browser of the machine answered. The read is the page of the "
              "browser: read the reviews out of the snapshot.")
        print()
        print(report.get("reviews_snapshot") or "")
        return 0
    print("The read does not parse the page. Read the reviews out of the "
          "snapshot and answer what the skill asks for: the rating mix, the "
          "share of verified purchases, the reviews that share one day, and "
          "the length of the review bodies.")
    print()
    print(report.get("reviews_snapshot") or "")
    return 0


def cmd_watch(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    report = reads.watch_read(client(), args.asins, market["region"])
    if report.get("error"):
        tables.fail(report["error"])
        return 1
    if args.json:
        tables.emit(report)
        return 0
    print(f"# Watch read of {len(args.asins)} products on {market['label']}")
    print()
    print(tables.table(
        ["ASIN", "Price", "Availability", "Rating", "Ratings", "best_seller",
         "Title"],
        [[row.get("asin"), money(row.get("price")), row.get("availability"),
          row.get("avg_rating"), tables.number(row.get("num_ratings")),
          row.get("best_seller"), (row.get("title") or "")[:45]]
         for row in report.get("rows") or []],
    ))
    return 0


def cmd_hijackers(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    report = reads.hijackers_read(client(), args.asin, market["region"])
    if report.get("error"):
        tables.fail(report["error"])
        return 1
    if args.json:
        tables.emit(report)
        return 0
    print(f"# The sellers of {args.asin} on {market['label']}")
    print()
    print(f"Offers: {report.get('offer_count')}")
    print(f"Price low / high: {money(report.get('price_low'))} / "
          f"{money(report.get('price_high'))}")
    print(f"Conditions: {', '.join(report.get('conditions') or []) or 'MISSING'}")
    print(f"Seller ids in the answer: {report.get('seller_ids_in_the_answer')}")
    if report.get("seller_note"):
        print()
        print(report["seller_note"])
    print()
    print(tables.table(
        ["Seller id", "Sold by", "Price", "Condition", "Rating", "Ratings", "Legal name"],
        [[row.get("seller_id"), (row.get("sold_by") or "")[:22],
          money(row.get("price")), row.get("condition"),
          (row.get("seller") or {}).get("rating"),
          tables.number((row.get("seller") or {}).get("num_reviews")),
          (row.get("seller") or {}).get("legal_name")]
         for row in report.get("sellers") or []],
    ))
    return 0


def cmd_compare(args) -> int:
    market = _market(args.marketplace)
    money = _money(market)
    report = reads.compare_read(client(), args.asins, market["region"],
                                source=_review_source(args.source,
                                                     market["region"]),
                                min_reviews=args.min_reviews)
    if args.json:
        tables.emit(report)
        return 0
    print(f"# Comparison of {len(args.asins)} listings on {market['label']}")
    print()
    # No Images column: the live answer of GET /product carries no image
    # list, so the count was 0 on every listing measured. A column that a
    # read never fills states a count it did not make.
    print(tables.table(
        ["ASIN", "Price", "Rating", "Ratings", "Bullets", "BSR", "Title"],
        [[row.get("asin"), money(row.get("price")), row.get("avg_rating"),
          tables.number(row.get("num_ratings")), row.get("bullet_count"),
          row.get("best_seller_rank"),
          (row.get("title") or "")[:45]] for row in report.get("listings") or []],
    ))
    for row in report.get("listings") or []:
        if row.get("reviews_error"):
            # A failed review read is a fact about the machine, and the
            # report says so. It is never an empty review section, because
            # an empty section reads as "this product has no reviews".
            tables.fail("The review read of %s failed: %s"
                        % (row.get("asin"), row["reviews_error"]))
            return 1
        state = row.get("reviews_read_state")
        if state and state != "snapshot":
            print()
            print(f"--- {row.get('asin')}: the review read state is {state}.")
            if row.get("reviews_note"):
                print(f"    {row['reviews_note']}")
        if row.get("reviews"):
            print()
            print(f"--- {row.get('asin')}: the review rows, from the "
                  f"{row.get('reviews_source')}")
            print(f"    reviews in the set: {row.get('reviews_total')} | "
                  f"complete: {'yes' if row.get('reviews_complete') else 'no'}")
            print_review_rows(row["reviews"])
            continue
        if row.get("reviews_snapshot"):
            print()
            print(f"--- {row.get('asin')}: the review pages, as the browser read them")
            print(f"    pages: {row.get('reviews_pages')} | "
                  f"stopped on: {row.get('reviews_stopped')}")
            print(row["reviews_snapshot"])
    return 0


# -- the parser --------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="The shared Amazon read commands.")
    sub = parser.add_subparsers(dest="command", required=True)

    def add_market(sub_parser, keyword=False):
        sub_parser.add_argument("--marketplace", "-m", default="us", help="Marketplace code. Default: us")
        sub_parser.add_argument("--json", action="store_true", help="Print the report as JSON.")
        if keyword:
            sub_parser.add_argument("keyword", help="The keyword to read.")
        return sub_parser

    def add_source(sub_parser):
        sub_parser.add_argument("--source", default="auto",
                                choices=list(REVIEW_SOURCES),
                                help="The source of the review read: auto, archive or "
                                     "browser. auto lets the region choose, and the "
                                     "archive answers the US region only. Default: auto")
        sub_parser.add_argument("--min-reviews", type=int, default=DEFAULT_MIN_REVIEWS,
                                help="How many review items the archive must answer "
                                     "with. Below that the browser of the machine "
                                     "answers instead. Default: %d" % DEFAULT_MIN_REVIEWS)
        return sub_parser

    add_market(sub.add_parser("autocomplete", help="The expanded autocomplete term set."), keyword=True)
    add_market(sub.add_parser("landscape", help="The competitive read of one keyword."), keyword=True)
    autocomplete_parser = sub.choices["autocomplete"]
    autocomplete_parser.add_argument("--limit", type=int, default=0,
                                     help="Print at most this many terms. 0 prints all.")
    landscape_parser = sub.choices["landscape"]
    landscape_parser.add_argument("--limit", type=int, default=10,
                                   help="How many top rows to show. Default: 10")
    listing = add_market(sub.add_parser("listing", help="The listing read of one ASIN."))
    listing.add_argument("asin", help="The ASIN to read.")

    offers = add_market(sub.add_parser("offers", help="The offer list of one ASIN."))
    offers.add_argument("asin", help="The ASIN to read.")

    reviews = add_market(sub.add_parser("reviews", help="The review read of one ASIN."))
    add_source(reviews)
    reviews.add_argument("asin", help="The ASIN to read.")
    reviews.add_argument("--sort-by", default="helpful", help="helpful, recent, or rating. Default: helpful")
    reviews.add_argument("--pages", type=int, default=None,
                          help="The cap of the list pages one read opens. Default: 5")
    reviews.add_argument("--sleep", type=float, default=None,
                          help="The pause between two page loads, in seconds. Default: 3")
    reviews.add_argument("--page", type=int, default=1,
                          help="The first list page to read. Default: 1")
    reviews.add_argument("--reviewer-type", default=None,
                          help="all_reviews or avp_only_reviews. Default: all_reviews")
    reviews.add_argument("--keyword", default=None,
                          help="The keyword the list page filters the reviews by.")
    reviews.add_argument("--from-file", default=None,
                          help="Read the body of a read that the agent wrote from a snapshot.")

    browser = sub.add_parser("browser", help="The browser of this machine: the session, the snapshot, the probe.")
    browser_sub = browser.add_subparsers(dest="browser_command", required=True)
    signin = add_market(browser_sub.add_parser("signin", help="Open Amazon and report the session."))
    snapshot = add_market(browser_sub.add_parser("snapshot", help="Open the review list page and write the page as a snapshot."))
    snapshot.add_argument("asin", help="The ASIN to read.")
    snapshot.add_argument("--sort-by", default="helpful", help="helpful, recent, or rating. Default: helpful")
    snapshot.add_argument("--page", type=int, default=1, help="The list page to open. Default: 1")
    snapshot.add_argument("--keyword", default=None, help="The keyword the page filters by.")
    snapshot.add_argument("--snapshot-out", default=None,
                           help="Write the snapshot to this file instead of the file the browser wrote.")
    probe = add_market(browser_sub.add_parser("probe", help="Open the review list page and print the page as the browser read it."))
    probe.add_argument("asin", help="The ASIN to read.")
    probe.add_argument("--sort-by", default="helpful", help="helpful, recent, or rating. Default: helpful")
    probe.add_argument("--page", type=int, default=1, help="The list page to open. Default: 1")
    probe.add_argument("--keyword", default=None, help="The keyword the page filters by.")

    page = sub.add_parser("page", help="The read of any page through the browser of this machine.")
    page.add_argument("url", help="The address of the page to read.")
    page.add_argument("--json", action="store_true", help="Print the report as JSON.")

    rankings = add_market(sub.add_parser("rankings", help="The best sellers of a category."))
    rankings.add_argument("--node-id", type=int, required=True, help="The category node id.")

    related = add_market(sub.add_parser("related", help="The related products of one ASIN."))
    related.add_argument("asin", help="The ASIN to read.")

    snapshot = add_market(sub.add_parser(
        "snapshot", help="The price snapshot of many ASINs, one request per ASIN."))
    snapshot.add_argument("asins", nargs="+", help="The ASINs to read.")

    categories = add_market(sub.add_parser("categories", help="The category tree of a marketplace."))
    categories.add_argument("--parent", type=int, default=None, help="The parent node id.")

    deals = add_market(sub.add_parser("deals", help="The deals of the day."))
    deals.add_argument("--page", type=int, default=1, help="The page to read. Default: 1")

    seller = add_market(sub.add_parser("seller", help="The profile of one seller."))
    seller.add_argument("seller_id", help="The id of the seller to read.")
    seller.add_argument("--include-products", default="1",
                        help="Read the catalogue of the seller. 1 or 0. Default: 1")
    seller.add_argument("--include-feedback", default="1",
                        help="Read the feedback of the seller. 1 or 0. Default: 1")
    seller.add_argument("--products-limit", type=int, default=None,
                        help="How many catalogue rows to ask for. The API default is 24.")
    seller.add_argument("--feedback-limit", type=int, default=None,
                        help="How many feedback entries to ask for. The API default is 5.")

    newreleases = add_market(sub.add_parser("newreleases", help="The new releases of a category."))
    newreleases.add_argument("--node-id", type=int, required=True, help="The category node id.")

    add_market(sub.add_parser("departments", help="The departments of a marketplace."))

    descendants = sub.add_parser("descendants", help="The descendants of a category node.")
    descendants.add_argument("--node-id", type=int, required=True, help="The category node id.")
    descendants.add_argument("--level", type=int, default=None, help="The level to read.")

    snapshots = add_market(sub.add_parser(
        "snapshots",
        help=f"The price snapshot of many ASINs, one request per page of "
             f"{SUMMARIES_PAGE_SIZE} ASINs."))
    snapshots.add_argument("asins", nargs="+", help="The ASINs to read.")

    add_market(sub.add_parser("aliases", help="The search aliases of a marketplace."))

    auth_parser = sub.add_parser("auth", help="The credential of this machine.")
    auth_parser.add_argument("--json", action="store_true", help="Print the report as JSON.")

    competitors = add_market(sub.add_parser("competitors", help="The competitor set of a keyword."))
    add_source(competitors)
    competitors.add_argument("keyword", help="The keyword to read.")
    competitors.add_argument("--top", type=int, default=5, help="How many competitors to read. Default: 5")
    competitors.add_argument("--reviews", action="store_true", help="Read the reviews of the competitors.")

    niche = add_market(sub.add_parser("niche", help="The term set and the head term read of a seed."))
    niche.add_argument("seed", help="The seed keyword to expand.")
    niche.add_argument("--heads", type=int, default=3, help="How many head terms to read. Default: 3")

    trending = add_market(sub.add_parser("trending", help="What is rising in a category."))
    trending.add_argument("--node-id", type=int, required=True, help="The category node id.")

    estimate = add_market(sub.add_parser("estimate", help="The read behind a sales estimate."))
    estimate.add_argument("asin", help="The ASIN to read.")

    authenticity = add_market(sub.add_parser("authenticity", help="The review authenticity read of an ASIN."))
    add_source(authenticity)
    authenticity.add_argument("asin", help="The ASIN to read.")

    watch = add_market(sub.add_parser("watch", help="The price and rating of many products in one call."))
    watch.add_argument("asins", nargs="+", help="The ASINs to read.")

    hijackers = add_market(sub.add_parser("hijackers", help="The sellers that offer an ASIN."))
    hijackers.add_argument("asin", help="The ASIN to read.")

    compare = add_market(sub.add_parser("compare", help="Two or more listings side by side."))
    add_source(compare)
    compare.add_argument("asins", nargs="+", help="The ASINs to read.")

    return parser


COMMANDS = {
    "autocomplete": cmd_autocomplete,
    "landscape": cmd_landscape,
    "listing": cmd_listing,
    "offers": cmd_offers,
    "reviews": cmd_reviews,
    "browser": cmd_browser,
    "page": cmd_page,
    "rankings": cmd_rankings,
    "related": cmd_related,
    "snapshot": cmd_snapshot,
    "categories": cmd_categories,
    "deals": cmd_deals,
    "seller": cmd_seller,
    "newreleases": cmd_newreleases,
    "departments": cmd_departments,
    "descendants": cmd_descendants,
    "snapshots": cmd_snapshots,
    "aliases": cmd_aliases,
    "auth": cmd_auth,
    "competitors": cmd_competitors,
    "niche": cmd_niche,
    "trending": cmd_trending,
    "estimate": cmd_estimate,
    "authenticity": cmd_authenticity,
    "watch": cmd_watch,
    "hijackers": cmd_hijackers,
    "compare": cmd_compare,
}


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return COMMANDS[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
