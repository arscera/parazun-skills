# The competitor matrix

## Contents

- The columns
- The three gaps
- The price gap
- The review gap
- The rating gap
- A worked example

## The columns

| The column | Where it comes from | Why it is in the matrix |
| --- | --- | --- |
| The ASIN | `GET /search` | The identifier every later read needs |
| The price | `GET /product` | The number the buyer compares |
| The rating | `GET /product` | The number the buyer reads first |
| The rating count | `GET /product` | The weight of the rating |
| The Prime flag | `GET /product` | The delivery promise, and the buying reason for many |
| The best seller rank | `GET /product` | The demand signal the price and the rating made |
| The category path | `GET /product` | Whether the competitor sits in the same category |
| The sponsored flag | `GET /search` | Who pays for a place on the search page |

## The three gaps

A gap is a difference between the listing under review and the set of the
leaders. There are three, and they are not equal.

| The gap | The measure | What closes it |
| --- | --- | --- |
| The price gap | The price of the listing against the median price of the leaders | A price decision |
| The rating gap | The rating of the listing against the median rating of the leaders | The product, over time |
| The review gap | The rating count of the listing against the median rating count of the leaders | Time, and the review programme of the seller |

**THE REVIEW GAP IS THE ONE NOBODY CLOSES THIS SEASON.** A listing with 40
ratings cannot close a gap against a leader with 4,000 ratings by any action
of the listing. Say that plainly when it is true.

## The price gap

The price gap is a band, not a point.

1. Take the median price of the leaders, not the mean. One premium listing
   drags a mean up and hides the band.
2. Take the price of the listing.
3. The gap is the difference between the two, and it is a percentage of the
   median.
4. A gap under ten per cent is noise. A gap over thirty per cent is the whole
   story.

**A PRICE BELOW THE MEDIAN IS NOT A WIN ON ITS OWN.** Read the rating and the
rating count of the same row. The cheapest listing in a set with thin reviews
is usually a listing that cannot hold its price.

## The review gap

| The gap | What it means |
| --- | --- |
| Under one tenth | The listing is a real competitor |
| Between one tenth and one half | The listing is new, and the leaders hold the history |
| Over one half | The listing is a footnote in the category |

## The rating gap

A rating under 4.0 with many ratings is a product fault, and no price
strategy fixes it. A rating under 4.0 with few ratings is a launch problem,
and the listing can climb out of it.

## A worked example

The keyword is `portable blender` on Amazon US. The search page returned 214
results.

| The ASIN | The price | The rating | The ratings | The Prime flag |
| --- | --- | --- | --- | --- |
| B0AAAA1111 | 39.99 | 4.4 | 3,120 | yes |
| B0BBBB2222 | 44.99 | 4.3 | 1,840 | yes |
| B0CCCC3333 | 29.99 | 4.0 | 210 | no |
| B0DDDD4444 | 59.99 | 4.6 | 640 | yes |
| B0EEEE5555 | 34.50 | 4.1 | 85 | yes |

The median price of the leaders is 39.99 and the median rating count is 640.
The listing under review is B0ZZZZ9999 at 32.99 with 31 ratings and a rating
of 4.2.

- The price gap is 7.00, which is 17.5 per cent of the median. That is a real
  gap and a price decision can close it.
- The rating gap is 0.2 below the median of 4.3. That is noise.
- The review gap is 31 against 640. That is one twentieth of the leaders, and
  no action of the listing closes it this season.

The verdict is therefore: the price is the gap that can be closed, the rating
is fine, and the listing competes on a thin history.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The competitor set is the search result set | the Rules of the skill | the collection, the read of the search page of 2026-12-08 | - |
| Never state a sales volume, a market share or a conversion rate | the Rules of the skill | the collection, the ruling of 2026-12-08 | - |
| The review gap is the hardest gap to close | the Rules of the skill | the collection, the matrix rule of 2026-12-08 | - |
| Label every inference | the Rules of the skill | the collection, the rule of the collection of 2026-11-26 | - |
| One marketplace per answer | the Rules of the skill | the collection, the rule of the collection of 2026-11-26 | - |
| A US LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE ARCHIVE DOES NOT | the Rules of the skill | the collection, the archive rule of 2026-12-01 | - |
| THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS OUT OF THE SNAPSHOT | the Rules of the skill | the collection, the browser rule of 2026-11-29 | - |
| The sponsored flag is a placement, not a spend | the Rules of the skill | the collection, the ruling of 2026-12-08 | - |
| Assess price, quality, positioning and marketing together | the Rules of the skill | the upstream, line 139 | Analyze price, quality, positioning, and marketing together |
| Compare inside a segment and a price range | the Rules of the skill | the upstream, line 141 | Compare within specific market segments and price ranges |
| Focus on what the buyer cares about | the Rules of the skill | the upstream, line 143 | Focus on what actually matters to target buyers |
| Prioritise findings that lead to concrete improvements | the Rules of the skill | the upstream, line 145 | Prioritize findings that lead to concrete improvements |
| Refresh the analysis monthly | the Rules of the skill | the upstream, line 147 | Competition changes rapidly - update analysis monthly |
| The price is a snapshot of the read date | the Rules of the skill | the upstream, line 132 | Pricing analysis based on point-in-time snapshots |
| The review sentiment is a sample | the Rules of the skill | the upstream, line 133 | Review sentiment limited to visible sample |
| The PPC spend estimate is indirect | the Rules of the skill | the upstream, line 134 | PPC spend estimates based on indirect signals |
| The inventory needs validation over time | the Rules of the skill | the upstream, line 135 | Inventory data requires validation over time |
