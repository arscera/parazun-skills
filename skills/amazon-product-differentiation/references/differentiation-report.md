# The differentiation report

## Contents

- The four levels
- The five dimensions
- The pain point taxonomy and the bands
- The selling point taxonomy
- The opportunities
- The positioning
- The action plan
- What the reads can and cannot show
- A worked example
- Where each rule comes from

## The four levels

The upstream runs the analysis at the level the data unlocks, and it says so
in its own table.

| The level | The data it needs | What it unlocks |
| --- | --- | --- |
| L1 Basic | the product information | the basic comparison matrix |
| L2 Pain Points | and the negative reviews of the competitors | the pain point analysis |
| L3 USP | and the positive reviews of your own product | the selling point extraction |
| L4 Complete | and the market data, which is the price and the rating of the set | the full strategy and the action plan |

A level the data does not reach is named, and the report says what the next
level would need. The engine of the upstream decides the level the same way:
it needs the products, then the negative reviews of the competitors, then the
positive reviews of your own product, then a price and a rating above zero.

## The five dimensions

| The dimension | The method | The output |
| --- | --- | --- |
| Feature Gap | the competitor comparison | the missing features list |
| Pain Points | the negative review reading | the top complaints, ranked |
| Selling Points | the positive review reading | the key USPs identified |
| Price Position | the price-value mapping | the positioning quadrant |
| Quality Signals | the review sentiment | the quality perception score |

**THE UPSTREAM'S OWN ENGINE COMPUTES ONLY PART OF THAT TABLE.** Its engine
computes the comparison matrix, the price position, the rating position, the
pain points and the selling points, the opportunities, the positioning and the
action items. It never computes a quality perception score and it never draws a
quadrant, so the report gives the two numbers the reads carry, the rating of
the set and the share of the reviews the read covered that are negative, and
never converts them into a score the upstream does not define. Its English
report is also narrower than its own output example: the English formatter
prints the matrix, the pain points and the opportunities and leaves out the
selling points, the positioning and the action plan, so the report follows the
output example of the upstream and not its formatter.

## The pain point taxonomy and the bands

The categories, their names and the keyword lists are the engine of the
upstream (`scripts/analyzer.py`, `PAIN_POINT_KEYWORDS`, lines 59 to 84). The
English lists are the ones this report uses.

| The category | The name in the report | The keywords |
| --- | --- | --- |
| quality | Quality Issues | cheap, broke, broken, flimsy, poor quality, fell apart, defective, doesn't last, stopped working |
| function | Functionality Problems | doesn't work, not working, malfunction, missing feature, can't, won't, failed, useless |
| design | Design Flaws | ugly, looks cheap, bulky, heavy, uncomfortable, awkward, hard to use, confusing |
| size | Size/Fit Issues | too small, too big, wrong size, doesn't fit, smaller than expected, bigger than |
| shipping | Shipping/Packaging | late, damaged, wrong item, missing parts, packaging |
| value | Value Concerns | overpriced, not worth, waste of money, rip off, too expensive |

**A REVIEW CAN COUNT IN MORE THAN ONE CATEGORY.** The engine moves on to the
next category after a keyword matches, so one review that names a cheap part
and a late delivery counts in quality and in shipping.

**THE BANDS ARE COUNTS OF REVIEWS.** Five or more reviews is high, two to four
is medium and one is low (`analyzer.py`, line 235). The engine keeps up to
three example reviews per category and cuts each of them at 100 characters.
Every category with at least one mention is listed, so a category at low is
still a category the report names.

**THE BANDS ARE BANDS OF THE SAMPLE.** A read that covered two reviews cannot
produce a high severity, and the report says how many reviews the read covered
next to every count.

## The selling point taxonomy

The categories, their names and the keyword lists are the engine of the
upstream (`scripts/analyzer.py`, `SELLING_POINT_KEYWORDS`, lines 86 to 107).

| The category | The name in the report | The keywords |
| --- | --- | --- |
| quality | Build Quality | solid, sturdy, durable, well made, high quality, premium, excellent, perfect |
| function | Functionality | works great, works perfectly, easy to use, convenient, efficient, powerful, fast |
| design | Design & Aesthetics | beautiful, sleek, stylish, modern, compact, lightweight, elegant |
| value | Value for Money | great value, worth it, good price, affordable, best purchase, recommend |
| service | Service & Shipping | great service, fast shipping, well packaged, responsive seller |

The strength runs strong at five or more reviews, medium at two to four and
weak at one (`analyzer.py`, line 277). The set is the positive reviews of YOUR
OWN product, and a competitor's praise is never a selling point of yours.

## The opportunities

The engine builds the opportunities from four rules (`analyzer.py`, lines 317
to 386), and every opportunity carries an angle, a priority, an action and an
impact.

| The trigger | The angle | The priority | The action | The impact |
| --- | --- | --- | --- | --- |
| a pain point of high severity | function when the category is function, quality otherwise | high | improve the category and highlight it in marketing | High - directly addresses customer pain |
| the price position is below the average | price | medium | emphasise the value proposition in marketing | Medium - price-sensitive customers |
| the price position is above the average | price | high | highlight the premium features and the quality | High - must justify price premium |
| the rating position is above the average | quality | high | display the rating prominently and collect more reviews | High - social proof advantage |
| always | audience | medium | identify the underserved segment and tailor the product and the marketing | Medium - reduced competition in niche |

## The positioning

The engine picks the type from the two positions (`analyzer.py`, lines 389 to
439).

| The positions | The type | The target audience | The price strategy | The key message |
| --- | --- | --- | --- | --- |
| the price above the average and the rating above the average | premium | quality-conscious buyers willing to pay more | maintain the premium pricing and bundle with extras | the premium choice for discerning customers |
| the price below the average | value | price-sensitive buyers seeking good deals | competitive pricing, volume-focused | same quality, better price |
| anything else | balanced | mainstream buyers seeking reliable products | market-aligned pricing | the trusted choice |

The marketing angles are the first three opportunities of high priority.

## The action plan

The engine builds three kinds of item (`analyzer.py`, lines 442 to 484).

| The source | The category | The priority | The timeline |
| --- | --- | --- | --- |
| the first two pain points of high or medium severity | Product | P1 when the severity is high, P2 otherwise | 1-3 months |
| the first two opportunities of high priority | Marketing | P1 | Immediate |
| the positioning type | Positioning | P1 | Ongoing |

## What the reads can and cannot show

MEASURED ON 2026-12-17, on the US marketplace, with three listings of the term
`portable blender`.

- **A listing can carry no price while the search row of the same product
  carries one.** `B0C2FF4JD1` answered no price from its listing and 49.99 from
  its row on the search page, so the price of a product comes from its listing
  or from its search row and the matrix names the read every price came from.
- **The two reads can answer a different rating and a different rating count.**
  `B0C2FF4JD1` answered 4.2 from 14,798 ratings on its listing and 4.3 from
  14,800 ratings on its search row, on the same day.
- **A listing can carry no brand, no seller and no date.** Two of the three
  listings answered no brand, no `sold_by`, no `ships_from` and no
  `date_first_available`.
- **The image count was zero on all three listings.** The raw answer of the API
  carried an empty image list, so the report never builds a gap on the image
  count.
- **The archive answered two reviews for a product with 14,798 ratings.** The
  read reported `archive-2023`, two rows, the set complete, and the note that
  the rows are ordered by the helpful votes of the archive and not by the date.
- **The archive does not cover every product.** Two of the three listings
  answered `the 2023 Amazon archive does not cover this product`, and the
  browser of the machine added nothing: one of the two carried the error
  `[404] The request failed. This Amazon page is unsupported`.
- **The review rows of the archive are short.** The two rows measured carried
  34 and 62 characters of text.

## A worked example

The comparison is the three listings of the term `portable blender`, read on
2026-12-17 on the US marketplace. The product under review is `B0HQGSV4PY`.

| The listing | The price | The rating | The rating count | The bullets | The rank |
| --- | --- | --- | --- | --- | --- |
| B0HQGSV4PY, the product under review | 14.99 USD, from the listing | 5.0 | 18 | 5 | 11,197 |
| B0C2FF4JD1 | 49.99, from the search row, because the listing carried no price | 4.2 from the listing, 4.3 from the search row | 14,798 from the listing | 10 | 144 |
| B0C2FRWBD6 | 39.99 USD, from the listing | 4.3 | 14,805 | 10 | 121 |

The feature rows are the bullets of the three listings, and the first bullet of
each is the sample row: the product under review names a high speed and
efficient mixing, `B0C2FF4JD1` names a powerful portable blending and
`B0C2FRWBD6` names a blending anywhere claim. A feature row is a claim the
seller makes and never a measured specification.

The positions of the set: the average price is 34.99 over the three prices, so
the product under review sits below the average; the average rating is 4.5 over
the three ratings, so it sits above the average.

**THE LEVEL IS L1.** The review read of `B0C2FF4JD1` answered two rows, one at
one star and one at four stars, and the review reads of the other two listings
answered nothing, so the negative set of the competitors is empty and the pain
point analysis is not unlocked. The report says what the next level would need:
the negative reviews of the competitors, from the review list page of the
browser of the machine when the archive does not cover the product.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The report runs at the level the data you hold unlocks | the Rules of the skill | the upstream, line 28 | Progressive Analysis Levels |
| The level needs the reviews before the opportunities are built | the Rules of the skill | the collection, the ruling of 2026-12-25 | - |
| The competitor matrix is a side by side product comparison | the Rules of the skill | the upstream, line 21 | - **Competitor Matrix** — Side-by-side product comparison |
| The feature gap is the missing features list of the competitor comparison | the Rules of the skill | the upstream, line 41 | Missing features list |
| The pain points are the top complaints, ranked | the Rules of the skill | the upstream, line 42 | Top complaints ranked |
| The pain points are mined from the negative reviews | the Rules of the skill | the upstream, line 22 | - **Pain Point Mining** — Extract issues from negative reviews |
| The selling points are extracted from the positive reviews | the Rules of the skill | the upstream, line 23 | - **USP Extraction** — Identify selling points from positive reviews |
| The selling points are the key USPs of your own product | the Rules of the skill | the upstream, line 43 | Key USPs identified |
| The price position is a positioning quadrant | the Rules of the skill | the upstream, line 44 | Positioning quadrant |
| The quality signal is a quality perception score | the Rules of the skill | the upstream, line 45 | Quality perception score |
| The opportunities are the gaps in the market | the Rules of the skill | the upstream, line 24 | - **Differentiation Opportunities** — Find gaps in the market |
| The positioning strategy is a market positioning recommendation | the Rules of the skill | the upstream, line 25 | - **Positioning Strategy** — Market positioning recommendations |
| The action plan is a prioritized improvement roadmap | the Rules of the skill | the upstream, line 26 | - **Action Plan** — Prioritized improvement roadmap |
| A pain point carries the number of reviews that mention it | the Rules of the skill | the upstream, line 120 | 1. 🔴 Battery dies quickly (mentioned 45x) |
| The sample size goes next to the claim | the Rules of the skill | the collection, the live read of 2026-12-17 | - |
| A read that answered nothing is a state, never an empty answer | the Rules of the skill | the collection, the live read of 2026-12-17 | - |
| The price of a product comes from its listing or from its search row | the Rules of the skill | the collection, the live read of 2026-12-17 | - |
| The listing read and the search row can carry a different rating | the Rules of the skill | the collection, the live read of 2026-12-17 | - |
| The image count is not a structural signal | the Rules of the skill | the collection, the live read of 2026-12-17 | - |
| The archive orders its rows by helpful votes | the Rules of the skill | the collection, the live read of 2026-12-17 | - |
| Never state that a difference will sell | the Rules of the skill | the collection, the live read of 2026-12-17 | - |
| One marketplace per answer | the Rules of the skill | the collection, the live read of 2026-12-17 | - |
| The review read names its source and its vintage | the Rules of the skill | the collection, the live read of 2026-12-17 | - |
| The browser path hands you the page and you read the reviews out of the snapshot | the Rules of the skill | the collection, the live read of 2026-12-17 | - |
