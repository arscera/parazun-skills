# The archive read, and where it is useful

The Parazun Amazon Data API answers `GET /product/reviews` from the Amazon
Reviews 2023 archive for the United States, and from the live path for every
other region. The archive holds amazon.com only.

This document records what the archive answers, what it does not answer, and
which skill of the collection each part of it serves. It was measured against
the live API on 2026-12-01, from the production host, with a key minted there
and deleted there.

## Why the archive exists in this collection

The browser read is the customer's own session. On amazon.com it answers with
**no customer review item** without a signed-in session, so a review read of
a US listing that depends on the browser returns nothing and the collection
has to report an empty read. The archive answers the review items themselves,
so a US listing has a review set that needs no session and no credential.

**THE BROWSER READ OF AMAZON.COM ANSWERS THE SIGN-IN WALL.** Measured on
2026-12-01 from a headless host that has `uvx` and `patchright-cli`: the read
of `https://www.amazon.com/product-reviews/B0DXJQT19B/?sortBy=helpful&pageNumber=1`
lands on `https://www.amazon.com/ap/signin?...`, the page says "Sign in or
create account", the state is `sign_in`, and the read stops with the note that
the machine has no display. The same happens for a listing the archive holds.
So the fallback of a US listing is a fallback that has to be earned: without a
signed-in Amazon session the browser adds nothing, and the report says that
the read covered nothing.

The archive is a history, not a feed: it holds the reviews that were public
on amazon.com in 2023. A rating, a complaint share and a review count read
from it describe the set of 2023, and every number that comes from it carries
that vintage.

## What the answer carries

| Field | What it means |
| --- | --- |
| `reviews` | The review items of the page, twenty a page |
| `reviews_total` | The number of reviews in the set the pages cover |
| `reviews_pages` | The number of pages of that set, at twenty reviews a page |
| `reviews_complete` | True when this answer carries every review of that set |
| `reviews_source` | `archive-2023` for the archive, `browser` for the live path |
| `reviews_note` | The vintage, and any caveat of the provider |
| `insights` | The rating bands of the set, with the counts |
| `summary` | The average rating and the count of the set |

The review items carry the rating, the title, the date, the verified-purchase
flag and the review text. The corpus carries no display name, so
`profile_name` is empty, and the corpus carries no image or video field, so
`images` is null.

## What was measured

| Read | Answer |
| --- | --- |
| `B07SMB74M8`, US | `archive-2023`, 100 reviews in the set, 5 pages, 20 rows, 388 ms |
| the same, page 5 | `reviews_complete` is true, 20 rows |
| the same, page 6 | 404, "Cannot retrieve reviews page 6" |
| `B0BR3M8XHK`, US | `archive-2023`, 3 reviews in the set, 1 page, 3 rows, `reviews_complete` true |
| `B00FLYWNYQ`, US | `archive-2023`, 41,147 reviews in the set, 2,058 pages, "4.6 out of 5 stars, 41,147 ratings, 2014-2023 (Amazon archive)", 3,889 ms |
| `reviewer_type=avp_only_reviews` | The set narrows from 100 to 73 |
| `filter_by_keyword=box` | The set narrows from 100 to 27, 2 pages |
| `sort_by=recent` | A different order, and the note adds that the set is short: the read stops at 4 block ranges and 256 KB a request. The page carried 19 rows, not 20 |
| `format_type=current_format` | Not applied. The note says so: the archive stores the reviews at product level and cannot separate them by variant |
| `media_type=media_reviews_only` | Not applied. The set stayed at 100 for both values, and every row carried no image. **The collection refuses this filter** rather than pass it to an answer that ignores it |
| `B0D1XD1ZV3`, JP | `browser`, 5 rows, no totals, 4,698 ms |
| `B0D1XD1ZV3`, GB | `browser`, 5 rows, no totals, 10,650 ms |
| a product the archive does not hold, US | 200, `browser`, **0 rows**, the note "the 2023 Amazon archive does not cover this product", 1,557 ms to 12,565 ms |
| the same not-covered ASIN, four calls | three answered 200 with the note and no row, one answered 404, "This Amazon page is unsupported, please contact support for help." |
| the browser read of a US listing, this host | the page redirects to `https://www.amazon.com/ap/signin?...`, the state is `sign_in`, the read stops, and the note says the machine has no display |

**THE COVERAGE FOLLOWS THE AGE OF THE PRODUCT.** Over fourteen ASINs from a
live search of "usb c hub", "wireless keyboard" and "air purifier": five were
covered, five were not, and four were not listed on amazon.com at all. The
covered ones were the older products and the uncovered ones were the recent
ones. The corpus ends in 2023.

**AN ANSWER THAT THE ARCHIVE DOES NOT COVER IS NOT A PRODUCT WITH NO REVIEWS.**
It answers 200 with no review item, because the live path of amazon.com does
the same without a signed-in session. The read state is `not-covered`, the
note says which of the two happened, and the report says that the read
covered nothing.

**A LISTING THE ARCHIVE DOES NOT HOLD ALSO REFUSES SOMETIMES, AND THE TWO
SHAPES ARE ONE FACT.** The same ASIN (`B0DXJQT19B`) answered 200 with the note
and no review item, and answered 404 with the reason of the live path, "This
Amazon page is unsupported, please contact support for help.". Measured over
four calls of that ASIN on 2026-12-01: three answered 200 with the note and
one answered 404. The two shapes are one fact — the archive does not hold that
product — so the client turns the 404 into the empty body that the 200 shape
carries, and one product has one report.

**WITHOUT THAT, ONE PRODUCT PRODUCED TWO REPORTS.** The 200 shape gave the
not-covered report. The 404 shape left the client with no answer from the
archive, so a browser that could not run replaced the whole report with its
own failure, and the caller never learned that the archive did not hold the
product.

**THE REPORT OF A PRODUCT THE ARCHIVE DOES NOT HOLD.** The report names both
paths, it carries the refusal of the archive, and it never says that the
product has no reviews:

```
Reviews read: 0
Source: the 2023 Amazon archive does not hold this product | the live path answered with no review item
Note: the 2023 Amazon archive does not cover this product; [404] The request failed. This Amazon page is unsupported, please contact support for help.
Fallback: The 2023 archive does not hold this product, and the browser of the machine added none, so the read covered nothing. The browser read failed: ...
The 2023 archive does not hold this product, and the live path answered with no review item. That is not a product with no reviews. Say that the read covered nothing.
```

## The fallback: the browser of the customer

**THE ARCHIVE ANSWERS FIRST, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE
ARCHIVE DOES NOT ANSWER WITH ENOUGH REVIEWS.**

The archive does not hold every product. It holds the products that existed
up to 2023, and it holds a thin set for the products that arrived after it.
Over fourteen ASINs from a live search, five were covered and five were not,
and the uncovered ones were the recent ones. For those, the archive answers
with no review item, and the live path of amazon.com answers with no review
item either, because the live path needs a signed-in session.

So the read falls back to the browser of the customer, which is the
customer's own session and carries the reviews of today.

**THE FALLBACK IS A FALLBACK AND NOT A REPLACEMENT.** When the browser adds
nothing — no session, a bot check, a page that brought no review — the answer
of the archive is the report, because it is the better of the two. The report
says which path answered, and it never says that a product has no reviews when
neither path answered.

**THE FALLBACK OF A PRODUCT THE ARCHIVE DOES NOT HOLD SAYS THAT THE READ
COVERED NOTHING.** The archive holds nothing of that product, and the browser
added nothing either, so the note of the fallback is not the note of a set
with too few reviews. It says that the read covered nothing, and the refusal
of the archive is carried with it.

**A REFUSAL OF THE REQUEST IS NOT A FALLBACK.** A bad credential, an empty
allowance and a spent rate limit are reasons the request did not reach the
read, not a shortage of reviews, and the read fails loudly on them. The
archive refuses on 404, and that is a shortage, so the browser answers.

`--min-reviews` sets how many review items the archive must answer with. The
default is 5, which is the floor the review checker of this collection states:
a set of one or two rows cannot carry a theme, a trend or a rating spread. A
set from the archive that is shorter than that opens the browser of the
machine behind it. A caller that wants a larger sample asks for it and the
browser answers behind the archive.

## Where the archive is useful, skill by skill

Twelve skills of the collection read the reviews. Eleven of them now read a
US listing from the archive, and one keeps the browser read.

| Skill | What it needs the reviews for | The archive |
| --- | --- | --- |
| `amazon-review-analyzer` | The review set, the ratings, the dates, the verified-purchase flags, the complaints, the feature requests | **Yes.** The whole set with its dates, so a theme and a trend have a sample that is not eight items |
| `amazon-review-checker` | The signals of a manipulated set: the verified share, the date clustering, the rating spread, the length of the bodies | **Yes.** The date clustering needs a date range, and the sample size is the limit the skill already warns about |
| `amazon-product-differentiation` | The praise and the complaints of two or more competitors | **Yes.** On amazon.com the browser read returns nothing for any competitor, so the comparison cannot be made at all without the archive |
| `affiliate-amazon-niche-finder` | The review angles of the top result of a niche | **Yes.** The angles are the complaints, and the complaints need the review text |
| `affiliate-amazon-listicle` | The review themes that give the cons | **Yes.** The same |
| `amazon-listing-doctor` | The rating spread and the complaints of a listing | **Yes.** A diagnosis needs the complaint set, and amazon.com gives no items without a session |
| `amazon-seller-analytics` | The complaint themes and the trend of the reviews | **Yes.** The archive is the only path that carries a date series over years, and a trend is the thing this skill measures |
| `amazon-brand-protection` | The counterfeit signals in the reviews | **Yes, with a limit.** The archive shows the complaint text that proves a counterfeit, and the vintage says how old it is. A counterfeit that started after 2023 is not in it |
| `amazon-competitor-analysis` | The sentiment of the competitors, with `--reviews` | **Yes.** The same as the differentiation read |
| `amazon-cosmo-listing-audit` | The questions and the phrases of the buyers | **Yes.** The phrases are the review text |
| `amazon-marketplace-toolkit` | The reviews of a product | **Yes.** The same |
| `amazon-suspension-appeal` | The reviews that carry the quality complaint, sorted by recent | **No.** An appeal is about the reviews Amazon sees now. The archive holds 2023, so it is the wrong evidence for an appeal, and the browser read of the customer's session is the path. On amazon.com that read needs the customer's session |

## The rule that the collection carries

- **A US LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE
  ANSWERS WHEN THE ARCHIVE DOES NOT.**
- **The archive holds the reviews that were public on amazon.com in 2023, so
  every number carries that vintage.**
- **When the archive does not answer with enough reviews the read falls back
  to the browser of the machine**, and the fallback is a fallback: when the
  browser adds nothing, the answer of the archive is the report.
- **A US listing the archive does not hold answers with no review item and a
  note that says so, or the read refuses with the reason of the live path.**
  Neither is a product with no reviews.
- **A product the archive does not hold has one report, whatever shape the
  archive answers with.** The client turns the not found into the empty body
  of the note, so the report names both paths and says that the read covered
  nothing.
- **The media filter is refused on the archive path.** The archive stores no
  image and no video field, so it cannot answer the question, and an answer
  that ignores the filter would read as a filtered one.
- **The format filter is not applied**, and the note of the answer says so.

## The source of the rule

The rule of the source is in the client, `tools/parazun/parazun_api.py`:

- `default_review_source(region)` is the one place that says the US region
  answers from the archive and every other region answers from the browser.
- `archive_reviews()` refuses a region the archive does not hold, and refuses
  a filter the archive cannot answer.
- `archive_with_fallback()` is the fallback: the archive answers first, the
  browser of the customer answers when the archive does not answer with
  enough reviews, and the answer of the archive is the report when the
  browser adds nothing.
- `archive_not_covered()` builds the body of a product the archive does not
  hold, from the refusal of the archive and from the empty answer of the API,
  so the two shapes of that fact read the same.
- `fallback_empty_note()` names the note of a browser that added nothing, and
  it names the note of the not-covered case separately.
- `reviews()` dispatches on the source, and a source it does not know is a
  refusal and not a fallback.

The check that holds it is `scripts/check_review_source.py`: every file that
names the review operation must name the archive, and the Data Sources row
that names it must carry the region. Its self test holds the check to a file
that names the operation without the region.

The command is:

```bash
python3 tools/parazun/cli.py reviews <ASIN> --source archive
```

The source is `auto` by default, and `auto` means the archive for the US
region and the browser for every other region.
