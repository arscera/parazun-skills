# The rising read

## Contents

- The momentum score
- The seasonal patterns and the timing
- The market opportunity matrix
- The sustainability lists
- What the reads can and cannot show
- A worked example
- Where each rule comes from

## The momentum score

The scale is the upstream's, in its own words.

| The band | What it means |
| --- | --- |
| 9-10 | New product jumping 1000+ BSR positions in 30 days |
| 7-8 | Established product climbing 500+ positions |
| 5-6 | Steady upward trend over 60+ days |
| 3-4 | Moderate growth or seasonal recovery |
| 1-2 | Declining or stagnant BSR |

**THE SCORE IS A MOVEMENT, AND ONE READ CARRIES NONE.** The listing read
answers the best seller rank of a product on the read date. The score needs the
rank of the same product on an earlier date, which the seller keeps. With one
read the report says at the top of the category on the read date, and gives no
score. With two reads the report names both dates, both ranks and the number of
positions between them.

## The seasonal patterns and the timing

| The pattern | What it is | The timing the upstream gives |
| --- | --- | --- |
| Evergreen trends | Consistent growth over 12+ months | Sustainable opportunity with growing baseline demand |
| Seasonal spikes | Clear annual peaks (holiday, summer, back-to-school) | Launch 2-3 months before historical peak |
| Viral cycles | Sharp rise then plateau (TikTok trends, fads) | Move fast - trend may peak in 60-90 days |
| New category emergence | First-time search volume growth | The upstream names no timing for this pattern |

**THE TIMING READ STAYS ON THE WEB FETCH OF THE UPSTREAM.** No marketplace
read carries a timing signal, so the read is the Google Trends explore page the
upstream used. When the page was not fetched, the report says the timing was
not read and gives no peak timing.

## The market opportunity matrix

| The demand | The competition | The cell |
| --- | --- | --- |
| High | Low | 🟢 Golden Opportunity |
| High | High | 🟡 Requires Differentiation |
| Medium | Low | 🟡 Niche Play |
| Low | High | 🔴 Avoid |
| Medium | High | The upstream names no cell |
| Low | Low | The upstream names no cell |

**THE AXES ARE THIS SKILL'S OWN, AND THE DIRECTION IS THE UPSTREAM'S.** The
upstream names the four cells and measures neither axis. The demand side is the
rank of the product in the best sellers of the node: a product in the first ten
ranks is high demand, in the first fifty is medium, and outside the printed rows
is low. The competition side is the median rating count of the sample the search
read printed: a median under 500 is low competition, 500 to 5,000 is medium, and
over 5,000 is high. The direction is the upstream's: more demand with less
competition is the better cell.

## The sustainability lists

**Sustainable Trend Indicators**

- Solving genuine long-term problems
- Multiple use cases and demographics
- Industry/technology shift driving adoption
- Growing ecosystem of related products

**Fad Warning Signs**

- Single viral moment driving demand
- Narrow demographic appeal
- No clear functional advantage
- Copycat products flooding market

The lists are judgements over what the reads returned. The report names which of
them the reads could answer and which it could not.

## What the reads can and cannot show

- **The ranking read carries no price.** Measured 2026-12-16 on node 1055398:
  the answer carries a null price on 100 of 100 rows of the new releases and on
  100 of 100 rows of the best sellers, and the printed section reads price
  MISSING to MISSING. The price of a product comes from its listing read, or
  from the search row of its term.
- **The ranking read prints 25 rows of a 100-rank surface.** The header says
  100 ranks and the table holds the first 25. Every share is a share of the rows
  the read printed, and the report names both numbers.
- **The two ranking surfaces can share no product.** Measured: the surfaces of
  node 1055398 share one product in a hundred, and the 25 printed rows share
  none.
- **A listing can carry no price, no brand and no date first available.**
  Measured on five listings: the price answered on four, the brand on two, and
  the date first available on none. The age of a product is not read.
- **A deal row can carry no discount.** Measured: 7 of the 50 deals carried
  none.
- **The category read prints one branch as JSON.** The walk is one level of the
  tree per request, and the descendants read of the measured node timed out at
  60 seconds.
- **The written reviews are not read.** The rating count is the number of
  ratings, and a gap in the reviews is judged from the rating and the rating
  count of the leaders.

## A worked example

The read of node 1055398 on Amazon US, 2026-12-16. The node is Home & Kitchen.

| The read | What it answered |
| --- | --- |
| The category branch under the node | 18 children; the first twelve are Kitchen & Dining, Vacuums & Floor Care, Irons & Steamers, Party Supplies, Bath, Bedding, Home Décor, Furniture, Storage & Organization, Wall Décor, Cleaning Supplies and Seasonal Décor |
| The new releases of the node | 100 ranks, the first 25 printed, no price on any row |
| The best sellers of the node | 100 ranks, the first 25 printed, no price on any row |
| The overlap of the two surfaces | one product in a hundred, and none in the 25 printed rows |
| The deals of the day | 50 deals, 7 of them with no discount |
| The listing of B0HM9MSSL1 | the best seller rank 23, the price MISSING, the brand None, 4.2 from 274 ratings, the date first available MISSING |
| The listing of B0DHCTWWRG | the best seller rank 195, the price USD12.99, the brand Houoisheck, 4.1 from 5,492 ratings |
| The listing of B0HTVC2H1B | the best seller rank 247, the price USD49.97, the brand BAIYIYI, 5.0 from 3 ratings |
| The search of small appliance | 123,088 results, 16 products on the page, a sample of 10, the price band $18.31 / $29.95 / $99.94, the median rating 4.4, the median rating count 15,750 |

With one read the report gives no momentum score: it says the products are at
the top of the category on the read date. The price range of an opportunity
comes from the listing reads, and only the listings that carried a price enter
it.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The momentum score runs from 1 to 10 in five bands | the Rules of the skill | the upstream, line 83 | BSR Momentum Scoring (1-10): |
| The top band is a new product that jumped 1000 positions in 30 days | the Rules of the skill | the upstream, line 84 | 9-10: New product jumping 1000+ BSR positions in 30 days |
| An established product that climbed 500 positions scores 7 to 8 | the reference, the momentum table | the upstream, line 85 | 7-8: Established product climbing 500+ positions |
| A steady upward trend over 60 days scores 5 to 6 | the reference, the momentum table | the upstream, line 86 | 5-6: Steady upward trend over 60+ days |
| Moderate growth or a seasonal recovery scores 3 to 4 | the reference, the momentum table | the upstream, line 87 | 3-4: Moderate growth or seasonal recovery |
| A declining or stagnant rank scores 1 to 2 | the Rules of the skill | the upstream, line 88 | 1-2: Declining or stagnant BSR |
| An evergreen trend is consistent growth over 12 months | the reference, the seasonal table | the upstream, line 99 | Consistent growth over 12+ months |
| A seasonal spike is a clear annual peak | the reference, the seasonal table | the upstream, line 100 | Clear annual peaks (holiday, summer, back-to-school) |
| A viral cycle is a sharp rise and then a plateau | the reference, the seasonal table | the upstream, line 101 | Sharp rise then plateau (TikTok trends, fads) |
| A new category emergence is first-time search volume growth | the reference, the seasonal table | the upstream, line 102 | First-time search volume growth |
| A seasonal trend is launched two to three months before the historical peak | the reference, the seasonal table | the upstream, line 105 | Launch 2-3 months before historical peak |
| A viral trend may peak in 60 to 90 days | the reference, the seasonal table | the upstream, line 106 | Move fast - trend may peak in 60-90 days |
| An evergreen trend is a sustainable opportunity with a growing baseline | the reference, the seasonal table | the upstream, line 107 | Sustainable opportunity with growing baseline demand |
| High demand with low competition is the golden opportunity | the Rules of the skill | the upstream, line 119 | High Demand + Low Competition = 🟢 Golden Opportunity |
| High demand with high competition requires differentiation | the reference, the matrix | the upstream, line 120 | High Demand + High Competition = 🟡 Requires Differentiation |
| Medium demand with low competition is a niche play | the reference, the matrix | the upstream, line 121 | Medium Demand + Low Competition = 🟡 Niche Play |
| Low demand with high competition is to be avoided | the Rules of the skill | the upstream, line 122 | Low Demand + High Competition = 🔴 Avoid |
| A sustainable trend solves a genuine long-term problem | the reference, the sustainability lists | the upstream, line 130 | Solving genuine long-term problems |
| A sustainable trend has multiple use cases and demographics | the reference, the sustainability lists | the upstream, line 131 | Multiple use cases and demographics |
| A sustainable trend rides an industry or technology shift | the reference, the sustainability lists | the upstream, line 132 | Industry/technology shift driving adoption |
| A sustainable trend has a growing ecosystem of related products | the reference, the sustainability lists | the upstream, line 133 | Growing ecosystem of related products |
| A fad is a single viral moment driving demand | the reference, the sustainability lists | the upstream, line 136 | Single viral moment driving demand |
| A fad has a narrow demographic appeal | the reference, the sustainability lists | the upstream, line 137 | Narrow demographic appeal |
| A fad has no clear functional advantage | the reference, the sustainability lists | the upstream, line 138 | No clear functional advantage |
| A fad is copycat products flooding the market | the reference, the sustainability lists | the upstream, line 139 | Copycat products flooding market |
| The report gives the top five trending opportunities | the Rules of the skill | the upstream, line 145 | Top 5 Trending Opportunities |
| Every opportunity carries the momentum score, the trend type, the market status, the price range, the peak timing, the key features and the entry strategy | the Rules of the skill | the upstream, line 150 | **Momentum Score**: X/10 (BSR acceleration rate) |
| The market analysis carries the opportunity size, the competition density, the barrier to entry and the investment required | the reference, the output blocks | the upstream, line 159 | **Total Opportunity Size**: [Search volume/market size estimate] |
| The action timeline carries the immediate actions and the 30, 60 and 90 day milestones | the reference, the output blocks | the upstream, line 166 | **30 days**: [Product development milestones] |
| The quick alerts carry the rising fast, the steady growth and the viral moment buckets | the reference, the output blocks | the upstream, line 174 | Rising Fast (Act in 30 days) |
| The best seller rank numbers may be outdated | the reference, the limits | the upstream, line 228 | BSR numbers may be outdated |
| The competition analysis is limited to the search results | the reference, the limits | the upstream, line 229 | Competition analysis limited to search results |
| The method carries no sales volume estimate and no inventory insight | the Rules of the skill | the upstream, line 230 | No sales volume estimates |
| The analysis is refreshed monthly | the Rules of the skill | the upstream, line 235 | Run monthly |
| A trend is validated across multiple search queries | the reference, the cadence | the upstream, line 236 | Validate trends across multiple search queries |
| The lead time of a product is factored in | the reference, the cadence | the upstream, line 237 | Factor product development and shipping time |
| The analysis tracks beyond Amazon | the reference, the cadence | the upstream, line 238 | Include Google Trends, social media signals |
| The timing of a prediction is documented | the reference, the cadence | the upstream, line 239 | Save successful trend predictions to improve pattern recognition |
| The trend indicators are publicly available | the reference, the limits | the upstream, line 243 | Relies on publicly available trend indicators |
| The skill cannot predict a black swan event or a viral moment | the reference, the limits | the upstream, line 244 | Cannot predict black swan events or viral moments |
| The best seller rank may not reflect true sales velocity | the reference, the limits | the upstream, line 245 | BSR data may not reflect true sales velocity |
| A seasonal pattern may shift with external factors | the reference, the limits | the upstream, line 246 | Seasonal patterns may shift due to external factors |
| The competition analysis is limited to visible market signals | the reference, the limits | the upstream, line 247 | Competition analysis limited to visible market signals |
| The skill runs on twelve marketplaces | the Rules of the skill | the upstream, line 25 | US, UK, DE, FR, IT, ES, JP, CA, AU, IN, MX, BR |
| The read is a snapshot, not a trend | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| The momentum score needs the ranks of two dates | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| The ranking read carries no price | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| The overlap is computed over the rows the read printed | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| A read that answers nothing is a state, never an empty answer | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| The category signal, the movement and the social signal stay on the web search | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| The seasonal timing stays on the web fetch of the upstream | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| The written reviews are not read | the Rules of the skill | the collection, the live read of 2026-12-16 | - |
| The demand side of the matrix is the rank in the best sellers of the node | the reference, the matrix | the collection, the live read of 2026-12-16 | - |
| The competition side of the matrix is the median rating count of the sample | the reference, the matrix | the collection, the live read of 2026-12-16 | - |
| The price of a product comes from its listing read or from the search row of its term | the reference, what the reads show | the collection, the live read of 2026-12-16 | - |
| The sample is part of the claim | the reference, what the reads show | the collection, the live read of 2026-12-16 | - |
