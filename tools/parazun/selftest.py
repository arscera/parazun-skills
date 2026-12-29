#!/usr/bin/env python3
"""The self test of the shared layer.

It runs without the network and without a credential, and it checks the
things a live call cannot check on a machine that is not signed in:

    the adapter over the Parazun command line client: the argv of the
    command, the parsed body, the status line and its headers
    the refusal of the client, with its status and its plain reason
    the message when the parazun client is not on the path
    the readers of the response shapes
    the bulk read of summaries: the request count, the pages, the
    chunking, and the short read
    the coverage gate at every place of the requested list, and the
    order of the rows
    the price tracker wrapper, run for real against a stand-in for the
    API on 127.0.0.1
    the numbers in the prose, against the constants of the bulk read

Usage:
    python3 tools/parazun/selftest.py
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import threading
from contextlib import redirect_stderr, redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import StringIO
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
if str(HERE.parent) not in sys.path:
    sys.path.insert(0, str(HERE.parent))

from parazun import analysis, cli, marketplaces, tables  # noqa: E402
from parazun.parazun_api import (  # noqa: E402
    Parazun,
    ParazunError,
    SUMMARIES_MAX_ASINS,
    SUMMARIES_PAGE_SIZE,
)

FAILURES = []


def check(name, condition, detail=""):
    if condition:
        print("PASS %s" % name)
    else:
        print("FAIL %s %s" % (name, detail))
        FAILURES.append(name)


def fake_cli(directory: Path, body: str, status: str = "HTTP 200 |",
             exit_code: int = 0, argv_path: Path | None = None) -> Path:
    """A fake ``parazun`` command that answers like the client.

    On success the body goes to stdout and the status line to stderr, with
    exit code 0. A refusal writes the body and the status line to stderr with
    exit code 1. The argv of the run is written to ``argv_path`` when given.
    """
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "parazun"
    lines = ["#!/usr/bin/env python3",
             "import json, sys"]
    if argv_path is not None:
        lines.append("open(%r, 'w').write(json.dumps(sys.argv[1:]))" % str(argv_path))
    if exit_code == 0:
        lines.append("sys.stdout.write(%r)" % body)
        lines.append("sys.stderr.write(%r)" % ((status or "") + "\n"))
    else:
        lines.append("sys.stderr.write(%r)" % (body + "\n"))
        lines.append("sys.stderr.write(%r)" % ((status or "") + "\n"))
    lines.append("sys.exit(%d)" % exit_code)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    os.chmod(path, 0o755)
    return path


class FakeCatalog(Parazun):
    """A client whose reads come from a fake catalogue.

    The bulk endpoint pages over the ASINs of the request, 48 of them per
    page, and it carries the page it is and the number of pages there are,
    the shape of the published answer. An ASIN in ``drop`` is not delivered
    anymore, and an ASIN in ``rename`` is delivered under its new ASIN. The
    pages can be delivered in reverse, so the order of the delivery is not
    the order of the request. No request of this client ever reaches the
    network.
    """

    def __init__(self, catalogue: dict, drop: set[str] | None = None,
                 rename: dict | None = None, page_count: bool = True,
                 delivery_order: str = "request"):
        super().__init__()
        self.catalogue = catalogue
        self.drop = drop or set()
        self.rename = rename or {}
        self.page_count = page_count
        self.delivery_order = delivery_order
        self.calls: list[dict] = []

    def get(self, path, **params):
        if path == "/product/summaries":
            wanted = [asin for asin in str(params.get("asins", "")).split(",") if asin]
            page = int(params.get("page", 1) or 1)
            start = (page - 1) * SUMMARIES_PAGE_SIZE
            asked = wanted[start:start + SUMMARIES_PAGE_SIZE]
            rows = []
            for asin in asked:
                if asin in self.drop or asin not in self.catalogue:
                    continue
                row = dict(self.catalogue[asin])
                row["asin"] = self.rename.get(asin, asin)
                rows.append(row)
            if self.delivery_order == "reverse":
                rows = list(reversed(rows))
            body = {"results": rows}
            if self.page_count:
                body["current_page"] = page
                body["num_pages"] = max(1, -(-len(wanted) // SUMMARIES_PAGE_SIZE))
            self.calls.append({"path": path, "asins": ",".join(wanted),
                               "page": page, "all": params.get("all"),
                               "rows": rows})
            return body
        if path == "/product":
            asin = params.get("asin")
            row = self.catalogue[asin]
            self.calls.append({"path": path, "asins": asin, "page": 1,
                               "all": None, "rows": []})
            return {
                "asin": asin,
                "title": row["title"],
                "price": {"amount": row["price"], "currency": row["currency"]},
                "reviews": {"avg_rating": row["avg_rating"],
                            "num_ratings": row["num_ratings"]},
                "availability": row["availability"],
                "best_seller_rank": [{"category": "Home", "node_id": 1,
                                      "rank": row["best_seller"]}],
                "prime": row["prime"],
            }
        raise AssertionError("the fake client does not answer %s" % path)


def fake_catalogue(count: int) -> dict:
    """A fake catalogue of products, one row per ASIN."""
    catalogue = {}
    for index in range(count):
        asin = "B%09d" % (index + 1)
        catalogue[asin] = {
            "asin": asin,
            "title": "Product %d" % (index + 1),
            "price": 10.0 + index,
            "currency": "USD",
            "list_price": 20.0 + index,
            "availability": "In Stock",
            "avg_rating": 4.0 + (index % 5) / 10,
            "num_ratings": 100 + index,
            "prime": 1,
            "best_seller": 1000 + index,
        }
    return catalogue


def fake_api_server(catalogue: dict):
    """A stand-in for the API on 127.0.0.1, and the paths it was asked for.

    The server answers the bulk endpoint with the rows of the fake
    catalogue, and it refuses every other path. It listens on a free port
    of the loopback interface only, so nothing outside the machine is
    contacted.
    """
    paths: list[str] = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            parts = urlparse(self.path)
            paths.append(parts.path)
            if parts.path != "/product/summaries":
                self.send_error(404, "the stand-in answers the bulk endpoint only")
                return
            query = parse_qs(parts.query)
            wanted = [asin for asin in query.get("asins", [""])[0].split(",") if asin]
            page = int(query.get("page", ["1"])[0] or 1)
            start = (page - 1) * SUMMARIES_PAGE_SIZE
            rows = [dict(catalogue[asin])
                    for asin in wanted[start:start + SUMMARIES_PAGE_SIZE]
                    if asin in catalogue]
            body = {"results": rows, "current_page": page,
                    "num_pages": max(1, -(-len(wanted) // SUMMARIES_PAGE_SIZE))}
            raw = json.dumps(body).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def log_message(self, *args):
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, paths


def dead_asin_watch(label: str, catalogue: dict, watched: list[str], dead_asin: str):
    """A watch with one dead ASIN must fail loud and name that ASIN.

    The read has to raise ParazunError. Any other outcome is a failure of
    the check, and it is named as one. The client and the message of the
    failure come back for the checks that read them.
    """
    api = FakeCatalog(catalogue, drop={dead_asin})
    message = ""
    try:
        body = api.summaries_all(watched, region="US")
        check("%s raises" % label, False,
              "the read returned %d rows and no error" % len(body.get("results") or []))
    except ParazunError as error:
        message = str(error)
        check("%s raises" % label, True)
        check("%s names the dead ASIN" % label,
              ": %s." % dead_asin in message, message)
        check("%s names no other ASIN" % label,
              message.count(dead_asin) == 1, message)
    except Exception as error:
        check("%s raises" % label, False,
              "the read died with %s: %s" % (type(error).__name__, error))
    return api, message


def stale_prose() -> list[str]:
    """The files whose numbers do not match the constants of the bulk read.

    The numbers live in tools/parazun/parazun_api.py. The cost line of the
    skill carries a copy of them, and the check on the skill runs everywhere.

    The fit record of the research repository carries a copy as well, and the
    generated research document is rendered from that record. **The record is
    an optional input**: it does not ship with the collection, so where it is
    absent the check on the skill is the whole check.
    """
    stale = []
    skill = ROOT / "skills" / "amazon-price-tracker" / "SKILL.md"
    cost = " ".join(skill.read_text(encoding="utf-8").split())
    needles = [
        "a page holds %d ASINs" % SUMMARIES_PAGE_SIZE,
        "a request carries %d ASINs at most" % SUMMARIES_MAX_ASINS,
        "a watch of %d watched ASINs costs %d requests" % (
            SUMMARIES_MAX_ASINS, -(-SUMMARIES_MAX_ASINS // SUMMARIES_PAGE_SIZE)),
    ]
    if not all(needle in cost for needle in needles):
        stale.append(str(skill.relative_to(ROOT)))

    fit = ROOT / "tools" / "research" / "parazun-fit.json"
    if not fit.exists():
        return stale
    records = json.loads(fit.read_text(encoding="utf-8"))
    api = ""
    for verdict in ("A", "B", "C"):
        for record in records[verdict]:
            if (record["repo"] == "nexscope-ai/Amazon-Skills"
                    and record["skillpath"] == "amazon-price-tracker"):
                api = record.get("api", "")
    if ("one request per page of %d ASINs" % SUMMARIES_PAGE_SIZE) not in api:
        stale.append(str(fit.relative_to(ROOT)))
    return stale


def watch_before(api, asins: list[str]):
    """The rows and the request count of the watch that reads one ASIN per request."""
    api.calls.clear()
    rows = []
    for asin in asins:
        summary = analysis.product_summary(api.product(asin, region="US"))
        rows.append({"asin": asin, "price": summary.get("price"),
                     "availability": summary.get("availability"),
                     "avg_rating": summary.get("avg_rating"),
                     "num_ratings": summary.get("num_ratings")})
    return rows, len(api.calls)


def watch_after(api, asins: list[str]):
    """The rows and the request count of the watch that reads the bulk endpoint."""
    api.calls.clear()
    rows = analysis.summary_table(api.summaries_all(asins, region="US"))
    return rows, len(api.calls)


def row_diff(before_rows: list[dict], after_rows: list[dict]) -> dict:
    """The rows of the two reads that do not carry the same values."""
    fields = ("price", "availability", "avg_rating", "num_ratings")
    left = {row["asin"]: tuple(row.get(field) for field in fields) for row in before_rows}
    right = {row["asin"]: tuple(row.get(field) for field in fields) for row in after_rows}
    return {asin: (left[asin], right.get(asin))
            for asin in left if left[asin] != right.get(asin)}


class FakeBrowser:
    """A browser that answers with snapshots, so the read can be tested.

    It is the positive marker of the browser path: the read runs, it takes
    the snapshot of every page, and the body carries the pages and the state
    of the read.
    """

    def __init__(self, pages, address=None):
        self.pages = list(pages)
        self.address = address or (
            "https://www.amazon.com/product-reviews/B000000001/"
            "?sortBy=helpful&pageNumber=1")
        self.opened = []
        self.visited = []

    def open(self, url):
        self.opened.append(url)
        return ""

    def goto(self, url):
        self.visited.append(url)
        return ""

    def snapshot_text(self):
        index = min(len(self.visited), len(self.pages) - 1)
        return self.pages[index]

    def url(self):
        return self.address

    def cookies(self):
        return []

    def close(self):
        return None


def check_landscape_sample():
    """The bands of the landscape read cover the rows the command prints.

    A band over the whole page measures a population the reader never sees,
    and the table beside it shows fewer rows. The command prints the size of
    the sample it used, the count it prints names its ceiling, and a
    statistics block that names no phrase carries no count at all.
    """

    def row(number, price, ratings, position):
        return {
            "asin": "B%09d" % number,
            "title": "A product %d" % number,
            "position": position,
            "price": {"amount": price, "currency": "USD"},
            "reviews": {"avg_rating": 4.2, "num_ratings": ratings},
        }

    rows = [row(1, 12.0, 20, 1), row(2, 15.0, 30, 2), row(3, 95.0, 2000, 3)]
    answer = {
        "results": rows,
        "result_stats": {"keyword": "portable blender", "total_results": 900,
                         "range_start": 1, "range_end": 48},
    }

    class _SearchOnly:
        """A client that answers one search and records nothing else."""

        def search(self, keyword, region="US", **extra):
            return answer

    cli.client = lambda: _SearchOnly()
    buffer = StringIO()
    with redirect_stdout(buffer):
        cli.cmd_landscape(cli.build_parser().parse_args(
            ["landscape", "portable blender", "--marketplace", "us", "--limit", "2"]))
    text = buffer.getvalue()

    check("the landscape table prints the Ratings column", "Ratings" in text, text[:400])
    check("the landscape table names the size of the sample",
          "the 2 products of the table below" in text, text[:400])
    check("the landscape command names the products on the page",
          "Products on the page: 3" in text, text[:400])
    check("the median rating count is the median of the sample and not of the page",
          "Median rating count: 25" in text, text[:400])
    check("the price band is the band of the sample",
          "12.00 USD / 13.50 USD / 15.00 USD" in text, text[:400])
    check("the price of a row names the currency of the marketplace",
          "13.50 USD" in text and "$" not in text, text[:600])
    check("the count names its ceiling", "1,000 or more" in text, text[:400])
    check("the count says which count it is", "the count Amazon reports" in text,
          text[:400])

    # The currency belongs to the marketplace the read is on, and not to the
    # dollar sign. A UK read prints the pound code after every amount.
    buffer = StringIO()
    with redirect_stdout(buffer):
        cli.cmd_landscape(cli.build_parser().parse_args(
            ["landscape", "portable blender", "--marketplace", "uk", "--limit", "2"]))
    uk_text = buffer.getvalue()
    check("a read on another marketplace prints its own currency",
          "13.50 GBP" in uk_text and "$" not in uk_text, uk_text[:600])
    check("the currency table names the unit of every marketplace",
          marketplaces.currency_for("US") == "USD"
          and marketplaces.currency_for("GB") == "GBP"
          and marketplaces.currency_for("JP") == "JPY",
          str(marketplaces.currency_for("JP")))

    # The band reader reads a trimmed row, so the band of the printed sample
    # and the band of the page come from the same reader.
    trimmed = analysis.top_rows(answer, limit=2)
    bands = analysis.review_bands(trimmed)
    check("the band reader reads a trimmed row",
          bands["median_rating_count"] == 25, str(bands))
    check("the band of the whole page is not the band of the sample",
          analysis.review_bands(rows)["median_rating_count"] == 30)

    # A statistics block that names no phrase carries no count.
    default_answer = {"results": rows,
                      "result_stats": {"keyword": "", "total_results": 10}}

    class _DefaultOnly:
        """A client that answers one search with a default count."""

        def search(self, keyword, region="US", **extra):
            return default_answer

    cli.client = lambda: _DefaultOnly()
    buffer = StringIO()
    with redirect_stdout(buffer):
        cli.cmd_landscape(cli.build_parser().parse_args(
            ["landscape", "portable blender", "--marketplace", "us"]))
    text = buffer.getvalue()
    check("a statistics block that names no phrase carries no count",
          "a default of the page and not a count" in text, text[:400])

    # A page with no statistics at all carries no count either.
    bare_answer = {"results": rows}

    class _BareOnly:
        """A client that answers one search with no statistics."""

        def search(self, keyword, region="US", **extra):
            return bare_answer

    cli.client = lambda: _BareOnly()
    buffer = StringIO()
    with redirect_stdout(buffer):
        cli.cmd_landscape(cli.build_parser().parse_args(
            ["landscape", "portable blender", "--marketplace", "us"]))
    text = buffer.getvalue()
    check("a page with no statistics carries no count",
          "the page carried no result statistics, so there is no count" in text,
          text[:400])


def check_count_note_readers():
    """Every command that prints a result count says WHICH count it prints.

    The count has three sources in the producer: the real total, the count
    Amazon displays, which it caps at a thousand, and a default of ten when the
    page carries no statistics for the phrase. A reader that is not told which
    one it holds can read a default of ten as a market of ten products, so the
    rule lives in `count_note` and every reader of the count calls it.
    """
    class _Reads:
        """A stand-in for the shared reads, with one head term of each state."""

        def niche_read(self, api, seed, region, heads):
            return {
                "seed": seed, "region": region, "term_count": 3,
                "terms": ["kettle", "glass kettle", "best kettle"],
                "reads": [
                    {"term": "kettle", "total_results": 900,
                     "stats": {"keyword": "kettle", "total_results": 900},
                     "price_band": {}, "rating_bands": {}, "brands": ["a"]},
                    {"term": "glass kettle", "total_results": 10,
                     "stats": {"keyword": "", "total_results": 10},
                     "price_band": {}, "rating_bands": {}, "brands": []},
                    {"term": "best kettle", "total_results": None,
                     "stats": {"keyword": "best kettle", "total_results": None},
                     "price_band": {}, "rating_bands": {}, "brands": []},
                    {"term": "kettle for tea", "error": "the read failed"},
                ],
            }

        def competitor_set(self, api, keyword, region, top):
            return {
                "keyword": keyword, "region": region, "total_results": 10,
                "stats": {"keyword": "", "total_results": 10},
                "price_band": {}, "rating_bands": {},
                "competitors": [{"asin": "B0TESTASIN1", "position": 1,
                                 "sponsored": False, "title": "a kettle",
                                 "search_price": None, "search_rating": None,
                                 "search_reviews": None, "price": None,
                                 "avg_rating": None, "num_ratings": None,
                                 "prime": False, "availability": "",
                                 "best_seller_rank": None, "categories": [],
                                 "brand": "a", "image_count": 1}],
            }

    original = cli.reads
    cli.reads = _Reads()
    try:
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_niche(cli.build_parser().parse_args(
                ["niche", "kettle", "--marketplace", "us"]))
        text = buffer.getvalue()
        check("the niche command says which count it prints",
              "the count Amazon reports" in text, text[:800])
        check("the niche command names a statistics block with no phrase",
              "a default of the page and not a count" in text, text[:800])
        check("the niche command names a page with no statistics",
              "the page carried no result statistics" in text, text[:800])
        check("the niche command prints the reason of a failed read",
              "The read of 'kettle for tea' failed: the read failed" in text,
              text[:800])

        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_competitors(cli.build_parser().parse_args(
                ["competitors", "kettle", "--marketplace", "us"]))
        text = buffer.getvalue()
        check("the competitor command says which count it prints",
              "a default of the page and not a count" in text, text[:800])
    finally:
        cli.reads = original


def check_shared_print_states():
    """The states the shared print path must name, and never print as data.

    A listing that was not read is not a product with no price, a rating count
    is not a review count, a category tree is not a JSON blob, and a currency
    code never fuses with the amount it belongs to.
    """
    class _Reads:
        def competitor_set(self, api, keyword, region, top):
            return {
                "keyword": keyword, "region": region, "total_results": 10,
                "stats": {"keyword": keyword, "total_results": 10},
                "price_band": {}, "rating_bands": {},
                "competitors": [
                    {"asin": "B0TESTASIN1", "position": 1, "sponsored": False,
                     "title": "a kettle", "price": 19.99, "avg_rating": 4.5,
                     "num_ratings": 1204, "prime": True,
                     "availability": "In Stock", "best_seller_rank": 42},
                    {"asin": "B0TESTASIN2", "position": 2, "sponsored": False,
                     "title": "another kettle",
                     "error": "[404] The request failed. This Amazon page is "
                              "unsupported"},
                ],
            }

        def compare_read(self, api, asins, region, source=None,
                         min_reviews=None):
            return {"region": region, "listings": [
                {"asin": asins[0], "title": "a kettle", "price": 19.99,
                 "avg_rating": 4.5, "num_ratings": 1204, "bullet_count": 5,
                 "image_count": 0, "best_seller_rank": 42}]}

    original_reads = cli.reads
    cli.reads = _Reads()
    try:
        out, err = StringIO(), StringIO()
        code = 0
        try:
            with redirect_stdout(out), redirect_stderr(err):
                cli.cmd_competitors(cli.build_parser().parse_args(
                    ["competitors", "kettle", "--marketplace", "us"]))
        except SystemExit as stop:
            code = stop.code
        text, errors = out.getvalue(), err.getvalue()
        check("the competitor command prints the count it read",
              "Competitors read: 1 of 2" in text, text[:800])
        check("a competitor whose listing was not read leaves the table",
              "B0TESTASIN2" not in text, text[:800])
        check("the competitor command names the competitor it dropped",
              "B0TESTASIN2 ([404]" in errors, errors[:800])
        check("the competitor command stops on a competitor it could not read",
              code == 1, str(code))

        # -- the comparison prints no column the read never fills -------
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_compare(cli.build_parser().parse_args(
                ["compare", "B0TESTASIN1", "--marketplace", "us"]))
        text = buffer.getvalue()
        check("the comparison table prints no Images column",
              "Images" not in text, text[:600])
        check("the comparison table keeps the bullets and the rank",
              "Bullets" in text and "BSR" in text, text[:600])
    finally:
        cli.reads = original_reads

    class _Client:
        def product(self, asin, region="US"):
            if asin == "B0TESTASIN2":
                raise ParazunError(404, "The request failed. This Amazon page "
                                        "is unsupported")
            return {"asin": asin, "title": "a kettle",
                    "price": {"amount": 19.99, "currency": "USD"},
                    "reviews": {"avg_rating": 4.5, "num_ratings": 1204},
                    "availability": "In Stock",
                    "best_seller_rank": [{"category": "Home & Kitchen",
                                          "node_id": 1055398, "rank": 42}]}

    original_client = cli.client
    cli.client = lambda: _Client()
    try:
        out, err = StringIO(), StringIO()
        code = 0
        try:
            with redirect_stdout(out), redirect_stderr(err):
                cli.cmd_snapshot(cli.build_parser().parse_args(
                    ["snapshot", "B0TESTASIN1", "B0TESTASIN2",
                     "--marketplace", "us"]))
        except SystemExit as stop:
            code = stop.code
        text, errors = out.getvalue(), err.getvalue()
        check("the snapshot command prints the count it read",
              "Price snapshot of 1 of 2 products" in text, text[:800])
        check("a product whose listing was not read leaves the table",
              "B0TESTASIN2" not in text, text[:800])
        check("the snapshot command names the product it dropped",
              "B0TESTASIN2 ([404]" in errors, errors[:800])
        check("the snapshot command stops on a product it could not read",
              code == 1, str(code))

        # -- the category tree prints as a table -------------------------
        class _Categories:
            def categories(self, region="US", parent_id=None, page=1, size=1000):
                return {"items": [{"name": "Kitchen & Dining", "node_id": 284507,
                                   "link": "https://example.invalid/284507"},
                                  {"name": "Bath", "node_id": 1063236,
                                   "link": "https://example.invalid/1063236"}],
                        "total": 2, "page": 1, "size": 1000, "pages": 1}

        cli.client = lambda: _Categories()
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_categories(cli.build_parser().parse_args(
                ["categories", "--marketplace", "us", "--parent", "1055398"]))
        text = buffer.getvalue()
        check("the categories command prints a table",
              "Node id" in text and "Kitchen & Dining" in text, text[:600])
        check("the categories command prints the count it read",
              "Categories read: 2" in text, text[:600])
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_categories(cli.build_parser().parse_args(
                ["categories", "--marketplace", "us", "--parent", "1055398",
                 "--json"]))
        body = json.loads(buffer.getvalue())
        check("the categories command keeps the raw body under --json",
              body.get("total") == 2 and len(body.get("items") or []) == 2,
              buffer.getvalue()[:400])

        # -- the ranking prints the name of the category -----------------
        class _Ranking:
            def bestsellers_by_category(self, node_id, region="US"):
                return {"category": "Home & Kitchen", "node_id": node_id,
                        "rankings": [{"rank": 1, "asin": "B0TESTASIN1",
                                      "title": "a kettle",
                                      "price": {"min": 5.0, "max": 9.0},
                                      "reviews": {"avg_rating": 4.5,
                                                  "num_ratings": 1204}}]}

        cli.client = lambda: _Ranking()
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_rankings(cli.build_parser().parse_args(
                ["rankings", "--node-id", "1055398", "--marketplace", "us"]))
        text = buffer.getvalue()
        check("the rankings command prints the name of the category",
              "Home & Kitchen (node 1055398)" in text, text[:600])
        check("the rankings table prints no Reviews header",
              "Reviews" not in text, text[:600])
        summary = analysis.ranking_summary({"rankings": []})
        check("a ranking answer with no category keeps the node id",
              summary.get("category") is None and summary.get("node_id") is None,
              str(summary))
    finally:
        cli.client = original_client

    check("a price with a currency code prints the code after the amount",
          tables.money(12.99, "USD") == "12.99 USD", tables.money(12.99, "USD"))
    check("a price with a symbol keeps the symbol",
          tables.money(12.99) == "$12.99", tables.money(12.99))
    check("a missing price still reads as MISSING",
          tables.money(None, "USD") == "MISSING", tables.money(None, "USD"))


def check_page_read():
    """The read of any page, with a stand-in browser.

    The read gives the agent the page and the state of the page. The state
    is a hint and the page is the truth, so the read never reports an empty
    page as a page that carried a product.
    """
    from parazun.browser import page as page_reader

    class _PageBrowser:
        """A browser that answers one page at one address."""

        def __init__(self, text, address):
            self.text = text
            self.address = address

        def open(self, url):
            self.opened = url
            return ""

        def snapshot_text(self):
            return self.text

        def url(self):
            return self.address

        def close(self):
            return None

    loaded = page_reader.read_page(
        "https://shop.example.com/item/1",
        browser=_PageBrowser("- heading: A kettle\n- text: $49.99", "https://shop.example.com/item/1"))
    check("a page that carries content is the loaded state",
          loaded["page_state"] == "loaded", loaded["page_state"])
    check("the read carries the page", "A kettle" in loaded["page_snapshot"])
    check("the read carries the address", "shop.example.com" in loaded["page_address"])
    check("the read carries the address that was asked for",
          loaded["page_requested"] == "https://shop.example.com/item/1")

    sign_in = page_reader.read_page(
        "https://shop.example.com/item/1",
        browser=_PageBrowser("- text: Please sign in", "https://shop.example.com/signin"))
    check("a sign-in address is the sign-in state",
          sign_in["page_state"] == "sign-in", sign_in["page_state"])

    challenge = page_reader.read_page(
        "https://shop.example.com/item/1",
        browser=_PageBrowser("- text: Verify you are human", "https://shop.example.com/item/1"))
    check("a bot check is the challenge state",
          challenge["page_state"] == "challenge", challenge["page_state"])

    blocked = page_reader.read_page(
        "https://shop.example.com/item/1",
        browser=_PageBrowser("- heading: Robot or human?", "https://shop.example.com/blocked?url=Lw=="))
    check("a blocked address is the challenge state",
          blocked["page_state"] == "challenge", blocked["page_state"])
    check("a blocked address is never the loaded state",
          blocked["page_state"] != "loaded")

    missing = page_reader.read_page(
        "https://shop.example.com/item/1",
        browser=_PageBrowser("- text: 404 Not Found", "https://shop.example.com/item/1"))
    check("a page that is not there is the not-found state",
          missing["page_state"] == "not-found", missing["page_state"])

    empty = page_reader.read_page(
        "https://shop.example.com/item/1",
        browser=_PageBrowser("   \n  ", "https://shop.example.com/item/1"))
    check("a page with no text is the empty state",
          empty["page_state"] == "empty", empty["page_state"])
    check("an empty page is never the loaded state",
          empty["page_state"] != "loaded")

    # the markers of a retailer of the customer's own
    os.environ["PARAZUN_PAGE_NOT_FOUND_MARKERS"] = "no such gadget"
    custom = page_reader.read_page(
        "https://shop.example.com/item/1",
        browser=_PageBrowser("- text: No such gadget in stock", "https://shop.example.com/item/1"))
    check("the customer can add the marker of their own retailer",
          custom["page_state"] == "not-found", custom["page_state"])
    os.environ.pop("PARAZUN_PAGE_NOT_FOUND_MARKERS", None)

    # the Amazon session never travels to another site
    check("the generic page read has its own profile",
          "amazon" not in page_reader.profile_directory().lower(),
          page_reader.profile_directory())
    check("the generic page read has its own session",
          page_reader.session_name() != "parazun-amazon",
          page_reader.session_name())

    # a page the read could not open is a state and not a crash
    class _BrokenBrowser:
        def open(self, url):
            from parazun.browser.driver import BrowserError
            raise BrowserError("Timeout 30000ms exceeded")

        def snapshot_text(self):
            return ""

        def url(self):
            return ""

        def close(self):
            return None

    broken = page_reader.read_page("https://shop.example.com/item/1",
                                   browser=_BrokenBrowser())
    check("a page the read could not open is the failed state",
          broken["page_state"] == "failed", broken["page_state"])
    check("a failed read carries no page", broken["page_snapshot"] == "")
    check("a failed read says the read covered nothing",
          "covered nothing" in broken["page_summary"], broken["page_summary"])
    check("a failed read carries the reason",
          "Timeout" in broken["page_note"], broken["page_note"])

    # the command says the failure in the exit code
    original_read = page_reader.read_page
    page_reader.read_page = lambda url, **kwargs: broken
    try:
        buffer = StringIO()
        with redirect_stdout(buffer):
            code = cli.cmd_page(cli.build_parser().parse_args(
                ["page", "https://shop.example.com/item/1"]))
    finally:
        page_reader.read_page = original_read
    check("the page command exits non zero on a page it could not open",
          code == 1, str(code))


def check_browser_launcher():
    """The launcher of the browser is uvx, so the customer installs nothing.

    The pin is the design decision: most users do not have patchright-cli
    installed, and uvx installs it on the first read. A change that makes the
    customer install the tool first, or that runs the launcher offline, goes
    red here. Measured 2026-12-20: uvx resolves and runs the tool in 0.67 s
    and the browser opens a page headed and headless, so the launcher itself
    is not the fault behind a failed browser read.
    """
    from parazun.browser import driver

    class _Which:
        """A stand-in for shutil that knows which binaries exist."""

        def __init__(self, present):
            self.present = present

        def which(self, name):
            return "/usr/bin/%s" % name if name in self.present else None

    saved_override = os.environ.pop("PARAZUN_BROWSER_CMD", None)
    saved_shutil = driver.shutil
    try:
        driver.shutil = _Which({"patchright-cli", "uvx"})
        prefix = driver.command_prefix()
        check("the launcher is uvx even when the tool is installed",
              prefix == ["uvx", "patchright-cli"], prefix)

        driver.shutil = _Which({"uvx"})
        prefix = driver.command_prefix()
        check("the launcher names the browser package",
              prefix == ["uvx", "patchright-cli"], prefix)
        check("the launcher runs no offline flag", "--offline" not in prefix, prefix)

        driver.shutil = _Which({"patchright-cli"})
        prefix = driver.command_prefix()
        check("a machine with no uvx uses the installed tool",
              prefix == ["patchright-cli"], prefix)

        driver.shutil = _Which(set())
        try:
            driver.command_prefix()
            check("a machine with no launcher refuses", False, "no error was raised")
        except driver.BrowserError as error:
            check("a machine with no launcher refuses", True)
            check("the refusal names uv", "uv" in str(error), str(error))
    finally:
        driver.shutil = saved_shutil
        if saved_override is not None:
            os.environ["PARAZUN_BROWSER_CMD"] = saved_override

    # -- the version check of the tool is off ---------------------------
    saved_check = os.environ.pop("PATCHRIGHT_CLI_NO_VERSION_CHECK", None)
    try:
        environment = driver.browser_environment()
        check("the browser command carries the version-check switch",
              environment.get("PATCHRIGHT_CLI_NO_VERSION_CHECK") == "1",
              environment.get("PATCHRIGHT_CLI_NO_VERSION_CHECK"))
        os.environ["PATCHRIGHT_CLI_NO_VERSION_CHECK"] = "0"
        environment = driver.browser_environment()
        check("a caller that sets the switch keeps its value",
              environment.get("PATCHRIGHT_CLI_NO_VERSION_CHECK") == "0",
              environment.get("PATCHRIGHT_CLI_NO_VERSION_CHECK"))
    finally:
        os.environ.pop("PATCHRIGHT_CLI_NO_VERSION_CHECK", None)
        if saved_check is not None:
            os.environ["PATCHRIGHT_CLI_NO_VERSION_CHECK"] = saved_check


def check_browser_read():
    """The browser read of the review pages, with a stand-in browser."""
    from parazun.browser import provider

    pages = ["- paragraph: the first review",
             "- paragraph: the second review"]
    browser = FakeBrowser(pages)
    body = provider.read_reviews("B000000001", "amazon.com", browser=browser,
                                 sleep=0, max_pages=1)
    check("the browser read carries the page of the review list",
          "the first review" in body["reviews_snapshot"])
    check("the browser read counts the page it opened",
          body["reviews_pages"] == 1)
    check("the browser read says it stopped at the cap",
          str(body["reviews_stopped"]).startswith("the cap"))
    check("the browser read parses no review", not body.get("reviews"))
    check("the browser read leaves the set to the agent",
          body["reviews_complete"] is None)
    check("the browser read names the marketplace",
          body["reviews_marketplace"] == "amazon.com")

    signin = FakeBrowser(["- text: Sign in"],
                         address="https://www.amazon.com/ap/signin?ref_=x")
    body = provider.read_reviews("B000000001", "amazon.com", browser=signin,
                                 sleep=0, wait=0)
    check("a sign-in page stops the read", body["reviews_stopped"] == "a sign-in")
    check("a sign-in page carries no page", body["reviews_pages"] == 0)

    class HeadlessBrowser(FakeBrowser):
        """A browser with no window, so no human can sign in through it."""

        headless = True

    headless = HeadlessBrowser(["- text: Sign in"],
                                address="https://www.amazon.com/ap/signin?ref_=x")
    body = provider.read_reviews("B000000001", "amazon.com", browser=headless,
                                 sleep=0, wait=600)
    check("a headless machine does not wait for a sign-in",
          body["reviews_stopped"] == "a sign-in")
    check("the headless note names the display",
          "no display" in (body.get("reviews_note") or ""))

    captcha = FakeBrowser(["- text: Enter the characters you see"],
                           address="https://www.amazon.com/errors/validateCaptcha")
    body = provider.read_reviews("B000000001", "amazon.com", browser=captcha,
                                 sleep=0, wait=0)
    check("a bot check stops the read",
          body["reviews_stopped"] == "a bot check")
    check("a bot check carries no page", body["reviews_pages"] == 0)

    plain = FakeBrowser(["- paragraph: only one page"])
    body = provider.read_reviews("B000000001", "amazon.com", browser=plain,
                                 sleep=0, max_pages=5)
    check("the read opens the list page of the marketplace",
          browser.opened and "/product-reviews/B000000001/" in browser.opened[0])
    check("the read stops when a page brings no new content",
          body["reviews_stopped"] == "a page that brought no new content")
    check("the read that stopped on no new content carries one page",
          body["reviews_pages"] == 1)


def check_failed_review_read():
    """A failed review read is reported, not swallowed.

    The review read opens a browser, and a browser fails in its own ways.
    The composite reads must carry the failure in the report, because an empty
    review section reads as "this product has no reviews".
    """
    from parazun import reads as reads_module
    from parazun.browser.driver import BrowserError

    class FailingApi:
        """An API whose review read fails the way a browser fails."""

        def reviews(self, *args, **kwargs):
            raise BrowserError("The browser command was not found")

        def product(self, asin, region="US"):
            return {"asin": asin, "title": "A listing", "price": {"amount": 9.99}}

    api = FailingApi()
    entries = reads_module.competitor_reviews(api, ["B000000001"], "US")
    check("a failed review read is carried in the report",
          bool(entries and entries[0].get("error")))
    check("a failed review read is not an empty review section",
          not entries[0].get("reviews_snapshot"))

    report = reads_module.authenticity_read(api, "B000000001", "US")
    check("the authenticity read carries the failure",
          bool(report.get("error")))

    listing = reads_module.compare_read(api, ["B000000001"], "US")
    row = (listing.get("listings") or [{}])[0]
    check("the comparison carries the failure of the review read",
          bool(row.get("reviews_error")))

    # the command line must fail loudly, not print an empty review section
    original = cli.reads.authenticity_read
    cli.reads.authenticity_read = lambda *args, **kwargs: {
        "asin": "B000000001", "error": "The browser command was not found"}
    code = None
    try:
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_authenticity(_FakeArgs())
    except SystemExit as exit_error:
        code = exit_error.code
    finally:
        cli.reads.authenticity_read = original
    check("the command fails loudly on a failed review read", code == 1)


def check_archive_read():
    """The archive path answers the US region, and refuses everything else.

    The 2023 archive is amazon.com, so the path is the one source of a review
    set for the US region, and it must never answer another marketplace. The
    states it answers with are what stops an empty answer from reading as a
    product with no reviews.
    """
    from parazun import parazun_api
    from parazun import reads as reads_module

    check("the US region reads from the archive",
          parazun_api.default_review_source("US") == "archive")
    check("another region reads from the browser",
          parazun_api.default_review_source("DE") == "browser")

    class RecordingApi(parazun_api.Parazun):
        """A client that records the call instead of making it."""

        def __init__(self):
            super().__init__()
            self.calls = []

        def get(self, path, **params):
            self.calls.append((path, params))
            return {"reviews": [], "reviews_source": "archive-2023"}

    api = RecordingApi()
    api.archive_reviews("B000000001", "US", sort_by="recent", page=2,
                        reviewer_type="avp_only_reviews", keyword="box")
    path, params = api.calls[-1]
    check("the archive read calls the reviews operation", path == "/product/reviews")
    check("the archive read carries the ASIN", params.get("asin") == "B000000001")
    check("the archive read carries the region", params.get("region") == "US")
    check("the archive read carries the sort", params.get("sort_by") == "recent")
    check("the archive read carries the page", params.get("page") == 2)
    check("the archive read carries the verified-purchase filter",
          params.get("reviewer_type") == "avp_only_reviews")
    check("the archive read carries the keyword filter",
          params.get("filter_by_keyword") == "box")

    refused = False
    try:
        api.archive_reviews("B000000001", "DE")
    except parazun_api.ParazunError as error:
        refused = "amazon.com only" in str(error)
    check("the archive refuses another region", refused)
    check("the refused read made no call", len(api.calls) == 1)

    refused = False
    try:
        api.archive_reviews("B000000001", "US", media_type="media_reviews_only")
    except parazun_api.ParazunError as error:
        refused = "media" in str(error)
    check("the archive refuses the media filter", refused)

    body = {"reviews": [], "reviews_source": "archive-2023",
            "reviews_total": 100, "reviews_pages": 5, "reviews_complete": False,
            "reviews_note": "2023 Amazon archive snapshot; ordered by helpful votes"}
    state = reads_module._review_read_state(body)
    check("the archive answer is the archive state",
          state["reviews_read_state"] == "archive")
    check("the archive answer carries the size of the set",
          state["reviews_total"] == 100)

    body = {"reviews": [], "reviews_source": "browser",
            "reviews_note": "the 2023 Amazon archive does not cover this product"}
    state = reads_module._review_read_state(body)
    check("an answer that the archive does not cover is its own state",
          state["reviews_read_state"] == "not-covered")

    class ArchiveApi:
        """An API whose review read answers from the archive."""

        def __init__(self):
            self.source = None

        def reviews(self, asin, region="US", source=None, **kwargs):
            self.source = source
            return {
                "reviews": [{"rating": 1.0, "title": "A review",
                             "review_date": "2020-01-01T00:00:00",
                             "verified_purchase": True, "review_text": "The text"}],
                "reviews_source": "archive-2023", "reviews_total": 1,
                "reviews_pages": 1, "reviews_complete": True,
                "reviews_note": "2023 Amazon archive snapshot",
            }

    api = ArchiveApi()
    report = reads_module.authenticity_read(api, "B000000001", "US", source="archive")
    check("the archive source reaches the read", api.source == "archive")
    check("the archive rows are in the report", len(report.get("reviews") or []) == 1)
    check("the archive report is the archive state",
          report.get("reviews_read_state") == "archive")

    check_archive_fallback()


def check_archive_fallback():
    """The browser of the customer answers when the archive does not.

    The archive answers first. When it does not answer with enough reviews,
    the browser of the customer answers instead, and the fallback is a
    fallback: when the browser adds nothing, the answer of the archive is the
    report.
    """
    from parazun import parazun_api
    from parazun import reads as reads_module

    archive_with = {"reviews": [{"rating": 5.0, "review_text": "The text %d" % i}
                                 for i in range(parazun_api.DEFAULT_MIN_REVIEWS)],
                    "reviews_source": "archive-2023",
                    "reviews_total": parazun_api.DEFAULT_MIN_REVIEWS,
                    "reviews_pages": 1, "reviews_complete": True}
    archive_thin = {"reviews": [{"rating": 5.0, "review_text": "The text"},
                                {"rating": 4.0, "review_text": "Another text"}],
                   "reviews_source": "archive-2023", "reviews_total": 2,
                   "reviews_pages": 1, "reviews_complete": True}
    archive_without = {"reviews": [], "reviews_source": "browser",
                       "reviews_total": 0, "reviews_pages": None,
                       "reviews_note": "the 2023 Amazon archive does not "
                                       "cover this product"}
    browser_with = {"reviews_snapshot": "the page of the browser",
                    "reviews_source": "browser", "reviews_pages": 1,
                    "reviews_stopped": "the last page the read opened"}
    browser_without = {"reviews_snapshot": "", "reviews_source": "browser",
                       "reviews_pages": 0, "reviews_stopped": "a sign-in"}

    class FallbackApi(parazun_api.Parazun):
        """A client whose two answers are fixed."""

        def __init__(self, archive=None, archive_error=None, browser=None,
                     browser_error=None):
            super().__init__()
            self.archive_body = archive
            self.archive_error = archive_error
            self.browser_body = browser
            self.browser_error = browser_error
            self.browser_calls = 0

        def archive_reviews(self, asin, region="US", **kwargs):
            if self.archive_error:
                raise self.archive_error
            return dict(self.archive_body)

        def browser_reviews(self, asin, region, **kwargs):
            self.browser_calls += 1
            if self.browser_error:
                raise self.browser_error
            return dict(self.browser_body)

    # the archive answers, and the browser is not read at all
    api = FallbackApi(archive=archive_with, browser=browser_with)
    body = api.reviews("B000000001", "US")
    check("the archive answers when it holds enough reviews",
          body.get("reviews_source") == "archive-2023")
    check("the browser is not read when the archive answers",
          api.browser_calls == 0)
    check("the archive answer carries no fallback", not body.get("reviews_fallback"))

    # the default asks the archive for as many rows as the review checker
    # needs, so a thin set from the archive opens the browser behind it
    check("the default of the review read is the floor of the review checker",
          parazun_api.DEFAULT_MIN_REVIEWS == 5,
          str(parazun_api.DEFAULT_MIN_REVIEWS))
    check("the command line defaults --min-reviews to that floor",
          cli.build_parser().parse_args(
              ["reviews", "B000000001"]).min_reviews
          == parazun_api.DEFAULT_MIN_REVIEWS)
    api = FallbackApi(archive=archive_thin, browser=browser_with)
    body = api.reviews("B000000001", "US")
    check("a reference read of a two-row archive opens the browser",
          api.browser_calls == 1)
    check("the browser answer is the report when it carries a page",
          body.get("reviews_source") == "browser")

    # the archive holds nothing: the browser of the customer answers
    api = FallbackApi(archive=archive_without, browser=browser_with)
    body = api.reviews("B000000001", "US")
    check("the browser answers when the archive holds no reviews",
          api.browser_calls == 1)
    check("the fallback answer is the browser's",
          body.get("reviews_source") == "browser")
    check("the fallback is named in the answer",
          "did not answer with enough reviews" in str(body.get("reviews_fallback")))
    check("the note of the archive is kept with the fallback",
          "does not cover" in str(body.get("reviews_note")))
    state = reads_module._review_read_state(body)
    check("the fallback is its own read state",
          state["reviews_read_state"] == "fallback")

    # the browser adds nothing: the answer of the archive is the report
    api = FallbackApi(archive=archive_without, browser=browser_without)
    body = api.reviews("B000000001", "US")
    check("the browser is read when the archive holds nothing",
          api.browser_calls == 1)
    check("the answer of the archive is kept when the browser adds nothing",
          "added none" in str(body.get("reviews_fallback")))
    check("a product the archive does not hold says the read covered nothing",
          "covered nothing" in str(body.get("reviews_fallback")))
    check("the archive's own note survives the fallback",
          "does not cover" in str(body.get("reviews_note")))

    # the archive refuses with a not found: the browser answers
    api = FallbackApi(archive_error=parazun_api.ParazunError(404, "no page"),
                      browser=browser_with)
    body = api.reviews("B000000001", "US")
    check("the browser answers when the archive refuses with a not found",
          api.browser_calls == 1)
    check("the refusal of the archive is carried with the fallback",
          "does not cover" in str(body.get("reviews_note")))

    # the archive refuses the request itself: that is not a shortage
    refused = False
    api = FallbackApi(archive_error=parazun_api.ParazunError(401, "no key"),
                      browser=browser_with)
    try:
        api.reviews("B000000001", "US")
    except parazun_api.ParazunError:
        refused = True
    check("a refusal of the request is never a fallback", refused)
    check("the browser is not read after a refusal of the request",
          api.browser_calls == 0)

    # the caller asks for more than the archive holds
    api = FallbackApi(archive=archive_with, browser=browser_with)
    api.reviews("B000000001", "US", min_reviews=50)
    check("the browser answers when the archive holds less than the read asks for",
          api.browser_calls == 1)

    # the browser fails and the archive has an answer: the archive is the report
    from parazun.browser.driver import BrowserError
    api = FallbackApi(archive=archive_with, browser_error=BrowserError("no browser"))
    body = api.reviews("B000000001", "US", min_reviews=50)
    check("the answer of the archive survives a failed browser read",
          body.get("reviews_source") == "archive-2023")
    check("the failed browser read is carried in the answer",
          "The browser read failed" in str(body.get("reviews_fallback")))
    check("a covered archive keeps the note of the archive",
          "the answer of the archive is the report" in str(body.get("reviews_fallback")))

    # the archive refuses with a not found and the browser fails: the read
    # still answers, because the archive not holding the product is a fact
    # about the product and not a failure of the read
    api = FallbackApi(archive_error=parazun_api.ParazunError(404, "no page"),
                      browser_error=BrowserError("no browser"))
    body = api.reviews("B000000001", "US")
    check("the read answers when the archive refuses and the browser fails",
          body.get("reviews_source") == "browser")
    check("the answer says the archive does not hold the product",
          "does not cover" in str(body.get("reviews_note")))
    check("the failed browser read is carried with the not-covered answer",
          "The browser read failed" in str(body.get("reviews_fallback")))
    check("the not-covered answer carries no review item",
          len(body.get("reviews") or []) == 0)
    state = reads_module._review_read_state(body)
    check("the not-covered answer is its own read state",
          state["reviews_read_state"] == "not-covered")

    # the two shapes of the archive that does not hold the product read the
    # same: the measured endpoint answers the same product with both
    api_empty = FallbackApi(archive=archive_without, browser=browser_without)
    api_refused = FallbackApi(archive_error=parazun_api.ParazunError(404, "no page"),
                              browser=browser_without)
    empty_state = reads_module._review_read_state(api_empty.reviews("B000000001", "US"))
    refused_state = reads_module._review_read_state(api_refused.reviews("B000000001", "US"))
    check("the two shapes of the not-covered answer read the same",
          empty_state["reviews_read_state"] == refused_state["reviews_read_state"]
          == "not-covered")


class _FakeArgs:
    """The arguments the authenticity command reads."""

    asin = "B000000001"
    marketplace = "us"
    json = False
    source = "auto"
    min_reviews = 1


def check_niche_read_carries_no_brand():
    """The niche read carries no brand set, whatever the search rows carry.

    A search row carries no brand, so a read that derived a brand set from the
    rows reported an empty set, and an empty set reads as a page that holds no
    brands. The read names the state instead.
    """
    from parazun import autocomplete, reads

    class _Api:
        def search(self, term, region="US", **extra):
            return {"results": [
                        {"position": 1, "asin": "B0TESTASIN1",
                         "title": "a kettle", "brand": "A Brand",
                         "price": {"amount": 19.99, "currency": "USD"},
                         "reviews": {"avg_rating": 4.5, "num_ratings": 1204}}],
                    "result_stats": {"keyword": term, "total_results": 42}}

    original = autocomplete.mine
    autocomplete.mine = lambda api, seed, region="US": [seed, "a kettle"]
    try:
        report = reads.niche_read(_Api(), "kettle", "US", 3)
    finally:
        autocomplete.mine = original

    check("the niche read carries no brand set",
          "brands" not in report
          and all("brands" not in row for row in report["reads"]),
          json.dumps(report)[:400])
    check("the niche read names the state of the brand set",
          "carries no brand" in (report.get("brands_note") or ""),
          str(report.get("brands_note")))


def check_autocomplete_uses_api():
    """The shared autocomplete read calls the API operation, not Amazon.

    The expansion keeps its 30 calls (4 prefixes and 26 suffixes), passes the
    region on every call, drops empty values, deduplicates on the lowercased
    value and sorts alphabetically. A refusal propagates instead of reading
    as an empty market.
    """
    from parazun import autocomplete

    class _Api:
        def __init__(self):
            self.calls = []

        def autocomplete(self, prefix, region="US"):
            self.calls.append((prefix, region))
            return {"suggestions": [
                {"value": "Kettle", "type": "KEYWORD"},
                {"value": "kettle", "type": "KEYWORD"},
                {"value": "glass kettle", "type": None},
                {"value": "", "type": "KEYWORD"},
            ]}

    api = _Api()
    values = autocomplete.suggestions(api, "kettle", region="JP")
    check("the autocomplete read calls the autocomplete operation of the API",
          api.calls == [("kettle", "JP")], str(api.calls))
    check("the autocomplete read keeps the values and drops an empty one",
          values == ["Kettle", "kettle", "glass kettle"], str(values))

    api = _Api()
    terms = autocomplete.mine(api, "kettle", "GB")
    check("the autocomplete expansion sends 30 calls for one seed",
          len(api.calls) == 30, str(len(api.calls)))
    check("the autocomplete expansion keeps the four prefixes and 26 suffixes",
          [prefix for prefix, _region in api.calls]
          == ["kettle", "best kettle", "cheap kettle", "top kettle"]
          + ["kettle " + chr(ord("a") + index) for index in range(26)],
          str([prefix for prefix, _region in api.calls][:6]))
    check("the autocomplete expansion passes the region on every call",
          {region for _prefix, region in api.calls} == {"GB"},
          str({region for _prefix, region in api.calls}))
    check("the autocomplete expansion deduplicates and sorts alphabetically",
          terms == ["glass kettle", "Kettle"], str(terms))

    class _Refusing:
        def autocomplete(self, prefix, region="US"):
            raise ParazunError(501, "the region is not served",
                               reason="The region is not served.")

    raised = False
    try:
        autocomplete.mine(_Refusing(), "kettle", "IN")
    except ParazunError:
        raised = True
    check("the autocomplete expansion lets a refusal propagate",
          raised, "the expansion swallowed the refusal")


def main() -> int:
    with tempfile.TemporaryDirectory() as raw:
        root = Path(raw)

        # -- the adapter over the command line client ------------------
        saved_path = os.environ.get("PATH", "")
        bin_dir = root / "bin"
        argv_path = root / "argv.json"
        client = Parazun()

        # the body and the status line of a successful read
        fake_cli(bin_dir, json.dumps({"results": [{"asin": "B000000001"}]}),
                 "HTTP 200 | x-quota-remaining=7 x-ratelimit-limit=60",
                 argv_path=argv_path)
        os.environ["PATH"] = str(bin_dir) + os.pathsep + saved_path
        body = client.get("/product/summaries", asins="B000000001", region="US",
                          all="1", page=None)
        check("the adapter parses the body of the answer",
              body.get("results", [{}])[0].get("asin") == "B000000001")
        check("the adapter reads the status of the status line",
              client.last_status == 200, str(client.last_status))
        check("the adapter reads the headers of the status line",
              client.last_headers.get("x-quota-remaining") == "7"
              and client.last_headers.get("x-ratelimit-limit") == "60",
              str(client.last_headers))
        argv = json.loads(argv_path.read_text(encoding="utf-8"))
        check("the adapter calls the request command with the path",
              argv[:2] == ["request", "/product/summaries"], str(argv))
        check("the adapter passes each given parameter and no None parameter",
              argv[2:] == ["--param", "asins=B000000001", "--param", "region=US",
                           "--param", "all=1"], str(argv))

        # the autocomplete operation: the path, the prefix and the region
        fake_cli(bin_dir,
                 json.dumps({"suggestions": [{"value": "coffee grinder", "type": "KEYWORD"}]}),
                 "HTTP 200 |", argv_path=argv_path)
        body = client.autocomplete("coffee", region="JP")
        argv = json.loads(argv_path.read_text(encoding="utf-8"))
        check("the autocomplete operation calls the autocomplete path",
              argv[:2] == ["request", "/autocomplete"], str(argv))
        check("the autocomplete operation sends the prefix and the region",
              argv[2:] == ["--param", "prefix=coffee", "--param", "region=JP"],
              str(argv))
        check("the autocomplete operation returns the suggestions",
              body.get("suggestions", [{}])[0].get("value") == "coffee grinder",
              str(body))

        # a refusal carries its status line into the error
        fake_cli(bin_dir, json.dumps({"error": "Invalid API Key"}),
                 "HTTP 401 | x-ratelimit-limit=60", exit_code=1)
        try:
            client.get("/product")
            check("a refusal raises", False, "no error was raised")
        except ParazunError as error:
            check("a refusal raises", True)
            check("the refusal carries the status of the status line",
                  error.status == 401, str(error.status))
            check("the refusal carries the plain reason",
                  "Invalid API Key" in str(error), str(error))
            check("the refusal keeps the status line out of its message",
                  "HTTP 401" not in str(error), str(error))

        # the message is the reason when the error field is a flag
        fake_cli(bin_dir, json.dumps({"error": True, "message": "The plan is spent"}),
                 "HTTP 402 |", exit_code=1)
        try:
            client.get("/product")
            check("a refusal with a message raises", False, "no error was raised")
        except ParazunError as error:
            check("the refusal reads the message when the error is a flag",
                  "The plan is spent" in str(error) and error.status == 402, str(error))

        # a not found keeps its 404 so the archive can fall to the browser
        fake_cli(bin_dir, json.dumps({"error": "no page"}), "HTTP 404 |", exit_code=1)
        try:
            client.get("/product/reviews", asin="B000000001", region="US")
            check("a not found raises", False, "no error was raised")
        except ParazunError as error:
            check("a not found carries its 404", error.status == 404, str(error.status))

        # a run without a status line is a transport or usage fault
        fake_cli(bin_dir, "", "The request failed: no route to the host\n", exit_code=1)
        try:
            client.get("/product")
            check("a transport fault raises", False, "no error was raised")
        except ParazunError as error:
            check("a transport fault raises", True)
            check("the fault carries the plain reason and no status",
                  "no route to the host" in str(error) and error.status == 0, str(error))

        # the client is not on the path
        os.environ["PATH"] = str(root / "empty-bin")
        try:
            client.get("/product")
            check("a missing client raises", False, "no error was raised")
        except ParazunError as error:
            check("a missing client raises", True)
            check("the missing client names the install",
                  "uv tool install" in str(error) and error.status == 0, str(error))
        os.environ["PATH"] = saved_path

        # -- the bulk read of summaries -------------------------------
        catalogue = fake_catalogue(350)
        api = FakeCatalog(catalogue)

        watched48 = list(catalogue)[:48]
        before_rows, before_count = watch_before(api, watched48)
        after_rows, after_count = watch_after(api, watched48)
        check("a watch of 48 ASINs cost 48 requests before and 1 request after",
              before_count == 48 and after_count == 1,
              "%d before, %d after" % (before_count, after_count))
        check("the bulk read delivers the same rows as the read of one ASIN per request",
              not row_diff(before_rows, after_rows), str(row_diff(before_rows, after_rows)))
        check("the bulk read of 48 ASINs delivered 48 rows", len(after_rows) == 48,
              str(len(after_rows)))

        watched100 = list(catalogue)[:100]
        api.calls.clear()
        api.summaries_all(watched100, region="US")
        pages = [call["page"] for call in api.calls]
        check("a watch of 100 ASINs costs 3 bulk requests on the pages 1, 2 and 3",
              len(api.calls) == 3 and pages == [1, 2, 3],
              "%d requests on the pages %s" % (len(api.calls), pages))
        check("the client sends all=1 on every bulk read",
              all(call["all"] == "1" for call in api.calls),
              str([call["all"] for call in api.calls]))

        watched350 = list(catalogue)[:350]
        api.calls.clear()
        api.summaries_all(watched350, region="US")
        sizes = [len(call["asins"].split(",")) for call in api.calls]
        check("a watch of 350 ASINs is cut at 300 ASINs and costs 9 bulk requests",
              len(api.calls) == 9 and sizes == [SUMMARIES_MAX_ASINS] * 7 + [50] * 2,
              "%d requests, chunks of %s" % (len(api.calls), sizes))

        # The rows come back in the order of the request. The fake catalogue
        # delivers every page in reverse, so the order of the delivery is not
        # the order of the request.
        reversed_api = FakeCatalog(catalogue, delivery_order="reverse")
        ordered = list(catalogue)[:60]
        body = reversed_api.summaries_all(ordered, region="US")
        delivered_order = [row["asin"] for row in body["results"]]
        check("the rows come back in the order of the request",
              delivered_order == ordered,
              "the first rows are %s" % delivered_order[:5])

        # The answer without a page count falls back on the row count.
        no_count = FakeCatalog(catalogue, page_count=False)
        no_count.summaries_all(watched100, region="US")
        check("an answer without a page count is paged by the row count",
              len(no_count.calls) == 3, str(len(no_count.calls)))

        # An ASIN that does not exist anymore makes its page short while the
        # pages behind it still carry rows. The read must go on, and only the
        # dead ASIN may be named missing.
        dead, message = dead_asin_watch(
            "a dead ASIN in the middle of a 100-ASIN watch",
            catalogue, watched100, "B000000060")
        check("the short read names no ASIN the answer would have delivered",
              "B000000096" not in message, message)

        # The gate over the requested list holds at every place of the list,
        # not at one index of it. The dead ASIN sits in the first chunk of a
        # 350-ASIN watch, in the second chunk of the same watch, and in the
        # last 48 of a 100-ASIN watch.
        dead_asin_watch("a dead ASIN in the first chunk of a 350-ASIN watch",
                        catalogue, watched350, "B000000011")
        dead_asin_watch("a dead ASIN in the second chunk of a 350-ASIN watch",
                        catalogue, watched350, "B000000311")
        dead_asin_watch("a dead ASIN in the last 48 of a 100-ASIN watch",
                        catalogue, watched100, "B000000100")

        check("the short page did not stop the read", len(dead.calls) == 3,
              "%d requests on the pages %s"
              % (len(dead.calls), [call["page"] for call in dead.calls]))
        delivered = {row["asin"] for call in dead.calls for row in call["rows"]}
        check("the short read delivered 99 rows", len(delivered) == 99, str(len(delivered)))
        check("every delivered row is a row of the request", delivered <= set(watched100))
        check("the gate over the requested list names the missing ASIN",
              set(watched100) - delivered == {"B000000060"},
              str(set(watched100) - delivered))
        check("the request was not covered although every delivered row is valid",
              delivered < set(watched100))

        # The answer of a renamed ASIN carries a row under a new ASIN.
        renamed = FakeCatalog(catalogue, rename={"B000000060": "B000000060N"})
        try:
            renamed.summaries_all(watched100, region="US")
            check("a renamed ASIN raises", False, "no error was raised")
        except ParazunError as error:
            check("a renamed ASIN raises", True)
            check("the failure names the missing ASIN",
                  ": B000000060." in str(error), str(error))
            check("the failure names the ASIN that was never requested",
                  "requested: B000000060N." in str(error), str(error))
            check("the failure says the new ASIN can be the ASIN of a missing one",
                  "can be the new ASIN of a missing one" in str(error), str(error))

        # -- the wiring of the price tracker --------------------------
        wired = FakeCatalog(catalogue)
        cli.client = lambda: wired
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_snapshots(cli.build_parser().parse_args(
                ["snapshots", "--json"] + watched100))
        report = json.loads(buffer.getvalue())
        paths = [call["path"] for call in wired.calls]
        check("the snapshots command reads the bulk endpoint only",
              bool(paths) and set(paths) == {"/product/summaries"}, str(paths))
        check("the snapshots command sends no read of one ASIN",
              "/product" not in paths, str(paths))
        check("the snapshots command of 100 ASINs costs the 3 bulk requests",
              len(wired.calls) == 3, str(len(wired.calls)))
        check("the snapshots command delivers a row for every ASIN",
              report["count"] == 100, str(report["count"]))

        # The wrapper is run for real, as a subprocess, against a stand-in for
        # the API that listens on 127.0.0.1. The check reads the requests the
        # wrapper makes, so no decoy line of the source can satisfy it.
        wrapper = ROOT / "skills" / "amazon-price-tracker" / "scripts" / "price_snapshot.py"
        server, asked = fake_api_server(catalogue)
        try:
            environment = dict(os.environ)
            environment["PARAZUN_API_URL"] = "http://127.0.0.1:%d" % server.server_port
            environment["PARAZUN_API_KEY"] = "the-test-key"
            for name in ("http_proxy", "https_proxy", "all_proxy",
                         "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY"):
                environment.pop(name, None)
            result = subprocess.run(
                [sys.executable, str(wrapper), "B000000001", "B000000002", "--json"],
                capture_output=True, text=True, timeout=60,
                env=environment, cwd=str(ROOT))
        finally:
            server.shutdown()
            server.server_close()
        check("the price tracker wrapper reads the bulk endpoint",
              bool(asked) and set(asked) == {"/product/summaries"}, str(asked))
        check("the price tracker wrapper sends no read of one ASIN",
              "/product" not in asked, str(asked))
        check("the price tracker wrapper exits without a refusal",
              result.returncode == 0, result.stderr.strip())
        report = {}
        parse_error = ""
        try:
            report = json.loads(result.stdout)
        except ValueError as error:
            parse_error = str(error)
        check("the price tracker wrapper prints the report as JSON",
              not parse_error, parse_error or result.stdout[:200])
        check("the price tracker wrapper delivers a row for every ASIN",
              report.get("count") == 2, "%s %s" % (report.get("count"), parse_error))

        # The numbers in the prose are the constants of the bulk read.
        stale = stale_prose()
        check("the numbers in the prose match the constants of the bulk read",
              not stale, "the prose is stale in: %s" % ", ".join(stale))

        # -- the readers of the response shapes -----------------------
        seller = analysis.seller_profile({
            "seller_id": "S1", "name": "A Seller", "rating": 4.6, "num_reviews": 1200,
            "rating_thirty": 4.8, "rating_ninety": 4.7, "rating_year": 4.6,
            "rating_lifetime": 4.5, "rating_thirty_count": 10,
            "rating_ninety_count": 30, "rating_year_count": 200,
            "rating_lifetime_count": 1200, "returns": "Returns accepted",
            "products": [{"asin": "B1", "title": "T", "price": {"amount": 9.99}, "rating": 4.2,
                          "num_ratings": 10}],
            "feedback": [{"rating": 5, "text": "Fast", "rater": "R", "date": "2026-01-01"}],
        })
        check("the seller profile is read", seller["name"] == "A Seller")
        check("the lifetime rating is read", seller["rating_lifetime"] == 4.5)
        check("the catalogue count is read", seller["product_count"] == 1)
        check("the feedback count is read", seller["feedback_count"] == 1)
        check("the price of a catalogue row is read",
              analysis.seller_summary({"products": [{"asin": "B1", "price": {"amount": 9.99}}]})[0]["price"] == 9.99)

        # -- the seller command carries the page limits it was given ------
        class _SellerOnly:
            """A client that answers one seller and records the parameters."""

            def __init__(self):
                self.params = None

            def seller(self, seller_id, region="US", **extra):
                self.params = dict(extra)
                return {"seller_id": seller_id, "name": "A Seller", "rating": 4.6,
                        "num_reviews": 1200, "products": [], "feedback": []}

        seller_api = _SellerOnly()
        cli.client = lambda: seller_api
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_seller(cli.build_parser().parse_args(
                ["seller", "S1", "--marketplace", "us"]))
        check("the seller command sends no limit it was not given",
              "products_limit" not in seller_api.params
              and "feedback_limit" not in seller_api.params,
              str(seller_api.params))
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_seller(cli.build_parser().parse_args(
                ["seller", "S1", "--marketplace", "us", "--products-limit", "48",
                 "--feedback-limit", "20"]))
        check("the seller command carries the product limit it was given",
              seller_api.params.get("products_limit") == 48, str(seller_api.params))
        check("the seller command carries the feedback limit it was given",
              seller_api.params.get("feedback_limit") == 20, str(seller_api.params))

        ranking = analysis.ranking_summary({"rankings": [
            {"rank": 1, "asin": "B1", "title": "T", "price": {"min": 5.0, "max": 9.0},
             "reviews": {"avg_rating": 4.3, "num_ratings": 100}}]})
        check("the ranking rows are read", ranking["rank_count"] == 1)
        check("the price band of a ranking is read", ranking["price_low"] == 5.0)
        check("the top of the price band of a ranking is read", ranking["price_high"] == 9.0)

        summaries = analysis.summary_table({"results": [
            {"asin": "B1", "title": "T", "price": 12.5, "availability": "In Stock",
             "avg_rating": 4.4, "num_ratings": 20, "prime": 1, "best_seller": 42}]})
        check("the summary rows are read", summaries[0]["asin"] == "B1")
        check("the prime flag of a summary is read", summaries[0]["prime"] is True)

        # -- the bulk tables name the field they print ---------------------
        # The summaries answer carries `best_seller`, the badge flag of the
        # search card, and no rank. A table that prints it under a header that
        # names a rank promises a number the answer does not carry, so both
        # bulk commands are held here: the header names the field, and no
        # header of the table names a rank.
        class _SummariesOnly:
            """A client that answers the bulk read and records nothing else."""

            def summaries_all(self, asins, region="US", **extra):
                return {"results": [
                    {"asin": asin, "title": "T", "price": 12.5,
                     "availability": "In Stock", "avg_rating": 4.4,
                     "num_ratings": 20, "best_seller": 1}
                    for asin in asins]}

        cli.client = lambda: _SummariesOnly()
        for command, call in (("snapshots", cli.cmd_snapshots),
                              ("watch", cli.cmd_watch)):
            buffer = StringIO()
            with redirect_stdout(buffer):
                call(cli.build_parser().parse_args(
                    [command, "B1", "--marketplace", "us"]))
            bulk_text = buffer.getvalue()
            check("the %s table names the field it prints" % command,
                  "best_seller" in bulk_text and "BSR" not in bulk_text,
                  bulk_text[:600])

        check("the department rows are read",
              analysis.department_rows({"departments": [{"name": "Books", "alias": "books"}]})[0]["alias"] == "books")
        check("the descendant rows are read",
              analysis.descendant_rows({"descendants": [{"name": "X", "node_id": 7}]})[0]["node_id"] == 7)
        check("the alias rows are read",
              analysis.alias_rows({"aliases": [{"name": "N", "search_alias": "a"}]})[0]["search_alias"] == "a")

        # -- the readers of the live shapes ---------------------------
        # The live answer of /product carries the best seller rank as a list,
        # the images as a list, and the dimensions inside the info block.
        live = {
            "asin": "B000000001",
            "title": "A product",
            "brand": "A brand",
            "price": {"amount": 19.99, "currency": "USD"},
            "reviews": {"avg_rating": 4.4, "num_ratings": 210},
            "features": ["one", "two", "three"],
            "images": [{"thumb": "a"}, {"thumb": "b"}, {"thumb": "c"}],
            "categories": [{"name": "Home", "node_id": 1}],
            "best_seller_rank": [
                {"category": "Home & Kitchen", "node_id": 1055398, "rank": 2437},
                {"category": "Kitchen", "node_id": 1055399, "rank": 88},
            ],
            "info": {"dimensions": "3.5\"L x 3.4\"W x 7.28\"H", "weight": "3 ounces",
                     "date_first_available": "March 14, 2021"},
            "prime": True,
        }
        summary = analysis.product_summary(live)
        check("the best seller rank is read from the live list",
              summary["best_seller_rank"] == 2437, str(summary["best_seller_rank"]))
        check("the category of the rank is read",
              summary["best_seller_category"] == "Home & Kitchen")
        check("every category of the rank is read",
              summary["best_seller_categories"] == ["Home & Kitchen", "Kitchen"])
        check("the image count is read from the live list", summary["image_count"] == 3,
              str(summary["image_count"]))
        check("the dimensions are read from the info block",
              summary["dimensions"] == "3.5\"L x 3.4\"W x 7.28\"H")
        check("the weight is read from the info block", summary["weight"] == "3 ounces")
        check("the date the listing was first available is read from the info block",
              summary["date_first_available"] == "March 14, 2021",
              str(summary["date_first_available"]))
        check("the rating is read from the reviews block", summary["avg_rating"] == 4.4)
        check("the price is read from the price block", summary["price"] == 19.99)
        check("the bullets are read", summary["bullet_count"] == 3)

        older = analysis.product_summary({
            "asin": "B000000002", "title": "An older shape",
            "price": {"amount": 9.99}, "images": {"all": [{"a": 1}, {"b": 2}]},
            "best_seller_rank": {"rank": 7, "category": "Toys"},
        })
        check("the older rank shape is read", older["best_seller_rank"] == 7)
        check("the older image shape is read", older["image_count"] == 2)

        # -- the seller and the variations of a listing --------------------
        # The answer of /product carries a seller as an object, and the row of
        # an offer carries the name as a string, so one reader reads both
        # shapes. The trim of a variation carries the name, the ASIN, the
        # label and the price, because those are the fields the command prints.
        sellers = analysis.product_summary({
            "asin": "B000000005",
            "title": "A listing with sellers",
            "sold_by": {"name": "A Seller", "seller_id": "S1",
                        "fulfilled_by_amazon": True},
            "ships_from": {"name": "Amazon", "seller_id": "S2",
                           "fulfilled_by_amazon": True},
            "variants": [
                {"name": "Black", "asin": "B000000006", "label": "Colour",
                 "price": {"amount": 19.99, "currency": "USD"},
                 "link": "https://example.invalid/black",
                 "image": "https://example.invalid/black.jpg"},
                {"name": "White", "asin": "B000000007",
                 "price": {"amount": 21.99, "currency": "USD"}},
            ],
        })
        check("the seller of a listing is read out of the object",
              sellers["sold_by"] == "A Seller", str(sellers["sold_by"]))
        check("the shipper of a listing is read out of the object",
              sellers["ships_from"] == "Amazon", str(sellers["ships_from"]))
        check("the variations of a listing are read",
              len(sellers["variants"]) == 2, str(sellers["variants"]))
        # A check reports a break, it never crashes the suite: a trim that
        # delivers no row reads as a missing row and every check still runs.
        variant_rows = sellers["variants"]
        first_variant = variant_rows[0] if variant_rows else {}
        second_variant = variant_rows[1] if len(variant_rows) > 1 else {}
        check("a variation keeps its name",
              first_variant.get("name") == "Black", str(variant_rows))
        check("a variation keeps its ASIN",
              first_variant.get("asin") == "B000000006", str(variant_rows))
        check("a variation keeps its label",
              first_variant.get("label") == "Colour", str(variant_rows))
        check("a variation keeps its price",
              first_variant.get("price") == 19.99, str(variant_rows))
        check("a variation with no label reads as no label",
              len(variant_rows) == 2 and second_variant.get("label") is None,
              str(variant_rows))
        check("a listing with no seller block reads as no seller",
              analysis.product_summary({"asin": "B000000008"})["sold_by"] is None)
        check("a listing with no variations carries an empty list",
              analysis.product_summary({"asin": "B000000009"})["variants"] == [])

        # the one reader of the seller shape, held on the offer row too
        offers = analysis.offer_summary({"offers": [
            {"price": {"amount": 9.99}, "sold_by": "A Seller",
             "ships_from": "Amazon", "condition": "New", "offer": "the offer"},
            {"price": {"amount": 10.99}, "sold_by": {"name": "Another Seller"},
             "ships_from": {"name": "Another Shipper"}, "condition": "Used"},
        ]})
        offer_row_list = offers["rows"]
        first_offer = offer_row_list[0] if offer_row_list else {}
        second_offer = offer_row_list[1] if len(offer_row_list) > 1 else {}
        check("an offer row keeps a seller name that is a string",
              first_offer.get("sold_by") == "A Seller", str(offer_row_list))
        check("an offer row reads a seller name out of an object",
              second_offer.get("sold_by") == "Another Seller", str(offer_row_list))
        check("an offer row reads a shipper name out of an object",
              second_offer.get("ships_from") == "Another Shipper", str(offer_row_list))
        check("the sellers of an offer list carry both shapes",
              offers["sellers"] == ["A Seller", "Another Seller"], str(offers["sellers"]))

        # -- the listing command prints the seller and the variations ------
        class _ProductOnly:
            """A client that answers one product and records nothing else."""

            def product(self, asin, region="US", **extra):
                return {
                    "asin": asin,
                    "title": "A listing",
                    "brand": "A brand",
                    "price": {"amount": 19.99, "currency": "USD"},
                    "reviews": {"avg_rating": 4.4, "num_ratings": 210},
                    "availability": "In Stock",
                    "sold_by": {"name": "A Seller", "seller_id": "S1"},
                    "ships_from": {"name": "Amazon", "seller_id": "S2"},
                    "variants": [
                        {"name": "Black", "asin": "B000000006", "label": "Colour",
                         "price": {"amount": 19.99, "currency": "USD"}},
                        {"name": "White", "asin": "B000000007",
                         "price": {"amount": 21.99, "currency": "USD"}},
                    ],
                    "features": ["one"],
                    "description": "A description of the listing",
                    "info": {"date_first_available": "March 14, 2021"},
                }

        cli.client = lambda: _ProductOnly()
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_listing(cli.build_parser().parse_args(
                ["listing", "B000000001", "--marketplace", "us"]))
        listing_text = buffer.getvalue()
        check("the listing command prints the seller",
              "Sold by: A Seller" in listing_text, listing_text[:600])
        check("the listing command prints the shipper",
              "Ships from: Amazon" in listing_text, listing_text[:600])
        check("the listing command prints the variation count",
              "Variants: 2" in listing_text, listing_text[:600])
        check("the listing command names the sample of the variant table",
              "the first 2 of the 2 variations" in listing_text, listing_text[:600])
        check("the listing command prints the ASIN of a variation",
              "B000000006" in listing_text, listing_text[:600])
        check("the listing command prints the price of a variation",
              "19.99 USD" in listing_text, listing_text[:600])
        check("the listing command prints the description",
              "Description: A description of the listing" in listing_text,
              listing_text[:600])
        check("the listing command prints the date the listing was first available",
              "Date first available: March 14, 2021" in listing_text,
              listing_text[:600])

        class _BareProduct:
            """A client whose product carries no seller and no variation."""

            def product(self, asin, region="US", **extra):
                return {"asin": asin, "title": "A listing"}

        cli.client = lambda: _BareProduct()
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_listing(cli.build_parser().parse_args(
                ["listing", "B000000001", "--marketplace", "us"]))
        bare_text = buffer.getvalue()
        check("a listing with no seller block prints MISSING and never a name",
              "Sold by: MISSING" in bare_text, bare_text[:600])
        check("a listing with no shipper block prints MISSING",
              "Ships from: MISSING" in bare_text, bare_text[:600])
        check("a listing with no variation prints no variant table",
              "Variants: 0" in bare_text and "Variant table" not in bare_text,
              bare_text[:600])
        check("a listing with no info block prints MISSING for the date",
              "Date first available: MISSING" in bare_text, bare_text[:600])

        # -- the search row carries every field the collection reads ------
        # A field that the collection reads is a field a skill can be
        # promised. The trim of a search row carries the list price, the
        # badge, the sponsored flag, the best seller flag and the
        # availability, and the command prints them.
        search_answer = {
            "results": [{
                "asin": "B000000003",
                "title": "A portable blender",
                "position": 3,
                "price": {"amount": 39.99, "currency": "USD", "list_price": 59.99},
                "prime": True,
                "badge": "Amazon's Choice",
                "sponsored": True,
                "best_seller": False,
                "availability": "In Stock",
                "reviews": {"avg_rating": 4.3, "num_ratings": 1204},
            }],
            "result_stats": {"keyword": "portable blender", "total_results": 900},
        }
        row = analysis.top_rows(search_answer)[0]
        check("the search row keeps the position", row["position"] == 3)
        check("the search row keeps the list price", row["list_price"] == 59.99,
              str(row["list_price"]))
        check("the search row keeps the badge", row["badge"] == "Amazon's Choice")
        check("the search row keeps the sponsored flag", row["sponsored"] is True)
        check("the search row keeps the best seller flag", row["best_seller"] is False)
        check("the search row keeps the availability", row["availability"] == "In Stock")
        check("the search row keeps the currency", row["currency"] == "USD")
        check("the search row keeps the rating count", row["num_ratings"] == 1204)

        without_list = analysis.top_rows({"results": [{
            "asin": "B000000004", "title": "No list price",
            "price": {"amount": 12.0, "currency": "USD"},
            "reviews": {"avg_rating": 4.0, "num_ratings": 10},
        }]})[0]
        check("a price block with no list price reads as no list price",
              without_list["list_price"] is None, str(without_list["list_price"]))

        class _SearchOnly:
            """A client that answers one search and records nothing else."""

            def search(self, keyword, region="US", **extra):
                return search_answer

        cli.client = lambda: _SearchOnly()
        buffer = StringIO()
        with redirect_stdout(buffer):
            cli.cmd_landscape(cli.build_parser().parse_args(
                ["landscape", "portable blender", "--marketplace", "us"]))
        table_text = buffer.getvalue()
        for header in ("ASIN", "Price", "List", "Rating", "Ratings", "Prime",
                       "Badge", "Sponsored", "Stock", "Title"):
            check("the landscape table prints the %s column" % header,
                  header in table_text, table_text[:400])
        check("the landscape table prints the sponsored row as an ad",
              "yes" in table_text, table_text[:400])
        check("the landscape table prints the list price",
              "59.99" in table_text, table_text[:400])
        check("the landscape table prints the availability",
              "In Stock" in table_text, table_text[:400])

        # -- the launcher of the browser reads no network ----------------
        check_browser_launcher()

        # -- the browser read of the review pages ------------------------
        check_browser_read()

        # -- the sample of the landscape read ----------------------------
        check_landscape_sample()

        # -- every reader of the count says which count it prints -------
        check_count_note_readers()

        # -- the niche read carries no brand set -------------------------
        check_niche_read_carries_no_brand()

        # -- the autocomplete read goes through the API ----------------
        check_autocomplete_uses_api()

        # -- the states of the shared print path -------------------------
        check_shared_print_states()

        # -- the read of any page ---------------------------------------
        check_page_read()

        # -- a failed review read is reported ----------------------------
        check_failed_review_read()

        # -- the archive path of the review read -------------------------
        check_archive_read()

    print("")
    if FAILURES:
        print("%d check(s) failed: %s" % (len(FAILURES), ", ".join(FAILURES)))
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
