# The rank to units reference

## Contents

- The base table of Amazon US
- The category multipliers
- The marketplace factors
- How the arithmetic runs
- The worked example of the upstream
- The limits
- Where each rule comes from

## The base table of Amazon US

The upstream publishes one base table. It is the baseline of Amazon US, with
Home and Kitchen as the reference category.

| BSR range | Estimated monthly sales |
| --- | --- |
| 1-100 | 3,000 - 10,000+ |
| 100-500 | 1,000 - 3,000 |
| 500-2,000 | 300 - 1,000 |
| 2,000-10,000 | 100 - 300 |
| 10,000-50,000 | 30 - 100 |
| 50,000-100,000 | 10 - 30 |
| 100,000+ | < 10 |

## The category multipliers

| Category | Multiplier |
| --- | --- |
| Electronics | 1.2x |
| Home & Kitchen | 1.0x |
| Toys | 1.1x |
| Sports & Outdoors | 0.9x |
| Clothing | 0.8x |
| Books | 0.7x |

**A CATEGORY THE TABLE DOES NOT CARRY HAS NO MULTIPLIER.** Give the base band
unadjusted, name the category, and say that no category multiplier was applied.
Never interpolate a multiplier.

## The marketplace factors

| Marketplace | Factor |
| --- | --- |
| US | 1.0x |
| JP | 0.6x |
| DE | 0.5x |
| UK | 0.4x |
| CA | 0.3x |
| Others | 0.2x |

The twelve marketplaces the estimate runs on are the United States, the United
Kingdom, Germany, France, Italy, Spain, Japan, Canada, Australia, India, Mexico
and Brazil. The seven the table does not name carry the factor of Others.

## How the arithmetic runs

1. The rank goes into the base table, and the row gives the base sales as a range.
2. Both ends of the range are multiplied by the category multiplier.
3. Both ends are multiplied by the marketplace factor.
4. The result is the monthly units.
5. The daily units are the monthly units over 30 days, as the worked example of
   the upstream does.
6. The monthly revenue is the monthly units times the price the read carried.

**THE BAND IS THE ANSWER.** The upstream's own example states a point inside
the band, and it states no rule that picks the point. Give the band the table
gives, and name a point only when the reader asks for one.

## The worked example of the upstream

Mode A, with a rank of 1,500 in Home and Kitchen on Amazon US at $24.99.

The base table puts 1,500 in the row 500-2,000, which is 300 to 1,000 units a
month. Home and Kitchen carries a multiplier of 1.0x and the United States
carries a factor of 1.0x, so the band stays 300 to 1,000 units a month, which
is 10 to 33 units a day.

The upstream's example states about 450 units, about $11,246 of revenue and
about 15 units a day. 450 times 24.99 is 11,245.50, so the revenue of the
example is its units times its price.

## The limits

- **The estimate is the shape of a published relation, not a measurement of this
  product.** A seller with the live sales data knows more.
- **The estimate cannot settle the historical rank, the real sales or the
  conversion.** The upstream says so in its own words.
- **A rank is a rank of the read date.** Say the date.
- **A listing can carry no rank and no price.** That is a state: say the value
  was not read, and never read an empty value as a product with no rank.
- **The count beside the rating is the rating count.** It is not the count of
  written reviews.
- **The category share is not in the read.** The upstream's Mode B block prints
  a percentile of the category, and no read of the upstream carries the size of
  a category, so this skill states no category percentile and says what it would
  need.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The three modes are offered when the input is incomplete | the Rules of the skill | the upstream, line 36 | If the user's intent is unclear or information is missing, guide them with all options and required inputs upfront |
| Mode A needs the rank, the marketplace, the price and the category | the Rules of the skill | the upstream, line 21 | BSR + Marketplace + Price + Category |
| The base sales come from the reference table of the marketplace | the Rules of the skill | the upstream, line 91 | Use BSR-to-sales reference table for the marketplace |
| The category multiplier is applied to the base sales | the Rules of the skill | the upstream, line 92 | Adjust based on category (Electronics 1.2x, Clothing 0.8x, etc.) |
| The monthly units are the base sales times the category multiplier | the Rules of the skill | the upstream, line 93 | Base sales × category multiplier |
| The monthly revenue is the monthly units times the price | the Rules of the skill | the upstream, line 94 | Monthly units × price |
| The answer carries the monthly units, the daily units and the monthly revenue | the Rules of the skill | the upstream, line 95 | Monthly units, daily units, monthly revenue |
| The estimate is an estimate | the Rules of the skill | the upstream, line 115 | Estimate based on BSR-to-sales conversion formula for the selected category and marketplace. |
| The estimate runs on twelve marketplaces | the Rules of the skill | the upstream, line 32 | US, UK, DE, FR, IT, ES, JP, CA, AU, IN, MX, BR |
| Mode C reads the top products of the keyword | the Rules of the skill | the upstream, line 203 | Fetch top 10-20 product pages |
| Mode C's answer carries the market size, the top sellers, the concentration and the price distribution | the Rules of the skill | the upstream, line 23 | Total market sales, top sellers, price distribution |
| The estimate cannot settle the historical rank, the real sales or the conversion | the Rules of the skill | the upstream, line 347 | It cannot access historical BSR data, actual seller sales figures, or PPC conversion metrics. |
| The rating count is not the count of written reviews | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| A read that fails is a state, never an empty answer | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| A sponsored row is a paid placement, not a leader | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| The sample is part of the claim | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| The count Amazon reports is the real total when the page carries it, and the count Amazon displays otherwise | the Rules of the skill | the collection, the live read of 2026-12-16, and the count note of the command line | - |
