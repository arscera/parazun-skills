"""The adapter of the collection for the Parazun Amazon Data API.

Every read goes through the ``parazun`` command line client, which owns the
credential (the API key of the environment, the host environment file, or the
token of the sign in), the refresh of the token, the transport and the
timeout. The client writes the JSON body to stdout and the status line
``HTTP <code> | name=value ...`` to stderr. A refusal ends the run with exit
code 1 and its body on stderr.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess

from . import marketplaces

# A review read has two sources. The browser of the machine is the customer's
# own session and carries the reviews of today. The archive is the Amazon
# Reviews 2023 corpus: the whole set of the reviews that were public on
# amazon.com in 2023, with the sort and the filters working.

# The archive holds amazon.com only, so the archive answers the US region
# only. A read for another region is refused by the client rather than
# answered with another marketplace's reviews.
ARCHIVE_REGION = "US"

# The two sources of a review read.
SOURCE_ARCHIVE = "archive"
SOURCE_BROWSER = "browser"

# The archive stores no image and no video field, so it cannot answer a
# question about the reviews that carry media. The media filter is refused on
# the archive path instead of being passed to an answer that ignores it.
ARCHIVE_UNSUPPORTED_PARAMS = ("media_type",)

# The archive path answers first, and the browser of the customer answers
# when the archive does not answer with enough reviews. The fallback is a
# fallback and not a replacement: when the browser adds nothing, the answer
# of the archive is the report, because it is the better of the two.
ARCHIVE_FALLBACK_NOTE = (
    "The 2023 archive did not answer with enough reviews, so the browser of "
    "the machine answered instead.")
ARCHIVE_FALLBACK_EMPTY_NOTE = (
    "The 2023 archive did not answer with enough reviews, and the browser of "
    "the machine added none, so the answer of the archive is the report.")

# A product the archive does not hold is not a shortage of reviews inside a
# set the archive holds: the archive holds nothing of that product and the
# browser added nothing either, so the read covered nothing.
ARCHIVE_FALLBACK_NOT_COVERED_NOTE = (
    "The 2023 archive does not hold this product, and the browser of the "
    "machine added none, so the read covered nothing.")

# A refusal of the request itself is not a shortage of reviews: a bad
# credential, an empty allowance, a spent rate limit and a transport fault
# are all reasons the request did not reach the read. The archive refuses on
# 404, and that is a shortage of reviews, so the browser answers.
ARCHIVE_FALLBACK_STATUSES = (404,)

# The review items the archive must answer with before the browser of the
# customer answers behind it. Five is the floor the review checker of the
# collection states: a set of one or two rows cannot carry a theme, a trend
# or a rating spread, and the archive holds a thin set for the products that
# arrived after 2023. A caller that needs a larger sample asks for it with
# --min-reviews.
DEFAULT_MIN_REVIEWS = 5

# The note of an archive that does not hold the product. The API answers a
# product it does not hold with an empty body and this note, and it refuses
# the same product with a not found, so the note is the one fact that both
# shapes carry.
ARCHIVE_NOT_COVERED_NOTE = "the 2023 Amazon archive does not cover this product"

# The name of the command line client of the API.
CLI_BINARY = "parazun"

# The rule of the bulk read of summaries. One request carries at most 300
# ASINs, and one answer carries at most 48 rows, so a longer list needs more
# than one request. The rule lives here, and the commands call the method.
SUMMARIES_MAX_ASINS = 300
SUMMARIES_PAGE_SIZE = 48

# The bulk endpoint answers ONE status for a whole query, so one dead ASIN
# refuses every ASIN of the query and the refusal names no subject. A command
# that must name the ASIN the origin refuses reads the ASINs one at a time,
# and this bounds the extra requests of that probe: a failure path must not
# spend the rate limit of the customer.
REFUSAL_PROBE_BUDGET = 24

# The refusals the API documents, with the plain reason for each.
REFUSAL_REASONS = {
    401: "The credential is missing or not valid.",
    402: "The allowance of the plan is used up and the credit balance is empty.",
    403: "The credential carries no plan and no allowance for this API.",
    410: "The operation is retired.",
    422: "The request failed validation.",
    429: "The rate limit of the customer is spent.",
}


def chunks(items: list, size: int) -> list[list]:
    """The list cut into pieces of at most the size."""
    return [items[start:start + size] for start in range(0, len(items), size)]


def default_review_source(region: str) -> str:
    """The source of a review read when the caller names none.

    The archive is amazon.com, so the US region answers from the archive and
    every other region answers from the browser of the machine. The rule is
    here, so the client and the command line cannot hold two copies of it.
    """
    if str(region or "").strip().upper() == ARCHIVE_REGION:
        return SOURCE_ARCHIVE
    return SOURCE_BROWSER


def archive_rows(body) -> int:
    """The number of review items an answer of the archive carries.

    An answer that the archive does not cover carries none, and that is the
    shortage that puts the browser of the customer behind the archive.
    """
    if not body:
        return 0
    return len(body.get("reviews") or [])


def browser_pages(body) -> int:
    """The number of list pages the browser read opened.

    A read that stopped on a sign-in or on a bot check opened no page, and a
    read that opened a page brought the reviews of that page. The count is
    what tells the two apart.
    """
    if not body:
        return 0
    try:
        return int(body.get("reviews_pages") or 0)
    except (TypeError, ValueError):
        return 0


def join_notes(*parts) -> str:
    """The notes of one read, joined, and never a note that says nothing."""
    kept = [str(part).strip() for part in parts if str(part or "").strip()]
    return "; ".join(kept)


def fallback_empty_note(body) -> str:
    """The note of a browser that added nothing to an answer of the archive.

    A product the archive does not hold is not a set with too few reviews: the
    archive holds nothing of that product, and the browser added nothing
    either, so the note says that the read covered nothing.
    """
    if body is not None and "does not cover" in str(body.get("reviews_note") or "").lower():
        return ARCHIVE_FALLBACK_NOT_COVERED_NOTE
    return ARCHIVE_FALLBACK_EMPTY_NOTE


def page_count(body) -> tuple[int | None, int | None]:
    """The page the answer is and the number of pages there are.

    The bulk answer carries ``current_page`` and ``num_pages``, and they are
    the truth about the pages that are left. An answer that carries no page
    count leaves the row count as the only rule.
    """
    current = body.get("current_page")
    total = body.get("num_pages")
    if isinstance(current, int) and isinstance(total, int):
        return current, total
    return None, None


# A host that refuses the browser read. The drive wrapper of the functional
# suite sets this variable, because a command that opens a browser on that host
# is refused: the read stays on the API and the refusal is a state (F-35).
BROWSER_REFUSED_VARIABLE = "PARAZUN_BROWSER_REFUSED"


def browser_refused() -> bool:
    """True when this host refuses the browser read."""
    value = os.environ.get(BROWSER_REFUSED_VARIABLE, "").strip().lower()
    return value not in ("", "0", "false", "no", "off")


class ParazunError(RuntimeError):
    """A refusal from the API, or a transport fault that never reached it."""

    def __init__(self, status: int, message: str, body: str = "",
                 reason: str | None = None):
        self.status = status
        self.body = body
        reason = reason or REFUSAL_REASONS.get(status, "The request failed.")
        super().__init__(f"[{status}] {reason} {message}".strip())


def is_missing_asin(error: "ParazunError") -> bool:
    """True when a refusal says the ASIN is not in the answer of the bulk read.

    Two shapes say it: the origin refuses the query with 404, and the answer
    comes back without the ASIN, which the coverage gate raises. Every other
    refusal is about the request and not about the subject, so it is never
    probed and never named as a dead ASIN.
    """
    return error.status == 404 or "came back short" in str(error)


class Parazun:
    """A small client for the Parazun Amazon Data API."""

    # The limit of one run of the command line client. The client waits up to
    # 150 s for the API, so the adapter waits a little longer and lets the
    # client report its own timeout.
    def __init__(self, timeout: int = 180):
        self.timeout = timeout
        self.last_status: int | None = None
        self.last_headers: dict[str, str] = {}
        self.browser_reads = 0

    # -- the request ---------------------------------------------------

    @staticmethod
    def _status_and_headers(stderr: str) -> tuple[int | None, dict[str, str]]:
        """The status and the headers out of the status line of the client."""
        for line in reversed((stderr or "").splitlines()):
            text = line.strip()
            if not text.startswith("HTTP "):
                continue
            head, _, rest = text.partition("|")
            parts = head.split()
            status = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else None
            headers: dict[str, str] = {}
            for item in rest.split():
                name, sep, value = item.partition("=")
                if sep:
                    headers[name.lower()] = value
            return status, headers
        return None, {}

    def get(self, path: str, **params) -> dict:
        """Call one operation of the API and return the parsed body.

        The read runs the Parazun command line client. The client owns the
        credential, the refresh of the token and the base URL. It writes the
        JSON body to stdout and the status line to stderr, and a refusal ends
        the run with exit code 1 and its body on stderr.
        """
        if not path.startswith("/"):
            path = "/" + path
        query = {name: value for name, value in params.items() if value is not None}
        binary = shutil.which(CLI_BINARY)
        if not binary:
            raise ParazunError(
                0,
                "The Parazun CLI is not on the path. Install it with "
                "'uv tool install git+https://github.com/arscera/parazun-cli.git', "
                "or set PARAZUN_API_KEY in the environment.",
                reason="The Parazun CLI is not on the path.",
            )
        command = [binary, "request", path]
        for name, value in query.items():
            command += ["--param", "%s=%s" % (name, value)]
        try:
            result = subprocess.run(command, capture_output=True, text=True,
                                    timeout=self.timeout)
        except subprocess.TimeoutExpired as error:
            raise ParazunError(
                0, "The request did not finish in %d seconds." % self.timeout) from error
        except OSError as error:
            raise ParazunError(0, "The Parazun CLI could not be run: %s" % error) from error
        self.last_status, self.last_headers = self._status_and_headers(result.stderr)
        if result.returncode != 0:
            raise ParazunError(self.last_status or 0,
                               self._refusal_text(result.stderr), result.stderr)
        try:
            return json.loads(result.stdout)
        except ValueError as error:
            raise ParazunError(0, "The answer of the CLI was not JSON.", result.stdout) from error

    @staticmethod
    def _refusal_text(stderr: str) -> str:
        """The plain reason of a refusal, out of what the CLI wrote."""
        text = (stderr or "").strip()
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            try:
                data = json.loads(text[start:end + 1])
            except ValueError:
                data = None
            if isinstance(data, dict):
                if isinstance(data.get("error"), str) and data["error"]:
                    return data["error"]
                for key in ("message", "detail"):
                    if data.get(key):
                        return str(data[key])
        lines = [line for line in text.splitlines() if line.strip()]
        if len(lines) > 1:
            lines = lines[:-1]
        return " ".join(lines)[:400] or "The Parazun CLI refused the request."

    # -- the operations ------------------------------------------------

    def search(self, keywords: str, region: str = "US", page: int = 1, **extra):
        return self.get("/search", keywords=keywords, region=region, page=page, **extra)

    def autocomplete(self, prefix: str, region: str = "US"):
        return self.get("/autocomplete", prefix=prefix, region=region)

    def product(self, asin: str, region: str = "US"):
        return self.get("/product", asin=asin, region=region)

    def offers(self, asin: str, region: str = "US", page: int = 1, zip_code: str | None = None):
        return self.get("/product/offers", asin=asin, region=region, page=page, zip_code=zip_code)

    def reviews(self, asin: str, region: str = "US", sort_by: str = "helpful",
                page: int = 1, source: str | None = None,
                min_reviews: int = DEFAULT_MIN_REVIEWS, **extra):
        """The review read of one ASIN, from the source that fits.

        Two sources answer a review read:

        - the browser of this machine, which is the customer's own session and
          carries the reviews of today;
        - the 2023 archive, which is the whole set of the reviews that were
          public on amazon.com in 2023, with the sort and the filters
          working.

        The caller names the source. When the caller names none, the region
        chooses: the US region answers from the archive, because the browser
        read of amazon.com carries no customer review item without a
        signed-in session, and every other region answers from the browser.

        The archive path has the browser of the customer behind it. The
        archive answers first, and the browser answers when the archive does
        not answer with enough reviews.
        """
        chosen = (source or default_review_source(region)).strip().lower()
        if chosen == SOURCE_ARCHIVE:
            return self.archive_with_fallback(asin, region, sort_by=sort_by,
                                              page=page, min_reviews=min_reviews,
                                              **extra)
        if chosen == SOURCE_BROWSER:
            return self.browser_reviews(asin, region, sort_by=sort_by,
                                        page=page, **extra)
        raise ParazunError(
            0,
            "The review source '%s' is not one of the two sources: %s and %s."
            % (chosen, SOURCE_ARCHIVE, SOURCE_BROWSER),
            reason="The review source is not known.")

    def archive_with_fallback(self, asin: str, region: str,
                              sort_by: str = "helpful", page: int = 1,
                              min_reviews: int = DEFAULT_MIN_REVIEWS, **extra):
        """The archive path, with the browser of the customer behind it.

        The archive answers first. When it does not answer with enough review
        items -- the archive does not hold the product, or it holds fewer
        than the caller asked for -- the browser of the customer answers
        instead, because it carries the reviews of today.

        The fallback is a fallback and not a replacement: when the browser
        adds nothing, the answer of the archive is the report, because it is
        the better of the two. A refusal of the request itself is never a
        fallback, because it is not a shortage of reviews.
        """
        from .browser.driver import BrowserError

        archive_body = None
        try:
            archive_body = self.archive_reviews(asin, region, sort_by=sort_by,
                                                page=page, **extra)
        except ParazunError as error:
            if error.status not in ARCHIVE_FALLBACK_STATUSES:
                raise
            # the archive does not hold this product: that is a shortage of
            # reviews and not a failure, so the body is the not-covered body
            archive_body = self.archive_not_covered(asin, region, error)
        if archive_body is not None and archive_rows(archive_body) >= min_reviews:
            return archive_body

        # the archive did not answer with enough reviews
        try:
            browser_body = self.browser_reviews(asin, region, sort_by=sort_by,
                                                page=page, **extra)
        except (ParazunError, BrowserError) as error:
            if archive_body is None:
                # neither path answered: the failure of the browser is the report
                raise
            # the archive had an answer and the browser failed: the answer of
            # the archive is the better one, and the failure is carried with it
            archive_body["reviews_fallback"] = (
                "%s The browser read failed: %s" % (fallback_empty_note(archive_body),
                                                   error))
            return archive_body

        if browser_pages(browser_body) >= 1:
            browser_body["reviews_fallback"] = ARCHIVE_FALLBACK_NOTE
            browser_body["reviews_note"] = join_notes(
                browser_body.get("reviews_note"),
                archive_body.get("reviews_note") if archive_body else None,
                ARCHIVE_FALLBACK_NOTE)
            return browser_body

        # the browser added nothing
        if archive_body is None:
            browser_body["reviews_fallback"] = fallback_empty_note(browser_body)
            return browser_body
        archive_body["reviews_fallback"] = fallback_empty_note(archive_body)
        return archive_body

    def archive_not_covered(self, asin: str, region: str,
                            error: "ParazunError | None" = None) -> dict:
        """The answer of an archive that does not hold the product.

        The API answers a product it does not hold in two shapes: an empty
        body with the note that the archive does not cover it, and a not
        found. The measured endpoint answers the same product with both
        shapes, so the client turns the not found into the empty body and
        one product has one report. The note of the API is the note of this
        body, so the two shapes read the same.

        The body carries no size of the set, because a product the archive
        does not hold has no size of the set here. The report says the read
        covered nothing, and never that the product has no reviews.
        """
        note = ARCHIVE_NOT_COVERED_NOTE
        if error is not None:
            note = join_notes(note, str(error))
        return {
            "reviews": [],
            "reviews_source": SOURCE_BROWSER,
            "reviews_note": note,
        }

    def archive_reviews(self, asin: str, region: str = "US",
                         sort_by: str = "helpful", page: int = 1, **extra):
        """The review read from the 2023 archive.

        The corpus is amazon.com, so the archive answers the US region only.
        A read for another region is refused here rather than answered with
        another marketplace's reviews.

        The archive answers the review items themselves, so the body carries
        the rows, the size of the set and the rating histogram. The body
        also names the provider in ``reviews_source`` and the vintage in
        ``reviews_note``.
        """
        if str(region).strip().upper() != ARCHIVE_REGION:
            raise ParazunError(
                0,
                "The 2023 review archive holds amazon.com only, so the read "
                "for %s is refused. Read it from the browser of the machine."
                % region,
                reason="The archive does not cover this region.")
        for name in ARCHIVE_UNSUPPORTED_PARAMS:
            if extra.get(name):
                raise ParazunError(
                    0,
                    "The archive stores no image and no video field, so it "
                    "cannot answer the '%s' filter. The answer would be the "
                    "whole set and would read as a filtered one." % name,
                    reason="The archive cannot answer this filter.")
        params = {"asin": asin, "region": ARCHIVE_REGION, "sort_by": sort_by,
                  "page": page}
        for name in ("reviewer_type", "format_type", "filter_by_keyword"):
            value = extra.get(name)
            if value:
                params[name] = value
        keyword = extra.get("keyword")
        if keyword and not params.get("filter_by_keyword"):
            params["filter_by_keyword"] = keyword
        return self.get("/product/reviews", **params)

    def browser_reviews(self, asin: str, region: str, sort_by: str = "helpful",
                         page: int = 1, max_pages: int | None = None,
                         sleep: float | None = None, label: str | None = None,
                         **extra) -> dict:
        """The review read through the browser of this machine.

        The browser is the customer's own and the session is the customer's
        own. The collection holds no credential, and the read never types a
        password.

        A host that refuses the browser read gets a refusal and never a
        browser: the wrapper of the drive sets the variable, and the read
        stays on the API.
        """
        if browser_refused():
            raise ParazunError(
                0,
                "The browser read is refused on this host: %s is set, so the "
                "review read stays on the API and the refusal is a state."
                % BROWSER_REFUSED_VARIABLE,
                reason="The browser read is refused on this host.")
        from .browser import provider

        domain = marketplaces.domain_for_region(region)
        cap = int(os.environ.get("PARAZUN_REVIEWS_MAX_ASINS",
                                 provider.DEFAULT_MAX_ASINS))
        if self.browser_reads >= cap:
            return provider.build_body(
                [], stopped="the cap of %d ASINs" % cap,
                note="The run reached the cap of %d ASINs for the browser "
                     "read. The rest of the ASINs were not read." % cap,
                asin=asin, domain=domain, sort_by=sort_by)
        self.browser_reads += 1
        return provider.read_reviews(
            asin, domain, sort_by=sort_by,
            reviewer_type=extra.get("reviewer_type"),
            format_type=extra.get("format_type"),
            media_type=extra.get("media_type"),
            keyword=extra.get("filter_by_keyword") or extra.get("keyword"),
            start_page=page, max_pages=max_pages, sleep=sleep,
            label=label or "")

    def related(self, asin: str, region: str = "US"):
        return self.get("/product/related-asins", asin=asin, region=region)

    def summaries(self, asins: str, region: str = "US", all_: str = "1", page: int = 1):
        return self.get("/product/summaries", asins=asins, region=region, all=all_, page=page)

    def summaries_all(self, asins: list[str], region: str = "US") -> dict:
        """Every summary row of a list of ASINs, in the order of the request.

        The bulk endpoint takes at most 300 ASINs in one request and answers
        at most 48 rows in one page, so the list is cut into chunks of 300
        and every chunk is paged through. The pages of a chunk are read by
        the page count of the answer, and the row count is the rule only for
        an answer that carries no page count. A read that comes back short
        raises, because a short read is a gap and not a price of zero, and
        there is no fallback to the per ASIN read.
        """
        wanted = [asin for asin in asins if asin]
        rows: dict[str, dict] = {}
        for chunk in chunks(wanted, SUMMARIES_MAX_ASINS):
            rows.update(self._summary_chunk(chunk, region))
        self._check_coverage(wanted, rows)
        return {"results": [rows[asin] for asin in wanted]}

    def _summary_chunk(self, chunk: list[str], region: str) -> dict:
        """Every summary row of one chunk of ASINs, keyed by the ASIN.

        The answer carries the page it is and the number of pages there are,
        and the loop follows that count. The row count is the rule only for
        an answer that carries no page count, because an ASIN that does not
        exist anymore makes a page short while the pages behind it still
        carry rows.
        """
        delivered: dict[str, dict] = {}
        page = 1
        while True:
            body = self.summaries(asins=",".join(chunk), region=region, page=page)
            rows = list(body.get("results") or [])
            before = len(delivered)
            for row in rows:
                asin = row.get("asin")
                if asin:
                    delivered.setdefault(asin, row)
            if all(asin in delivered for asin in chunk):
                break
            if len(delivered) == before:
                break
            current, total = page_count(body)
            if current is None or total is None:
                if len(rows) < SUMMARIES_PAGE_SIZE:
                    break
                page += 1
            elif current >= total:
                break
            else:
                page = current + 1
        return delivered

    def _check_coverage(self, wanted: list[str], delivered: dict[str, dict]) -> None:
        """Fail loud when the answer does not cover the requested ASINs.

        The truth set is the requested list of ASINs. A gate that walks the
        delivered rows cannot fail on a missing value. The ASINs that the
        answer delivered and the request never asked for are named too,
        because the API answers with the new ASIN of a product whose ASIN
        has changed.
        """
        missing = [asin for asin in wanted if asin not in delivered]
        if not missing:
            return
        asked = set(wanted)
        unexpected = [asin for asin in delivered if asin not in asked]
        parts = ["These requested ASINs are missing from the answer of "
                 "/product/summaries: %s." % ", ".join(missing)]
        if unexpected:
            parts.append("The answer delivered these ASINs that were never "
                         "requested: %s." % ", ".join(unexpected))
        parts.append("A delivered ASIN that was not requested can be the new "
                     "ASIN of a missing one.")
        raise ParazunError(0, " ".join(parts), reason="The bulk read came back short.")

    def refused_asins(self, asins: list[str], region: str = "US",
                      budget: int = REFUSAL_PROBE_BUDGET) -> dict:
        """The ASINs of a bulk query the origin refuses, read one at a time.

        The bulk endpoint answers one status for the whole query, so a dead
        ASIN refuses every ASIN of the query and the refusal names no subject.
        This reads the ASINs on their own until the budget is spent, so a
        command can name the ASINs the origin refuses instead of saying only
        that the query returned nothing.

        A refusal that is not a missing ASIN (a bad credential, a spent
        allowance, a spent rate limit, a transport fault) stops the probe and
        is returned as the reason, because it is a fact about the request and
        not about any ASIN.
        """
        wanted = [asin for asin in asins if asin]
        refused: list[str] = []
        unprobed: list[str] = []
        stopped = ""
        for index, asin in enumerate(wanted):
            if index >= budget:
                unprobed = wanted[index:]
                break
            try:
                self.summaries_all([asin], region=region)
            except ParazunError as error:
                if not is_missing_asin(error):
                    stopped = str(error)
                    unprobed = wanted[index:]
                    break
                refused.append(asin)
        return {"refused": refused, "unprobed": unprobed, "stopped": stopped}

    def categories(self, region: str = "US", parent_id: int | None = None, page: int = 1, size: int = 1000):
        return self.get("/category", region=region, parent_id=parent_id, page=page, size=size)

    def descendants(self, node_id: int, level: int | None = None):
        return self.get("/category/descendants", node_id=node_id, level=level)

    def departments(self, region: str = "US"):
        return self.get("/departments", region=region)

    def deals(self, region: str = "US", page: int = 1):
        return self.get("/deals", region=region, page=page)

    def bestsellers_by_category(self, node_id: int, region: str = "US"):
        return self.get("/bestseller/by-category", node_id=node_id, region=region)

    def bestsellers_by_department(self, alias: str, region: str = "US"):
        return self.get("/bestseller/by-department", alias=alias, region=region)

    def new_releases_by_category(self, node_id: int, region: str = "US"):
        return self.get("/new-releases/by-category", node_id=node_id, region=region)

    def new_releases_by_department(self, alias: str, region: str = "US"):
        return self.get("/new-releases/by-department", alias=alias, region=region)

    def seller(self, seller_id: str, region: str = "US", **extra):
        return self.get("/seller", seller_id=seller_id, region=region, **extra)

    def search_aliases(self, region: str = "US"):
        return self.get("/search/aliases", region=region)


