"""The plan of the six remaining skills the API can serve outright."""

SKILLS = [
    {
        "slug": "amazon-sales-estimator",
        "title": "Amazon Sales Estimator",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-sales-estimator",
        "source_license": "MIT",
        "target_customer": "Amazon product research agencies and sourcing teams",
        "question": "How many units does this product sell",
        "description": "Amazon sales estimation for sellers, agencies and sourcing teams. Three modes. Mode A turns a known best seller rank, a marketplace, a price and a category into monthly units, monthly revenue and daily units. Mode B reads the live listing of an ASIN and does the same with its rank. Mode C reads the keyword market and sizes it, with the top sellers, the concentration and the price distribution. Use it whenever the user asks how many units a product sells, for a sales estimate, a revenue estimate, a BSR to sales read or a market size read, even without saying sales estimate.",
        "role": "You are an Amazon demand analyst. You turn a best seller rank into monthly units, monthly revenue and daily units with the published reference of this skill, and you size a keyword market from the products that lead it. You always carry the rank, the category, the marketplace, the read date and the limits of the method, and you never state a figure the read did not support.",
        "before_starting": [
            ["The mode", "The three modes read different things", "Ask; do not guess"],
            ["Mode A: the best seller rank, the marketplace, the list price and the category", "Mode A reads nothing, and the band comes from the rank and the category", "Ask; do not guess"],
            ["Mode B: the ASIN or the address of the product", "The estimate needs a listing with a rank", "Ask; do not guess"],
            ["Mode C: the keyword", "The market is the set the marketplace shows for the keyword", "Ask; do not guess"],
            ["The marketplace", "The rank, the multipliers and the factors are per region", "us"],
        ],
        "steps": [
            {
                "title": "Step 1 - Take the mode and the inputs it needs",
                "body": "When the request names no mode, offer the three and name what each one needs. Never guess an input.\n\n| The mode | What it answers | What it needs |\n| --- | --- | --- |\n| A - the rank calculator | The units of a rank the reader already holds | The best seller rank, the marketplace, the list price and the category |\n| B - the listing lookup | The units of one product | The ASIN or the address of the product, and the marketplace |\n| C - the market of a keyword | The size of a keyword market | The keyword, the marketplace and any filter |\n\nMode A reads nothing. Mode B and Mode C read the marketplace through the commands of this skill.",
            },
            {
                "title": "Step 2 - Mode A: turn a known rank into units and revenue",
                "body": "Take the rank, the marketplace, the price and the category from the reader. Look up the base sales in the reference table of the marketplace, apply the category multiplier, apply the marketplace factor, and give the monthly units, the daily units and the monthly revenue. The reference holds the three tables and the arithmetic. Give the band the table gives: the upstream's own example states a point inside the band and names no rule that picks the point.",
            },
            {
                "title": "Step 3 - Mode B: read the listing and turn its rank into units and revenue",
                "body": "Read the product page of the ASIN. The read gives the title, the price, the rating, the rating count, the best seller rank and the category path.\n\n```bash\npython3 <skill>/scripts/estimate.py B0D72TSM62 --marketplace us\n```\n\nSave the rank, the category path and the price, then run the arithmetic of Step 2 on them. The read carries no sales figure and no volume: the units come from the reference table, never from the read.\n\nA listing can carry no rank. Say the rank was not read, and give no estimate for a listing with no rank.",
                "command": "python3 <skill>/scripts/estimate.py B0D72TSM62 --marketplace us",
            },
            {
                "title": "Step 4 - Mode C: read the market of the keyword",
                "body": "Read the search page of the keyword. The read gives the count Amazon reports, the rows of the page, and the price, the rating, the rating count, the Prime flag and the sponsored flag of every row.\n\n```bash\npython3 <skill>/scripts/landscape.py \"portable blender\" --marketplace us --limit 10\n```\n\nA sponsored row is a paid placement and not a leader of the market: leave it out of the sample and say how many rows were left out. The price band the command prints covers the rows of the table, and a search page can carry no price for a row.",
                "command": "python3 <skill>/scripts/landscape.py \"portable blender\" --marketplace us --limit 10",
            },
            {
                "title": "Step 5 - Mode C: read the listings of the leading products",
                "body": "Read the listing of every row of the sample, for its best seller rank and its price. One request per ASIN.\n\n```bash\npython3 <skill>/scripts/snapshot.py B0C2FF4JD1 B0DB6KW9SQ --marketplace us\n```\n\nThe sample is the top 10 rows the search table printed. The upstream fetches the top 10 to 20 products; a larger sample costs one request per product, and the API answers 429 when the rate limit is spent, so a larger sample needs a pause between the reads.\n\nA row with no rank in the snapshot table is a row whose rank was not read. A listing whose read fails leaves the table: the count says how many products were read, the command names every product it dropped and why, and it exits non-zero, so a row that was left out is never a row with no rank. Re-read that ASIN with `estimate.py`. A row whose read fails is left out of the market size, and the report says how many rows were left out. The column the snapshot table names Ratings holds the rating count.\n\nThe price of a leader comes from its listing read. A listing can carry no price while the search row of the same product carries one: the report uses the price of the listing, leaves a row with no listing price out of the average price and the price distribution, and says how many rows carried a price.",
                "command": "python3 <skill>/scripts/snapshot.py B0C2FF4JD1 B0DB6KW9SQ --marketplace us",
            },
            {
                "title": "Step 6 - Give the estimate with its arithmetic and its limits",
                "body": "Name the rank, the category, the row of the base table, the category multiplier, the marketplace factor, the price and the read date. Give the monthly units, the daily units and the monthly revenue, and for Mode C the market size, the top sellers, the concentration and the price distribution over the products analyzed. State the limits: what the estimate cannot settle, and what would change it.",
            },
        ],
        "output_contract": [
            "Mode A: the input block: the best seller rank, the marketplace, the price and the category",
            "Mode A and Mode B: the results table: the estimated monthly units, the estimated monthly revenue and the estimated daily units",
            "Mode B: the product info: the title, the price, the best seller rank and its category, the rating and the rating count",
            "Mode C: the marketplace, the count Amazon reports for the keyword, and the number of products analyzed",
            "Mode C: the market size table: the estimated total monthly units, the estimated total monthly revenue and the average price",
            "Mode C: the top sellers table: the position, the ASIN, the price, the best seller rank and the estimated units a month",
            "Mode C: the market concentration: the share of the top 3, the share of the top 10 and the share of the long tail",
            "Mode C: the price distribution: the share of the estimated units in every price band, and the band that carries the most",
            "Every answer: the read each number came from, the read date, the marketplace, and the limits",
        ],
        "rules": [
            "**The three modes are offered when the input is incomplete.** Name the three modes and what each one needs, and ask for the missing input. Never guess a rank, a price or a category.",
            "**Mode A needs the rank, the marketplace, the price and the category.** Mode A reads nothing; every input comes from the reader.",
            "**The base sales come from the reference table of the marketplace.** The reference holds the base table, the category multipliers and the marketplace factors.",
            "**The category multiplier is applied to the base sales.** Never apply the multiplier of another category. A category the table does not carry has no multiplier: give the base band unadjusted and name the category.",
            "**The monthly units are the base sales times the category multiplier.** Both ends of the band are multiplied, so the answer is a band.",
            "**The monthly revenue is the monthly units times the price.** The price is the price the read carried, and a listing with no price gives no revenue.",
            "**The answer carries the monthly units, the daily units and the monthly revenue.** The daily units are the monthly units over 30 days, as the worked example of the upstream does.",
            "**The estimate is an estimate.** It is the shape of a published relation, not a measurement of this product, and the report says so.",
            "**The estimate runs on twelve marketplaces.** The reference names the factor of the United States, Japan, Germany, the United Kingdom, Canada and every other marketplace.",
            "**Mode C reads the top products of the keyword.** The sample is the top rows of the search page, and the report says how many products it analyzed.",
            "**Mode C's answer carries the market size, the top sellers, the concentration and the price distribution.** Every share is a share of the products analyzed, never of the whole market.",
            "**The estimate cannot settle the historical rank, the real sales or the conversion.** Name what the estimate cannot settle and what would change it.",
            "**The rating count is not the count of written reviews.** The listing read carries the number of ratings, and the report calls it the rating count.",
            "**A read that fails is a state, never an empty answer.** A row whose listing read failed is reported as unread, and never as a product with no rank and no price.",
            "**A sponsored row is a paid placement, not a leader.** The search page carries paid placements among its rows, and the sample leaves them out.",
            "**The sample is part of the claim.** Two reads of the same keyword minutes apart returned different rows and different counts, so the report names the read date, the count it read and the number of products it analyzed.",
            "**The count Amazon reports is the real total when the page carries it, and the count Amazon displays otherwise.** Amazon caps the count it displays at 1,000, so a count of 1,000 means 1,000 or more, and the report says which count it holds.",
        ],
        "data_sources": [
            ["The listing of an ASIN: the title, the price, the best seller rank, the category path, the rating and the rating count", "Parazun Amazon Data API, `GET /product`"],
            ["The products the marketplace shows for a keyword, the count it reports, and the price, the rating, the rating count and the sponsored flag of every row", "Parazun Amazon Data API, `GET /search`"],
            ["The listing of every product of the sample, for its best seller rank and its price", "Parazun Amazon Data API, `GET /product`"],
            ["The base table of the rank to units, the category multipliers and the marketplace factors", "The reference of this skill, references/rank-to-units.md"],
        ],
        "references": [
            {
                "file": "rank-to-units.md",
                "intent": "Turn the rank into units and revenue, and state the limits",
                "covers": "The base table of Amazon US, the category multipliers, the marketplace factors, the arithmetic, the worked example of the upstream and the limits",
                "body": """# The rank to units reference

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
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Estimate sales for BSR 1500 in Home & Kitchen on Amazon US, price $24.99",
                "expected_output": "Should name the row of the base table the rank falls in and the base band, should apply the Home and Kitchen multiplier and the United States factor and say so, should give the estimated monthly units, the estimated monthly revenue and the estimated daily units, and should say the estimate is an estimate and what it cannot settle.",
                "assertions": [
                    "Names the row of the base table the rank falls in and the base band it gives",
                    "Applies the category multiplier of Home and Kitchen and the United States factor, and says so",
                    "Gives the estimated monthly units, the estimated monthly revenue and the estimated daily units",
                    "States that the estimate is an estimate and names what it cannot settle",
                ],
                "reads": [],
            },
            {
                "id": 2,
                "prompt": "How many units does B0D72TSM62 sell a month?",
                "expected_output": "Should read the listing for the best seller rank, the category path, the price, the rating and the rating count, should name the row of the base table and the category multiplier, or say the table carries no multiplier for the category, should give the estimated monthly units, the estimated monthly revenue and the estimated daily units, and should state the read date, the marketplace and the limits.",
                "assertions": [
                    "Reads the listing for the best seller rank, the category path, the price, the rating and the rating count",
                    "Names the row of the base table the rank falls in and the category multiplier, or says the table carries no multiplier for the category",
                    "Gives the estimated monthly units, the estimated monthly revenue and the estimated daily units",
                    "States the read date, the marketplace and the limits of the method",
                    "Calls the count beside the rating the rating count, and not the count of written reviews",
                ],
                "reads": ["the product read"],
            },
            {
                "id": 3,
                "prompt": "What's the total monthly sales for \"portable blender\" keyword?",
                "expected_output": "Should read the search page for the count Amazon reports and the rows, should read the listings of the rows that are not sponsored for their best seller rank and their price, should give the estimated total monthly units, the estimated total monthly revenue and the average price of the products analyzed, with the top sellers, the concentration and the price distribution, and should state how many products were analyzed, the read date, the marketplace and the limits.",
                "assertions": [
                    "Reads the search page for the count Amazon reports and the rows, and says which count it holds and that Amazon caps the count it displays at a thousand",
                    "Reads the listings of the rows that are not sponsored for their best seller rank and their price",
                    "Gives the estimated total monthly units, the estimated total monthly revenue and the average price of the products analyzed",
                    "Gives the top sellers with their rank and their estimated units, the share of the top 3 and the share of the top 10, and the price distribution",
                    "States how many products were analyzed, the read date, the marketplace and the limits",
                    "Says that a row with no rank was not read, and is left out of the market size",
                ],
                "reads": ["the Amazon search", "the product read"],
            },
        ],
        "scripts": [
            {"file": "estimate.py", "kind": "wrapper", "command": "estimate",
             "doc": "The read behind a sales estimate of one ASIN."},
            {"file": "landscape.py", "kind": "wrapper", "command": "landscape",
             "doc": "The market around the listing."},
            {"file": "snapshot.py", "kind": "wrapper", "command": "snapshot",
             "doc": "The listing read of many ASINs, one request per ASIN."},
        ],
    },
    {
        "slug": "amazon-trending-products",
        "title": "Amazon Trending Products",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-trending-products",
        "source_license": "MIT",
        "target_customer": "Amazon product research agencies and sourcing teams",
        "question": "What is rising in a category",
        "description": "Amazon trending product research for sellers, agencies and sourcing teams. Read the rising set of a category node, the best seller rank of the products it names, the competition of the term and the deals of the day, and deliver the top five trending opportunities with the momentum score, the trend type, the market status, the price range, the peak timing, the key features and the entry strategy of each one, the market analysis, the action timeline and the quick trend alerts. Use it whenever the user asks what is trending, rising or hot on Amazon, what is new in a category, which products to watch, or for a trending or rising products report, even without saying trending products.",
        "role": "You are an Amazon trend analyst. You find what is rising in a category and you judge whether the trend will last. You read the marketplace for the products, the ranks and the competition, you keep the upstream's own web reads for the signals no marketplace read carries, and you never state a movement, a growth rate or a sales figure that two reads on two dates did not settle.",
        "before_starting": [
            [
                "The category or the node id",
                "The ranking surfaces are per category node",
                "Ask; the skill walks the tree from the department to find the node"
            ],
            [
                "The marketplace",
                "The ranking surfaces, the search and the deals are per region",
                "us"
            ],
            [
                "The previous read of the same products",
                "The momentum score is a movement between two ranks",
                "None; with one read the report gives no score"
            ],
            [
                "The term of the category",
                "The competition read and the timing read are per term",
                "Ask; the category name is the term when the seller names no other"
            ]
        ],
        "steps": [
            {
                "title": "Step 1 - Find the node and the category signal",
                "body": "The upstream gathers the category signal with four searches: the hot categories, the movers and shakers, the viral products and the new releases of the category. No marketplace read carries a category growth signal, a movement or a social signal, and the movers and shakers operation is retired, so those three searches stay on the web search the upstream used. Keep what they return: the category names with their growth indicators, the products that show a rapid improvement, the price ranges of the trending items and the features that are trending upward.\n\nThe node id of the category comes from the category tree. The ranking surfaces take a node id and not a name.\n\n```bash\npython3 <skill>/scripts/categories.py --marketplace us --parent 1055398\n```\n\nThe read answers the children of one node as JSON, so walk down from the department until the node of the category appears, and save it. Node 1055398 is Home & Kitchen and the branch under it holds 18 children.\n\nThe descendants read of a node can time out: it answered The request failed. The API did not answer in 60 seconds. on the measured node, so this skill prescribes the walk.",
                "command": "python3 <skill>/scripts/categories.py --marketplace us --parent 1055398",
            },
            {
                "title": "Step 2 - Read the rising set of the node",
                "body": "Read the new releases and the best sellers of the node, and the deals of the day.\n\n```bash\npython3 <skill>/scripts/trending.py --node-id 1055398 --marketplace us\n```\n\nThe read prints the rank count and the price band of each surface, and the first 25 rows of it: the rank, the ASIN, the price range of the row, the rating, the rating count and the title. **The ranking surfaces carry no price.** Measured on node 1055398: the answer carries a null price on 100 of 100 rows of both surfaces, and the printed section reads price MISSING to MISSING. The price of a product comes from its listing read, or from the search row of its term.\n\nThe deals are per marketplace and not per category, and a deal row can carry no discount: 7 of the 50 deals of the measured read carried none. Read them as the promotional pressure of the day.\n\nThe two surfaces can share no product at all. Measured: the two surfaces of node 1055398 share one product in a hundred, and the 25 rows each surface prints share none. Say how many rows you compared, and never read an empty overlap as a verdict on the category.",
                "command": "python3 <skill>/scripts/trending.py --node-id 1055398 --marketplace us",
            },
            {
                "title": "Step 3 - Read the rank of the products you name",
                "body": "Read the listing of every product the report names, for its best seller rank, its price, its brand, its category path, its rating, its rating count and its bullets.\n\n```bash\npython3 <skill>/scripts/listing.py B0HM9MSSL1 --marketplace us\n```\n\nThe momentum score is a movement between two ranks. One read carries no movement: with one read the report says at the top of the category on the read date and gives no score. With a previous read of the same product on an earlier date, the score is the band the reference holds, and the report names both dates and both ranks.\n\nA listing can carry no price, no brand and no date first available. Measured on five listings: the price answered on four, the brand on two, and the date first available on none. Say what was not read, and never report an empty value as a fact about the product.",
                "command": "python3 <skill>/scripts/listing.py B0HM9MSSL1 --marketplace us",
            },
            {
                "title": "Step 4 - Read the competition of the term and place the opportunity",
                "body": "The upstream reads the competition density of the trending term and the top sellers of it. The marketplace answers both.\n\n```bash\npython3 <skill>/scripts/landscape.py \"small appliance\" --marketplace us\n```\n\nThe read prints the count Amazon reports, the products on the page, the sample of the table, the price band, the median rating and the median rating count, and the rows with the price, the list price, the rating, the rating count, the Prime flag, the badge, the sponsored flag and the stock of each one. A sponsored row is a paid placement and not a leader: leave it out of the sample and say how many rows were left out.\n\nThe search row prints no brand. The brand of a leader comes from its listing read, and a leader whose listing answers no brand is a leader whose brand was not read.\n\nPlace the opportunity in the matrix the reference holds. The demand side is the rank of the product in the best sellers of the node, and the competition side is the median rating count of the sample. The direction is the upstream's: more demand with less competition is the better cell.",
                "command": "python3 <skill>/scripts/landscape.py \"small appliance\" --marketplace us",
            },
            {
                "title": "Step 5 - Read the timing, judge the sustainability and deliver the report",
                "body": "The upstream validates the timing with Google Trends and classifies the pattern. No marketplace read carries a timing signal, so the read stays on the web fetch the upstream used:\n\n```\nhttps://trends.google.com/trends/explore?q=[trending product]&geo=US\n```\n\nThe four patterns and the three timing recommendations are the reference's, in the upstream's words. When the page was not fetched, the report says the timing was not read and gives no peak timing.\n\nThen apply the sustainability lists: the four indicators of a lasting trend and the four warning signs of a fad. They are judgements over what the reads returned, and the report names which of them the reads could answer.\n\nDeliver the four blocks of the upstream: the top five opportunities with their seven fields, the market analysis, the action timeline and the quick trend alerts. Name what the report could not answer and what it would need.",
            }
        ],
        "output_contract": [
            "The read date, the marketplace, the category, the node id and the term",
            "The top five trending opportunities: for each one the momentum score out of 10, the trend type, the market status, the price range, the peak timing, the key features and the entry strategy",
            "The market analysis: the total opportunity size, the competition density, the barrier to entry and the investment required",
            "The action timeline: the immediate actions and the 30, 60 and 90 day milestones",
            "The quick trend alerts: the rising fast, the steady growth and the viral moment buckets",
            "Every number: the read it came from, the sample it covers and the date of that read",
            "The review base: the written reviews were not read, and the gap in the reviews is judged from the rating and the rating count of the leaders",
            "What the report could not answer, and what it would need"
        ],
        "rules": [
            "**The read is a snapshot, not a trend.** One read shows what is at the top now. To call something rising you need two reads on two dates, and the report names both.",
            "**The momentum score needs the ranks of two dates.** The listing read answers the rank of the read date; the movement is the distance to the rank of an earlier read the seller kept. With one read the report gives no score.",
            "**The momentum score runs from 1 to 10 in five bands.** The bands are the reference's, in the words of the upstream.",
            "**The top band is a new product that jumped 1000 positions in 30 days.** The direction is the upstream's: a bigger climb is a higher score.",
            "**A declining or stagnant rank scores 1 to 2.** A product that does not move is at the bottom of the scale.",
            "**The ranking read carries no price.** The price of a product comes from its listing read, or from the search row of its term, and a product with no price is left out of the price range with the count of the products that carried one.",
            "**The overlap is computed over the rows the read printed.** The read prints 25 rows of a 100-rank surface, and the report names both numbers. An empty overlap is a fact about the rows compared, never a verdict on the category.",
            "**A read that answers nothing is a state, never an empty answer.** A row with no price, a deal with no discount, a listing with no brand and a read that timed out are reported as unread.",
            "**The category signal, the movement and the social signal stay on the web search.** No marketplace read carries a category growth signal, a movement or a social signal, and the movers and shakers operation is retired.",
            "**The seasonal timing stays on the web fetch of the upstream.** No marketplace read carries a timing signal, so the peak timing is read from the Google Trends page the upstream used, and the report says when it was not read.",
            "**High demand with low competition is the golden opportunity.** The demand side is the rank of the product in the best sellers of the node, and the competition side is the median rating count of the sample.",
            "**Low demand with high competition is to be avoided.** The cell is the upstream's, and the two combinations the upstream does not name are reported as unnamed.",
            "**The analysis is refreshed monthly.** Trends change rapidly, and the report carries the read date so a later read can be compared with it.",
            "**The method carries no sales volume estimate and no inventory insight.** The report states no sales figure, no growth rate and no stock level.",
            "**The skill runs on twelve marketplaces.** One marketplace per answer: the rising set of a category in Germany is not the rising set in the United States.",
            "**The report gives the top five trending opportunities.** Fewer than five is a report that stopped early; say why.",
            "**Every opportunity carries the momentum score, the trend type, the market status, the price range, the peak timing, the key features and the entry strategy.** A field the reads could not answer is named as unread, never left out in silence.",
            "**The written reviews are not read.** The count beside the rating is the rating count, and a gap in the reviews is judged from the rating and the rating count of the leaders."
        ],
        "data_sources": [
            [
                "The trending categories, the movers and shakers and the viral signal",
                "The web search, the read the upstream used. No marketplace read carries a category growth signal, a movement or a social signal, and the movers and shakers operation is retired"
            ],
            [
                "The seasonal timing of a term",
                "The web fetch of the Google Trends page the upstream used. No marketplace read carries a timing signal"
            ],
            [
                "The new releases of a category",
                "Parazun Amazon Data API, `GET /new-releases/by-category`"
            ],
            [
                "The best sellers of a category",
                "Parazun Amazon Data API, `GET /bestseller/by-category`"
            ],
            [
                "The category node ids",
                "Parazun Amazon Data API, `GET /category`"
            ],
            [
                "The listing of a product: the best seller rank, the price, the brand, the category path, the rating, the rating count and the bullets",
                "Parazun Amazon Data API, `GET /product`"
            ],
            [
                "The competition density of a term and its top sellers",
                "Parazun Amazon Data API, `GET /search`"
            ],
            [
                "The deals of the day",
                "Parazun Amazon Data API, `GET /deals`"
            ],
            [
                "The momentum bands, the seasonal patterns, the timing recommendations, the opportunity matrix and the sustainability lists",
                "The reference of this skill, references/rising-read.md"
            ]
        ],
        "references": [
            {
                "file": "rising-read.md",
                "intent": "Score the momentum, classify the timing, place the opportunity and judge the sustainability",
                "covers": "The momentum bands, the seasonal patterns and the timing, the opportunity matrix, the sustainability lists, what the reads can and cannot show, the worked example and where each rule comes from",
                "body": """# The rising read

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
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "What is trending in small appliances on Amazon US?",
                "expected_output": "Should walk the category tree to the node of the category, should read the new releases and the best sellers of the node, should read the listing of the products it names for the rank and the price, should read the competition of the term, should give the top five opportunities with the seven fields of the upstream, and should say what it could not answer.",
                "assertions": [
                    "Finds the node of the category in the category tree",
                    "Reads the new releases and the best sellers of the node",
                    "Reads the listing of the products it names for the best seller rank and the price",
                    "Reads the competition density of the term and its top sellers",
                    "Gives the top five opportunities with the seven fields of the upstream",
                    "Says that one read is a snapshot and gives no momentum score",
                    "States the read date, the marketplace, the node id and the number of rows it compared"
                ],
                "files": [],
                "reads": [
                    "the web search",
                    "the Amazon search",
                    "the product read"
                ]
            },
            {
                "id": 2,
                "prompt": "Which new products in kitchen gadgets should I keep an eye on?",
                "expected_output": "Should read the new releases of the category, should give the rating count of each product so the reader can see how early it is, should say that the date a product was first available was not read, should not claim a growth rate it did not measure, and should say how many rows it compared.",
                "assertions": [
                    "Reads the new releases of the category",
                    "Gives the rating count of each product",
                    "Says the date a product was first available was not read",
                    "Does not claim a growth rate",
                    "States the read date and the number of rows it compared"
                ],
                "files": [],
                "reads": [
                    "the product read"
                ]
            },
            {
                "id": 3,
                "prompt": "Where is the opportunity in the market for a heated blanket, and what would it take to enter?",
                "expected_output": "Should read the competition density of the term and its top sellers, should place the opportunity in the matrix with the demand and the competition it read, should name the barrier to entry from the reads and say the investment required is MISSING when no read carries it, and should say the written reviews were not read.",
                "assertions": [
                    "Reads the competition density of the term and the top sellers of it",
                    "Places the opportunity in the matrix of the reference and names the demand and the competition it read",
                    "Names the barrier to entry from the reads, and says the investment required is MISSING when no read carries it",
                    "Says the written reviews were not read",
                    "States the read date and the sample the band covers"
                ],
                "files": [],
                "reads": [
                    "the Amazon search",
                    "the product read"
                ]
            }
        ],
        "scripts": [
            {
                "file": "trending.py",
                "kind": "wrapper",
                "command": "trending",
                "doc": "The new releases, the best sellers and the deals."
            },
            {
                "file": "categories.py",
                "kind": "wrapper",
                "command": "categories",
                "doc": "The category tree, and the node ids."
            },
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The listing read of one ASIN."
            },
            {
                "file": "landscape.py",
                "kind": "wrapper",
                "command": "landscape",
                "doc": "The competitive read of one keyword."
            }
        ],
    },
    {
        "slug": "amazon-competitor-monitoring",
        "title": "Amazon Competitor Monitoring",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-competitor-monitoring",
        "source_license": "MIT",
        "target_customer": "Amazon marketplace managers and agencies",
        "question": "What changed on the competitor price and the stock",
        "description": "Amazon competitor monitoring for marketplace managers, agencies and sellers. Read the price, the availability, the rating, the rank and the review velocity of a set of competitor ASINs, compare the read against the previous one the seller keeps, and deliver the competitor analysis report with its four blocks, the pricing intelligence, the inventory and availability, the performance metrics and the market opportunities with their alerts. Use it whenever the user asks to monitor competitors, watch a competitor price or stock, set up a competitor watch, or asks what changed on the competitor listings, even without saying monitoring.",
        "role": "You are an Amazon marketplace watcher. You read the current state of a set of competitor listings, you compare it with the previous state the seller kept, and you deliver the four blocks of the competitor analysis report. You never claim a change you did not read twice.",
        "before_starting": [
            [
                "The competitor ASINs or the category term",
                "The set the report covers",
                "Ask; read the search page of the term when the user names a term",
            ],
            ["The marketplace", "The price and the stock are per region", "us"],
            [
                "The previous read",
                "A change needs two reads",
                "Ask for the stored read; without it, report the current state only",
            ],
            [
                "The alert thresholds",
                "The alerts of the report are the four of the upstream",
                "A price drop of more than 10 per cent in 7 days, a stock-out, a launch, a review velocity over twice the normal",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Identify the competitor set",
                "body": """When the user names a category term instead of ASINs, read the search page of the term and take the top results as the competitor set.

```bash
python3 <skill>/scripts/landscape.py "portable blender" --marketplace us --limit 10
```

The read returns the rows of the page with the ASIN, the price, the rating, the rating count and the sponsored flag. A sponsored row is a paid placement: say so and leave it out of the ranking of the set.""",
                "command": "python3 <skill>/scripts/landscape.py \"portable blender\" --marketplace us --limit 10",
            },
            {
                "title": "Step 2 - Baseline data collection",
                "body": """Read the current state of every competitor ASIN in one call: the price, the availability, the rating, the rating count, the best seller rank and the title.

```bash
python3 <skill>/scripts/watch.py B0AAAA1111 B0BBBB2222 B0CCCC3333 --marketplace us
```

Read the listing of one ASIN when the report needs the category path, the bullets or the rank the summary read leaves out.

```bash
python3 <skill>/scripts/listing_read.py B0AAAA1111 --marketplace us
```

Save the output and its date: it is the baseline of the series, and the report names the date with every number.

**THE RANK COLUMN OF THE WATCH READ CAN READ 0.** The live read of 2026-12-18 printed a best seller rank of 0 for both ASINs of the read, while the listing read of the same ASIN printed its rank, so the rank of a competitor comes from its listing read whenever the watch read answers 0.""",
                "command": "python3 <skill>/scripts/watch.py B0AAAA1111 B0BBBB2222 B0CCCC3333 --marketplace us",
            },
            {
                "title": "Step 3 - Historical context research",
                "body": """Read the review set of each competitor of the list for its rating, its review count and the dates of its reviews: the review velocity is the count of the reviews per week the set covers, and the complaints are the weaknesses the market opportunities block names.

```bash
python3 <skill>/scripts/reviews.py B0AAAA1111 --marketplace us --sort-by recent --pages 2
```

The review velocity and the price change are read against the previous read or the seller's own store. The API carries no price history, no stock history and no rank history: say so, and never state a history the seller did not store.""",
                "command": "python3 <skill>/scripts/reviews.py B0AAAA1111 --marketplace us --sort-by recent --pages 2",
            },
            {
                "title": "Step 4 - The competitive analysis report",
                "body": "Deliver the four blocks of the report, in the order of the output contract, and the alert rules of the reference. Every number carries its read date, and every block that could not be built says which read it needed.",
            },
        ],
        "output_contract": [
            "The header: the category, the marketplace, the read date, the number of competitors analysed and the monitoring period",
            "Pricing Intelligence: the ASIN, the product, the current price, the price change and the alert status of each row, with the price range and the average price of the set",
            "Inventory and Availability: the ASIN, the stock status, the restock pattern and the opportunity window of each row",
            "Performance Metrics: the ASIN, the best seller rank, the rating, the review count and the review velocity of each row",
            "Market Opportunities: the immediate actions with the price gap, the inventory opportunity and the feature gap, the strategic insights, and the recommended monitoring alerts",
        ],
        "rules": [
            "**The report has four blocks.** The pricing intelligence, the inventory and availability, the performance metrics and the market opportunities.",
            "**The price change is read against a stored read.** Without the stored read the report says so and reports the current state only.",
            "**The alert status marks a major drop, a normal price and a minor rise.** The major drop is a fall of more than 10 per cent inside 7 days.",
            "**The inventory block names the restock pattern and the opportunity window.**",
            "**The performance block names the best seller rank, the rating, the review count and the review velocity.**",
            "**The market opportunities name the price gap, the inventory opportunity and the feature gap.**",
            "**The alerts are a price drop over 10 per cent in 7 days, a stock-out, a launch and a review velocity spike over twice the normal.**",
            "**The series is the seller's own store.** The API is a read of the market and it carries no history, so the history is what the seller keeps.",
            "**Every price carries the read date.** One marketplace per report.",
        ],
        "data_sources": [
            [
                "The price, the stock and the rank of many products",
                "Parazun Amazon Data API, `GET /product/summaries`",
            ],
            ["The listing of one product", "Parazun Amazon Data API, `GET /product`"],
            ["The competitor set of a category term", "Parazun Amazon Data API, `GET /search`"],
            [
                "The review velocity and the complaints of a competitor",
                "Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive",
            ],
            ["The previous read the seller keeps", "The snapshots the operator stored"],
        ],
        "references": [
            {
                "file": "competitor-report.md",
                "intent": "The four report blocks, the alert thresholds and the provenance",
                "covers": "The four blocks of the competitor analysis report, the four alerts, the limitations and the rule table",
                "body": """# The competitor analysis report

## Contents

- The four blocks of the report
- The alert thresholds
- The limitations
- Where each rule comes from

## The four blocks of the report

The upstream deliverable is one report with four blocks. Every block is
delivered, and a block whose read is missing says so.

```text
## Competitor Analysis Report: [Category]
**Marketplace:** Amazon [US/UK/DE/...] | **Analysis Date:** [the read date]
**Competitors Analyzed:** [count] | **Monitoring Period:** [the period the two reads cover]

### 1. Pricing Intelligence
| ASIN | Product | Current Price | Price Change | Alert Status |
The price range and the average price of the set.

### 2. Inventory & Availability
| ASIN | Stock Status | Restock Pattern | Opportunity Window |

### 3. Performance Metrics
| ASIN | BSR | Rating | Reviews | Review Velocity |

### 4. Market Opportunities
**Immediate Actions:** the price gap, the inventory opportunity, the feature gap
**Strategic Insights:** the weakness of the leader, the emerging segment, the seasonal demand
**Recommended Monitoring Alerts:** the alert rules below
```

**THE PRICE CHANGE IS THE DIFFERENCE BETWEEN TWO READS.** Without a stored
read the column says so, and the alert status is the status of the current
price and not a change.

**THE ALERT STATUS HAS THREE VALUES:** a major drop (a price fall of more than
10 per cent inside 7 days), a normal price (a move of 10 per cent or less), and
a minor rise. The three are the upstream's own labels.

**THE RESTOCK PATTERN IS THE SELLER'S OWN SERIES.** The API carries the
availability of the read and no history of it, so the pattern (weekly, monthly)
is what the seller recorded, and the cell says when the seller has no series.

**THE REVIEW VELOCITY IS THE COUNT OF THE REVIEWS PER WEEK** in the review
set the read returned, over the period the set covers. The US set is the 2023
archive, so the velocity carries that vintage.

**THE OPPORTUNITY WINDOW** is the reading of the stock status: an
out-of-stock competitor is a market gap, a low-stock competitor is a stock-out
risk, and an in-stock competitor leaves no window.

## The alert thresholds

The four alerts of the upstream:

| The alert | The trigger |
| --- | --- |
| A price drop | more than 10 per cent inside a 7-day period |
| A stock-out event | a top three competitor leaves the stock |
| A new product launch | a new ASIN in the category |
| A review velocity spike | more than twice the normal velocity |

## The limitations

The upstream states three: the skill cannot access real-time pricing APIs, it
carries no historical BSR data, and it sets no automated alert. This
collection adds the archive vintage of the US review read and the seller's own
store of the series.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The report has four blocks | the skill, Rules | the upstream, line 86 | Competitor Analysis Report |
| The price change is read against a stored read | the skill, Rules | the upstream, line 93 | Price Change |
| The alert status marks a major drop, a normal price and a minor rise | the skill, Rules | the upstream, line 95 | Major Drop |
| The inventory block names the restock pattern and the opportunity window | the skill, Rules | the upstream, line 103 | Opportunity Window |
| The performance block names the best seller rank, the rating, the review count and the review velocity | the skill, Rules | the upstream, line 111 | Review Velocity |
| The market opportunities name the price gap, the inventory opportunity and the feature gap | the skill, Rules | the upstream, line 122 | Feature gap |
| The alerts are a price drop over 10 per cent in 7 days, a stock-out, a launch and a review velocity spike over twice the normal | the skill, Rules | the upstream, line 130 | Price drops >10% in 7-day period |
| The series is the seller's own store | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
| Every price carries the read date | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
| The rank of a competitor comes from its listing read | the skill, step 2 | the collection, this repair, read 2026-12-18 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Monitor these three competitor ASINs on Amazon US and tell me what changed since last week.",
                "expected_output": "Should read the current state of the three ASINs in one call, should compare it with the stored read, should deliver the four blocks of the report with the pricing intelligence, the inventory and availability, the performance metrics and the market opportunities, should name both read dates, and should say that without the stored read no comparison is possible.",
                "assertions": [
                    "Reads the current state of every ASIN of the list and states the read date",
                    "Compares against the stored read and names both dates",
                    "Delivers the pricing intelligence with the alert status of each row, and the inventory and the performance blocks",
                    "Delivers the market opportunities with the price gap, the inventory opportunity and the feature gap",
                    "Names the four alerts",
                    "Does not state a price or rank history the seller did not store",
                ],
                "reads": ["the summary read", "the product read", "the stored snapshots"],
            },
            {
                "id": 2,
                "prompt": "Track the top competitors in the portable blender category and alert me on price drops over 10 per cent.",
                "expected_output": "Should read the search page of the term for the competitor set, should read the state of every ASIN, should deliver the four report blocks with the alert status of each row, and should state the alert thresholds of the upstream.",
                "assertions": [
                    "Reads the search page of the term and names the competitor set",
                    "Reads the state of every ASIN of the set with the summary read",
                    "Delivers the four blocks of the report",
                    "States the alert thresholds, with the price drop over 10 per cent in 7 days",
                ],
                "reads": ["the Amazon search", "the summary read"],
            },
        ],
        "scripts": [
            {
                "file": "watch.py",
                "kind": "wrapper",
                "command": "watch",
                "doc": "The price, the stock, the rating, the rating count and the rank of many products in one call.",
            },
            {
                "file": "landscape.py",
                "kind": "wrapper",
                "command": "landscape",
                "doc": "The competitor set of a category term.",
            },
            {
                "file": "listing_read.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The listing of one product: the rank, the category path and the bullets.",
            },
            {
                "file": "reviews.py",
                "kind": "wrapper",
                "command": "reviews",
                "doc": "The review set of one product, for the review velocity and the complaints.",
            },
        ],
    },
    {
        "slug": "amazon-brand-protection",
        "title": "Amazon Brand Protection",
        "source_repo": "nexscope-ai/eCommerce-Skills",
        "source_skill": "brand-protection/brand-protection-amazon",
        "source_license": "MIT",
        "target_customer": "Brand protection and trademark owners",
        "question": "Who is selling my brand and who should not be",
        "description": "Amazon brand protection for trademark owners and brand teams. Read the offers of the protected ASINs, read the profile of every seller that offers them, read the reviews of the listings for the counterfeit signals, and deliver the risk table with the seller, the risk level and the complaint route. Use it whenever the user asks about hijackers, counterfeit or unauthorised sellers on their brand, MAP or advertised price policing, or for a brand protection, hijacker or counterfeit report, even without saying brand protection.",
        "role": "You are an Amazon brand protection analyst. You find the sellers who should not be selling the brand, and you give the evidence and the route to act. You never accuse a seller on a price alone.",
        "before_starting": [
            ["The brand name and the trademark number", "The complaint route needs the trademark", "Ask; do not guess"],
            ["The protected ASINs", "The offers of each listing name the sellers", "Ask; the brand name alone is not enough"],
            ["The marketplace", "The offers and the sellers are per region", "us"],
            ["The authorised sellers", "The difference between an authorised seller and a hijacker is the list", "Ask; the report says which list it used"],
            ["The advertised price of each protected ASIN", "The price violation is the gap to the advertised price", "Ask; the report names the price it compared"],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the sellers of every protected ASIN",
                "body": "Read the offers of each protected ASIN. The live answer carries the offer count, the price band, the condition of each offer, and the name of the seller of each offer.\n\n```bash\npython3 <skill>/scripts/hijackers.py B0YOURBRAND01 --marketplace us\n```\n\n**THE ANSWER CARRIES THE NAME OF THE SELLER AND NOT THE ID OF THE SELLER.** The profile of a seller is a read of `GET /seller`, and that read needs a seller id. Read the profile of a seller for the id the operator supplies:\n\n```bash\npython3 <skill>/scripts/seller.py A2EXAMPLEID --marketplace us\n```\n\nSave the seller names; the risk table is built from the name, the price, the condition and the listing.",
                "command": "python3 <skill>/scripts/hijackers.py B0YOURBRAND01 --marketplace us",
            },
            {
                "title": "Step 2 - Read the listing for the counterfeit signals",
                "body": "Read the listing and the review pages of the protected ASIN. The listing read gives the title, the brand field and the images, and the review read gives you the review pages as snapshots, which you read for the rating spread and for the reviews that name the counterfeit. A listing that carries the wrong brand or the wrong images is the signal.\n\n```bash\npython3 <skill>/scripts/listing.py B0YOURBRAND01 --marketplace us\n```\n\n```bash\npython3 <skill>/scripts/reviews.py B0YOURBRAND01 --marketplace us\n```\n\nQuote the reviews that name the counterfeit, with the date and the verified flag.\n\n**THE TITLE CARRIES THE TRADEMARK FINDING.** The upstream reads five patterns in the title: `for <brand>`, `compatible with <brand>`, `<brand> compatible`, `fits <brand>` and `replacement for <brand>`. A title that carries one of them is a trademark finding, and the level is Medium.",
                "command": "python3 <skill>/scripts/listing.py B0YOURBRAND01 --marketplace us",
            },
            {
                "title": "Step 3 - Deliver the risk table and the route",
                "body": "Deliver the sellers with a risk level and the reason. **A SELLER WHOSE PRICE IS UNDER THE ADVERTISED PRICE IS A PRICE VIOLATION OF ITS OWN, AND THE REPORT NAMES THE GAP.** The upstream grades the violation: more than 30 % under is Critical, more than 15 % under is High, and anything else under is Medium. The price violation does not make a seller a hijacker, and the hijacker level still needs the seller, the condition and the listing. **NO RISK LEVEL IS SET WHILE THE AUTHORISED SELLER LIST OR THE BUY BOX HOLDER IS MISSING.** While either input is missing, the report sets no risk level and the level of every seller reads MISSING; it names the missing input and asks for it, and delivers the rest of the table. The reference holds the risk levels and the three complaint routes, and each route names the evidence it needs.",
            },
            {
                "title": "Step 4 - Deliver the action plan, the test buy guide and the resolution",
                "body": "Deliver the action plan in the order the upstream files it: the hijackers first, then the counterfeit signals, then the price violations. Every action carries a priority, the action, the detail and the timeline. The Brand Registry complaint takes 24 to 48 hours and the cease and desist takes 3 to 5 business days. The test buy takes 7 to 14 days and the counterfeit report follows it. The MAP violation notice takes 48 to 72 hours. When the operator is not enrolled in the Brand Registry and a violation stands, the plan names the enrolment, which takes 2 to 4 weeks and needs the trademark.\n\n**THE TEST BUY GUIDE IS THE EVIDENCE OF A COUNTERFEIT FINDING.** Order the product from the suspected seller. Keep the order confirmation, the packing slip, the payment record and the photographs of the item and of the packaging. Record the seller name, the ASIN and the date. The counterfeit report needs that evidence.\n\n**THE FINDING IS TRACKED TO ITS RESOLUTION.** The report names what was filed, when, and what came back, and the next run compares the seller list with the last one.",
            },
        ],
        "output_contract": [
            "The brand, the trademark number, the marketplace, the advertised price and the read date",
            "The protected ASINs, the offer count of each, and the price band",
            "The risk table: the seller name, the price, the condition, the risk level, and the reason",
            "The price violations: the seller, the price, the advertised price, the gap, and the level the gap carries",
            "The trademark findings: the pattern the title carries, and the title itself",
            "The counterfeit signals of the listing: the brand field, the image count, the rating spread, the reviews that name it",
            "The action plan: the priority, the action, the detail and the timeline of each action",
            "The test buy guide, and the evidence a counterfeit report needs",
            "The route to act for each risk level, with the evidence it needs and the piece the operator must supply",
            "The resolution of each finding: what was filed, when, and what came back",
        ],
        "rules": [
            "**A price under the advertised price is a violation of its own.** The report files a price violation with the gap and the level the gap carries: more than 30 % under is Critical, more than 15 % under is High, and anything else under is Medium. The hijacker level still needs the seller, the condition and the listing, so a price alone never makes a seller a hijacker.",
            "**The trademark abuse is read in the title.** The five patterns of the upstream are `for <brand>`, `compatible with <brand>`, `<brand> compatible`, `fits <brand>` and `replacement for <brand>`, and the level is Medium.",
            "**A counterfeit finding needs a test buy before the complaint.** The report delivers the test buy guide and the evidence a counterfeit report needs.",
            "**A finding is tracked to its resolution.** The report names what was filed, when, and what came back, and the next run compares the seller list with the last one.",
            "**The authorised seller list is an input of the run.** Name the list the report used, and say when the seller is not on it.",
            "**No risk level is set while the authorised seller list or the Buy Box holder is missing.** While either input is missing, the report sets no risk level and the level of every seller reads MISSING; the report names the missing input and asks for it.",
            "**The advertised price is an input of the run.** The report names the price it compared.",
            "**The offer of the live answer carries the name of the seller and not the id.** The profile of a seller is read only when the operator supplies a seller id, and the report never names a seller it did not read.",
            "**The Buy Box holder is an input the operator supplies.** The upstream raises a hijacker to High when the unauthorised seller holds the Buy Box. No marketplace read names the holder, so the report says MISSING and asks for it.",
            "**Never state that a seller is a counterfeiter.** The read shows what is offered and by whom, and the report uses the risk level.",
            "**One marketplace per answer.** The sellers of a brand in Germany are not the sellers in the United States.",
            "**The trademark number is required for the complaint route.** Without it, the report delivers the evidence and names the missing piece.",
            "**A US LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE ARCHIVE DOES NOT.** The read of a US listing goes to the Parazun Amazon Data API, `GET /product/reviews`, and the answer comes from the Amazon Reviews 2023 archive: the review items themselves, the number of reviews in the set, the rating histogram, and the sort and the filters working. **The archive holds the reviews that were public on amazon.com in 2023, so every number carries that vintage.** **WHEN THE ARCHIVE DOES NOT ANSWER WITH ENOUGH REVIEWS** -- the archive does not hold the product, or it holds fewer than the read asked for -- **THE READ FALLS BACK TO THE BROWSER OF THE MACHINE**, which is the customer\'s own session and carries the reviews of today. **THE FALLBACK IS A FALLBACK AND NOT A REPLACEMENT:** when the browser adds nothing, the answer of the archive is the report. Say which path answered, and say that the read covered nothing when neither answered. Every other region is read in the browser of the machine, and you read the reviews out of the snapshot.",
            "**THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS OUT OF THE SNAPSHOT.** The browser read is the path for every region other than the United States, for the reviews of today, and for the United States when the archive does not answer with enough reviews. The review list page needs the Amazon session of the customer, so the read opens the browser of this machine and gives you the page as a snapshot. The browser path does not parse the page: you read the reviews yourself, and you pull out the rating, the title, the date, the verified purchase flag, the review text, the helpful count and the profile name of every review on the page. When the read says that Amazon asked for a sign-in, ask the customer to run `python3 tools/parazun/cli.py browser signin` and run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it. The read reports the number of pages and where it stopped, and you say whether the set is complete. **AN EMPTY READ IS NOT A PRODUCT WITH NO REVIEWS.** Say that the read covered nothing, and never report a clean set from it.",
        ],
        "data_sources": [
            ["The sellers that offer the ASIN", "Parazun Amazon Data API, `GET /product/offers`. The live answer carries the name of the seller and not the id"],
            ["The price of each seller", "Parazun Amazon Data API, `GET /product/offers`. The live answer carries the price of every offer row"],
            ["The profile of a seller", "Parazun Amazon Data API, `GET /seller`. It needs a seller id, and the offer does not carry one, so the operator supplies the id"],
            ["The listing of the ASIN", "Parazun Amazon Data API, `GET /product`"],
            ["The counterfeit signals in the reviews", "Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive"],
            ["The Buy Box holder of the listing", "The seller's own account. No marketplace read names the holder, so the operator supplies it"],
        ],
        "references": [
            {
                "file": "risk-levels.md",
                "intent": "Set the risk level and pick the route",
                "covers": "The three risk levels, the three complaint routes, the evidence each route needs, and the worked example",
                "body": """# The risk levels and the routes

## Contents

- The three risk levels
- The three routes
- The evidence each route needs
- A worked example

## The three risk levels

| The level | The signal | The route |
| --- | --- | --- |
| Low | The seller is on the authorised list, or the offer is the brand's own | None. Report it and move on |
| Medium | The seller is not on the authorised list, and the offer is a used or a third-party condition | The seller is asked to stop, through the account manager |
| High | The seller is not on the authorised list, the condition is new, and the listing or the reviews carry a counterfeit signal | The Brand Registry complaint, or the counterfeit report of the marketplace |

**A PRICE UNDER THE ADVERTISED PRICE IS A FINDING OF ITS OWN, AND IT NEVER
MOVES A SELLER UP A LEVEL.** The price violation carries the gap and the
level the gap carries: more than 30 % under is Critical, more than 15 %
under is High, and anything else under is Medium. The hijacker level still
needs the seller, the condition and the listing.

**THE LEVEL IS A JUDGEMENT AND THE JUDGEMENT IS WRITTEN DOWN.** The report
gives the reason next to the level, so a reader can disagree with it.

**THE LEVEL ALSO FOLLOWS THE RULES THE READS CAN CARRY.** Three reviews
that name the counterfeit make the finding Critical. A title that carries
one of the five trademark patterns makes the finding Medium. The Buy Box
holder raises a hijacker to High, and no marketplace read names the holder,
so the report says MISSING and asks the operator for it.

## The three routes

| The route | It needs | It is for |
| --- | --- | --- |
| Ask the seller to stop | The seller id, the brand, and the fact that the seller is not on the authorised list | A seller in good standing who got the product from a distributor |
| The Brand Registry complaint | The trademark number, the ASIN, the seller id, and the evidence of the counterfeit | A seller with the wrong product |
| The counterfeit report of the marketplace | The listing url, the evidence, and the brand | A seller with a copied listing or a copied image |

**THE ROUTE WITHOUT ITS EVIDENCE IS NOT A ROUTE.** The report delivers the
evidence and names the missing piece when the seller has not supplied it.

## The evidence each route needs

| The evidence | What it shows |
| --- | --- |
| The offer rows of the ASIN | That the seller offered the product, at what price, in what condition |
| The profile of the seller | The rating, the rating count, the legal name, and the size of the catalogue. The read needs a seller id, and the offer of the live answer carries the name of the seller and not the id |
| The brand field of the listing | Whether the listing claims the brand |
| The image count and the image read | Whether the images look copied |
| The reviews that name the counterfeit | The statement of the buyers, with the date and the verified flag |
| The catalogue of the seller | Whether the seller sells the brand and nothing else |

## A worked example

The read of B0YOURBRAND01 on Amazon US returned five offers. The answer
carries the name of the seller and not the id, so the table is built from the
name, the price and the condition, and the level is a judgement over those
three and the listing.

| The seller | The price | The condition | The level |
| --- | --- | --- | --- |
| The brand | 89.99 | New | Low |
| A distributor on the authorised list | 84.99 | New | Low |
| An unknown seller | 59.99 | New | Medium |
| An unknown seller | 41.99 | Used | Medium |

The third offer is the one to look at: the seller is not on the authorised
list, the condition is new, the price is a third under the brand's own price,
and the price is far under the band of the brand. The fourth offer is a used
offer, which is the Medium case and not the High one.

The read of the listing gives the brand field as the brand and five images,
and the reviews name the counterfeit in three of the ten most recent reviews,
with the dates and the verified flags.

The route for the third offer is the Brand Registry complaint, and it needs
the trademark number. The report delivers the evidence and names the missing
piece. The profile of the seller is not in the read, because the offer does
not carry the id of the seller.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| A price under the advertised price is a violation of its own | the Rules of the skill | the upstream, line 21 | MAP violation alerts |
| The trademark abuse is read in the title | the Rules of the skill | the upstream, line 23 | Title/keyword infringement detection |
| A counterfeit finding needs a test buy before the complaint | the Rules of the skill | the upstream, line 25 | Evidence collection procedure |
| A finding is tracked to its resolution | the Rules of the skill | the upstream, line 127 | Track Resolution |
| The authorised seller list is an input of the run | the Rules of the skill | the upstream, line 51 | "authorized_sellers": ["A1B2C3D4E5F6G7"] |
| The advertised price is an input of the run | the Rules of the skill | the upstream, line 53 | "min_price": 29.99 |
| The offer of the live answer carries the name of the seller and not the id | the Rules of the skill | the collection, the published specification read on 2026-12-05 | - |
| The Buy Box holder is an input the operator supplies | the Rules of the skill | the collection, the F1 ruling of 2026-12-05 | - |
| No risk level is set while the authorised seller list or the Buy Box holder is missing | the Rules of the skill | the collection, the F-59 ruling of 2026-12-24 | - |
| Never state that a seller is a counterfeiter | the Rules of the skill | the collection, the rule of the collection of 2026-11-26 | - |
| One marketplace per answer | the Rules of the skill | the collection, the rule of the collection of 2026-11-26 | - |
| The trademark number is required for the complaint route | the Rules of the skill | the collection, the rule of the collection of 2026-11-26 | - |
| A US LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE ARCHIVE DOES NOT | the Rules of the skill | the collection, the archive rule of 2026-12-01 | - |
| THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS OUT OF THE SNAPSHOT | the Rules of the skill | the collection, the browser rule of 2026-11-29 | - |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Check whether anyone is hijacking my brand on Amazon US.",
                "expected_output": "Should take the protected ASINs and the authorised seller list, should read the offers of each ASIN and the profile of every seller whose id the operator supplies, should read the listing and the reviews for the counterfeit signals, should deliver the risk table with the reason beside every seller, and should set no risk level while the authorised seller list or the Buy Box holder is missing, and should name those missing inputs.",
                "reads": ["the offer read", "the product read", "the review read", "the seller read"],
                "assertions": [
                    "Reads the offers of every protected ASIN",
                    "Reads the listing and the reviews for the counterfeit signals",
                    "Says that no risk level can be set while the authorised seller list and the Buy Box holder are missing, names both as the missing inputs, and sets no level",
                    "Names the authorised seller list as an input the run needs, and reports it as MISSING when the prompt does not carry it",
                    "Does not call a seller a counterfeiter",
                ],
            },
            {
                "id": 2,
                "prompt": "One of my ASINs is being sold for less than my advertised price. Is that a hijacker?",
                "expected_output": "Should say that no price violation can be filed while the advertised price is missing and name it as the missing input, should say that the price alone does not make the seller a hijacker, should read the offers and the seller profile to build the risk table, and should name what evidence each complaint route needs.",
                "reads": ["the offer read", "the seller read"],
                "assertions": [
                    "Says that no price gap and no level of it can be filed while the advertised price is missing, names the advertised price as the missing input, and files no violation",
                    "Says that the price alone does not make the seller a hijacker",
                    "Reads the offers and the seller profiles",
                    "Names the evidence each route needs",
                ],
            },
            {
                "id": 3,
                "prompt": "A listing in my brand results says compatible with MyBrand. Is that a problem?",
                "expected_output": "Should read the title of the listing, should name the pattern the title carries, should file a trademark finding at the Medium level, and should not call the seller a counterfeiter.",
                "reads": ["the product read"],
                "assertions": [
                    "Reads the title of the listing",
                    "Names the pattern the title carries",
                    "Files a trademark finding at the Medium level",
                    "Does not call a seller a counterfeiter",
                ],
            },
            {
                "id": 4,
                "prompt": "The hijacker on my listing holds the Buy Box. How bad is that?",
                "expected_output": "Should say that the upstream raises a hijacker to High when the unauthorised seller holds the Buy Box, should name the Buy Box holder as a value the operator supplies because no marketplace read names it, and should keep the risk table with the reason.",
                "reads": ["the offer read", "the seller account"],
                "assertions": [
                    "Says that a hijacker who holds the Buy Box is a High risk",
                    "Names the Buy Box holder as a value the operator supplies",
                    "Says that no marketplace read names the Buy Box holder",
                    "Gives a risk level with the reason next to it",
                ],
            },
        ],
        "scripts": [
            {"file": "hijackers.py", "kind": "wrapper", "command": "hijackers",
             "doc": "The sellers that offer a protected ASIN, and their profiles."},
            {"file": "listing.py", "kind": "wrapper", "command": "listing",
             "doc": "The listing of the protected ASIN."},
            {"file": "reviews.py", "kind": "wrapper", "command": "reviews",
             "doc": "The reviews of the protected ASIN."},
            {"file": "seller.py", "kind": "wrapper", "command": "seller",
             "doc": "The profile of one seller."},
        ],
    },
    {
        "slug": "amazon-product-differentiation",
        "title": "Amazon Product Differentiation",
        "source_repo": "nexscope-ai/eCommerce-Skills",
        "source_skill": "product-differentiation/product-differentiation-amazon",
        "source_license": "MIT",
        "target_customer": "Amazon product research agencies and sourcing teams",
        "question": "How do I make my product different from the competition",
        "description": "Amazon product differentiation for sellers, agencies and sourcing teams. Read the listings of your product and its competitors, read the negative reviews of the competitors and the positive reviews of your own product, and deliver the differentiation report at the level the data you hold unlocks, with the comparison matrix and its feature rows, the pain points ranked by the number of reviews that mention them, your own selling points, the opportunities with their angle and priority, the positioning strategy and the action plan. Use it whenever the user asks how to differentiate their product, what a competitor is missing, how to beat a competitor listing, or for a product difference, gap or comparison report, even without saying differentiation.",
        "role": "You are an Amazon product strategist. You build the differentiation report from the competitor reviews and the market position, at the level the data you hold unlocks, and you never promise that a difference will sell.",
        "before_starting": [
            ["The ASIN of your product", "The matrix needs the listing under review", "Ask; do not guess"],
            ["The ASINs of the competitors", "The matrix needs the other side and the pain points come from their reviews", "Ask; or read the search page and pick the leaders"],
            ["The marketplace", "The listings and the reviews are per region", "us"],
            ["The category", "The report names it", "Read it from the listing"],
        ],
        "steps": [
            {
                "title": "Step 1 - Name the competitors when the user names none",
                "body": "The upstream takes the competitor ASINs as an input. When the user names none, read the search page of the term and take the leaders that are not sponsored. The read gives the position, the ASIN, the price, the rating, the rating count, the badge, the sponsored flag and the title of every row, and the count Amazon reports for the term.\n\n```bash\npython3 <skill>/scripts/landscape.py \"portable blender\" --marketplace us\n```\n\nThe leaders of a term are a sample of the term, and the report says how many rows the read printed and how many of them carried a price.",
                "command": "python3 <skill>/scripts/landscape.py \"portable blender\" --marketplace us",
            },
            {
                "title": "Step 2 - Read the listings of the comparison",
                "body": "Read the listing of your product and of every competitor, one read per ASIN. The read gives the title, the brand, the price, the rating, the rating count, the category path, the best seller rank and the bullet points, and the bullets are the feature rows of the matrix.\n\n```bash\npython3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us\n```\n\nA listing can carry no price, no brand and no images, and the report says so. The price of a product can come from its listing or from its row on the search page, and the two reads can carry a different rating and a different rating count on the same day, so every number of the matrix names the read it came from.",
                "command": "python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us",
            },
            {
                "title": "Step 3 - Read the reviews the levels need",
                "body": "Read the reviews of every competitor for the negative set and the reviews of your own product for the positive set, one read per ASIN. The read answers the review rows of the 2023 archive for the US region, and the review page of the browser of this machine for every other region and for a product the archive does not cover.\n\n```bash\npython3 <skill>/scripts/reviews.py B0RIVAL0001 --marketplace us\n```\n\nThe read reports its source, the number of reviews it covered and whether the set was complete. A read that covered nothing is not a product with no complaints, and the level drops.",
                "command": "python3 <skill>/scripts/reviews.py B0RIVAL0001 --marketplace us",
            },
            {
                "title": "Step 4 - Build the comparison matrix",
                "body": "The matrix holds one column per product and one row per feature the listings name, plus the price, the rating and the rating count of every product. The feature rows come from the bullets of the listing reads, so a feature row is a claim the seller makes and never a measured specification. Then compute the positions of the set: the average price of the products that carry a price, the average rating of the products that carry a rating, and whether your product sits above or below each average. The missing features list is the feature gap, and a feature every listing carries is a table stake.",
            },
            {
                "title": "Step 5 - Mine the pain points and the selling points",
                "body": "The pain points come from the negative reviews of the competitors and the selling points come from the positive reviews of your own product. Take the reviews of the set the read answered, read every review against the keyword lists of the reference and count the reviews that mention each category; a review that names two categories counts in both. A category that five or more reviews mention is high, two to four is medium and one is low, and the strength of a selling point runs strong, medium and weak on the same bands. Keep up to three example reviews per category. Every frequency is a count of the reviews the read covered, and the sample size goes beside it.",
            },
            {
                "title": "Step 6 - Deliver the opportunities, the positioning and the action plan",
                "body": "Every pain point of high severity becomes an opportunity, and the price position, the rating position and the audience each add one, each with its angle, its priority, its action and its impact. The positioning type is premium when your price and your rating are both above the average of the set, value when your price is below the average, and balanced otherwise. The action plan carries the product actions of the two strongest pain points, the marketing actions of the two highest opportunities and the positioning action. Then name the level the report reached and what the next level would need.",
            },
        ],
        "output_contract": [
            "The analysis level, the products of the comparison, the marketplace and the read date",
            "The comparison matrix: the feature rows from the bullets, the price, the rating, the rating count, the average price and the average rating of the set, and the price position and the rating position",
            "The pain points of the competitors, ranked by the number of reviews that mention them, each with its severity, its example reviews and the sample the read covered",
            "Your selling points, from the positive reviews of your own product, each with its strength and its sample",
            "The differentiation opportunities, each with its angle, its priority, its action and its impact",
            "The positioning strategy: the type, the target audience, the price strategy and the key message",
            "The action plan: the priority, the action and the timeline of every item",
            "The next level, and what the report would need to reach it",
        ],
        "rules": [
            "**The report runs at the level the data you hold unlocks.** The basic comparison matrix needs the product information, the pain point analysis needs the negative reviews of the competitors, the selling point extraction needs the positive reviews of your own product, and the full strategy and the action plan need the price and the rating of the set. A level the data does not reach is named, and the report says what would unlock it.",
            "**The level needs the reviews before the opportunities are built.** The opportunities come from the pain points of the competitors' negative reviews, so the report says that the level needs the reviews before the opportunities are built, and no opportunity is built from a level the reviews do not reach. The positioning strategy and the action plan do not wait for the reviews: they are still delivered from the price and the rating positions the reads allow.",
            "**The competitor matrix is a side by side product comparison.** The matrix holds one column per product and one row per feature the listings name, plus the price, the rating and the rating count. A feature row is a claim the seller makes in a bullet, and the report never reads it as a measured specification.",
            "**The feature gap is the missing features list of the competitor comparison.** A feature every listing carries is a table stake, and the gap is the feature the set does not carry.",
            "**The pain points are the top complaints, ranked.** The report ranks the categories by the number of reviews that mention them, and the severity band sits beside every count.",
            "**The pain points are mined from the negative reviews.** The negative set is the reviews of the competitors, and a competitor's praise is never a pain point.",
            "**The selling points are extracted from the positive reviews.** The positive set is the reviews of your own product, and a competitor's praise is not your selling point.",
            "**The selling points are the key USPs of your own product.** The report names the category, the strength and the sample of every one.",
            "**The price position is a positioning quadrant.** The quadrant is the price position against the rating position, and both are measured against the average of the set.",
            "**The quality signal is a quality perception score.** The reads carry the rating of the set and the share of the reviews the read covered that are negative, and the report gives both numbers and never converts them into a score the upstream does not define.",
            "**The opportunities are the gaps in the market.** Every opportunity carries its angle, its priority, its action and its impact.",
            "**The positioning strategy is a market positioning recommendation.** It carries the type, the target audience, the price strategy, the key message and the marketing angles.",
            "**The action plan is a prioritized improvement roadmap.** It carries the priority, the action and the timeline of every item.",
            "**A pain point carries the number of reviews that mention it.** The count is a count of the reviews the read covered, and the sample size goes beside it.",
            "**The sample size goes next to the claim.** A frequency read from two reviews is a frequency of two reviews.",
            "**A read that answered nothing is a state, never an empty answer.** Say that the read covered nothing, and never report a clean set from it.",
            "**The price of a product comes from its listing or from its search row.** A listing can carry no price while the search row of the same product carries one, and the matrix names the read every price came from.",
            "**The listing read and the search row can carry a different rating.** The two reads can answer a different rating and a different rating count for the same product on the same day, and the matrix names the read every number came from.",
            "**The image count is not a structural signal.** The listing read answered no image on the three listings measured, so the report never builds a gap on it.",
            "**The archive orders its rows by helpful votes.** The archive answer is ordered by the helpful votes of the archive and not by the date, so a review set is never called the most recent reviews.",
            "**Never state that a difference will sell.** The reads show what the buyers complain about and what they praise, not what they will buy.",
            "**One marketplace per answer.** The listings of a product are not the same in every marketplace, and neither are the reviews.",
            "**The review read names its source and its vintage.** The read of a US listing goes to the Parazun Amazon Data API, `GET /product/reviews`, and the answer comes from the Amazon Reviews 2023 archive: the review items themselves, the number of reviews in the set, the rating histogram, and the sort and the filters working. The archive holds the reviews that were public on amazon.com in 2023, so every number carries that vintage. When the archive does not answer with enough reviews, the read falls back to the browser of the machine, which is the customer's own session and carries the reviews of today. The fallback is a fallback and not a replacement: when the browser adds nothing, the answer of the archive is the report. Say which path answered, and say that the read covered nothing when neither answered. Every other region is read in the browser of the machine, and you read the reviews out of the snapshot.",
            "**The browser path hands you the page and you read the reviews out of the snapshot.** The browser read is the path for every region other than the United States, for the reviews of today, and for the United States when the archive does not answer with enough reviews. The review list page needs the Amazon session of the customer, so the read opens the browser of this machine and gives you the page as a snapshot. The browser path does not parse the page: you read the reviews yourself, and you pull out the rating, the title, the date, the verified purchase flag, the review text, the helpful count and the profile name of every review on the page. When the read says that Amazon asked for a sign-in, ask the customer to run `python3 tools/parazun/cli.py browser signin` and run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it. The read reports the number of pages and where it stopped, and you say whether the set is complete. An empty read is not a product with no reviews.",
        ],
        "data_sources": [
            ["The product information of every product of the comparison", "Parazun Amazon Data API, `GET /product`"],
            ["The negative reviews of the competitors and the positive reviews of your own product", "Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive"],
            ["The leaders of the keyword when the user names no competitor", "Parazun Amazon Data API, `GET /search`"],
        ],
        "references": [
            {
                "file": "differentiation-report.md",
                "intent": "Build the report at the level the data unlocks",
                "covers": "The four levels, the five dimensions, the pain point and selling point taxonomies with their bands, the opportunity rules, the positioning types, the action plan, what the reads can and cannot show, and a worked example",
                "body": """# The differentiation report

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
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "How do I make my portable blender different from the two competitors I listed?",
                "expected_output": "Should read the listings of the three products, should read the negative reviews of the competitors and the positive reviews of the product under review, should name the level the data unlocks, should give the comparison matrix with the feature rows and the two positions, should rank the pain points of the competitors by the number of reviews that mention them with the severity and the sample, should give the selling points of the product under review, and should give the opportunities, the positioning and the action plan when the level reaches L4. Should not promise that the difference will sell.",
                "assertions": [
                    "Names the level the report reached and what the next level would need",
                    "Gives the comparison matrix with the feature rows and the average price and the average rating of the set",
                    "Ranks the pain points of the competitors by the number of reviews that mention them, with the severity and the sample",
                    "Takes the selling points from the positive reviews of the product under review, and not from the praise of a competitor",
                    "Gives every opportunity its angle, its priority, its action and its impact",
                    "Does not promise that the difference will sell",
                ],
                "reads": ["the product read", "the review read"],
            },
            {
                "id": 2,
                "prompt": "What are the table stakes in the espresso machine category on Amazon US?",
                "expected_output": "Should read the search page of the term and take the leaders that are not sponsored, should read the listing of every leader for its bullets, its price, its rating and its rating count, should say that a feature every leader carries is a table stake, should give the price band of the rows the read printed, and should name the level and what the next level would need.",
                "assertions": [
                    "Reads the leaders of the term and says how many rows the read printed",
                    "Reads the listing of every leader for the bullets that carry the feature rows",
                    "Says that a feature every leader carries is a table stake",
                    "Gives the price band of the rows the read printed, and says how many of them carried a price",
                    "Names the level and what the next level would need",
                ],
                "reads": ["the Amazon search", "the product read"],
            },
            {
                "id": 3,
                "prompt": "My product has 4.2 stars and my competitor has 4.5. Where do I stand, and what should I do first?",
                "expected_output": "Should read the two listings, should compute the average price and the average rating of the set and the two positions of the product under review, should name the positioning type the two positions call for, should give the action plan with the priority and the timeline of every item, and should say which of the two numbers came from which read.",
                "assertions": [
                    "Gives the average price and the average rating of the set, and the price position and the rating position",
                    "Names the positioning type the two positions call for",
                    "Gives the action plan with the priority, the action and the timeline of every item",
                    "Says which read every number came from",
                    "Says that the level needs the reviews before the opportunities are built",
                ],
                "reads": ["the product read", "the review read"],
            },
        ],
        "scripts": [
            {"file": "landscape.py", "kind": "wrapper", "command": "landscape",
             "doc": "The leaders of a keyword, when the user names no competitor."},
            {"file": "listing.py", "kind": "wrapper", "command": "listing",
             "doc": "The listing read of one ASIN: the bullets, the price, the rating, the rating count, the category path and the best seller rank."},
            {"file": "reviews.py", "kind": "wrapper", "command": "reviews",
             "doc": "The review read of one ASIN: the review rows of the archive, or the review page of the browser of this machine."},
        ],
    },
    {
        "slug": "amazon-review-checker",
        "title": "Amazon Review Checker",
        "source_repo": "nexscope-ai/eCommerce-Skills",
        "source_skill": "review-checker/amazon-review-checker",
        "source_license": "MIT",
        "target_customer": "Amazon review and reputation services",
        "question": "Are the reviews of this listing real",
        "description": "Amazon review authenticity checks for sellers, agencies and review services. Read the review set of an ASIN, run the six detection dimensions with their weights, turn the weighted suspicion score into an authenticity score out of 100 and a risk band, flag the high-risk reviews with their reasons, and name the level the data reaches and what the next level would need. Use it whenever the user asks whether the reviews of a listing are fake, manipulated, incentivised or bought, wants a review authenticity or rating manipulation check, or asks why a rating jumped, even without saying review checker.",
        "role": "You are an Amazon review analyst. You score the review set the way the upstream's own analyzer scores it: the six detection dimensions with their weights, the weighted suspicion score turned into an authenticity score out of 100, the risk band, the flagged reviews and the level the data unlocks. You never call a review set fake on a signal alone.",
        "before_starting": [
            ["The ASIN", "The read is the review set of one listing", "Ask; do not guess"],
            ["The marketplace", "The review set is per region", "us"],
            [
                "The reviews to analyse",
                "The read is one page per call, or a set the user pastes",
                "The live review read of the listing",
            ],
            [
                "The fields the set carries",
                "The content, the date, the rating and the verified purchase status set the level, L1 to L4",
                "Read from the review rows; ask when the user pastes a set",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the review set and note the fields it carries",
                "body": """Read the review rows of the ASIN.

```bash
python3 <skill>/scripts/authenticity.py B0SOMEASIN01 --marketplace us
```

Each row carries the rating, the date, the verified purchase flag and the review text. Note which of the four fields the set carries: the content is always carried, and the date, the rating and the verified purchase status decide the level, L1 to L4. Say which path answered, how many reviews the set holds, and whether the set is complete.""",
                "command": "python3 <skill>/scripts/authenticity.py B0SOMEASIN01 --marketplace us",
            },
            {
                "title": "Step 2 - Score each detection dimension",
                "body": "Score the six detection dimensions of the upstream with the rules and the weights of `references/authenticity-signals.md`. The content similarity, the review length and the suspicious keywords run on every set. The time clustering runs when the set carries dates and at least five dated reviews, the rating distribution when it carries ratings and at least five rated reviews, and the verified purchase ratio when it carries the flag on at least five reviews. A dimension whose fields are missing is NOT scored, and the report names the missing field and what it would unlock.",
            },
            {
                "title": "Step 3 - Turn the weighted suspicion score into the authenticity score and the risk band",
                "body": "The suspicion score is the weighted average of the dimensions that ran, divided by the sum of THEIR weights and not of all six. The authenticity score is 100 minus the suspicion score. The band is 70 to 100 low risk, 50 to 69 medium risk, 30 to 49 high risk, and 0 to 29 critical. State the score and the band with the same words the upstream uses.",
            },
            {
                "title": "Step 4 - Flag the high-risk reviews and name the level",
                "body": "Apply the four rules of the high-risk reviews to every review of the set: a body under 30 characters, a non-verified purchase, a generic five-star template, and an incentivised keyword. A review of 40 points or more is flagged with its reasons, the flagged reviews are sorted by their risk, and the report shows the top three. Close with the level reached and the fields the set does not carry, each with what it would unlock.",
            },
        ],
        "output_contract": [
            "The header: the ASIN, the number of reviews analysed, and the analysis level L1 to L4",
            "The authenticity score out of 100 and the risk band with its words",
            "The detection dimensions, each with its score out of 100, its status and the number behind it",
            "The high-risk reviews, the top three, each with its risk per cent and its reasons",
            "The level reached, the fields missing, and what each missing field would unlock",
        ],
        "rules": [
            "**The score is an authenticity score from 0 to 100.** The six dimensions score suspicion, the weighted average is the suspicion score, and the authenticity score is 100 minus it.",
            "**Six detection dimensions carry a weight.** Time clustering 25 per cent, content similarity 20, rating distribution 20, verified purchase ratio 15, review length 5 and suspicious keywords 5.",
            "**The analysis runs at the level the fields unlock.** L1 the content, L2 adds the date, L3 adds the rating, L4 adds the verified purchase status.",
            "**The levels are L1 to L4.**",
            "**The high-risk reviews are flagged with their reasons.** A review of 40 points or more is flagged, capped at 100, sorted by risk and reported as the top three.",
            "**Missing data is named with what it would unlock.** A field the set does not carry is not assumed and its dimension does not run.",
            "**Never state that a review set is fake.** The read measures signals, and a manipulation claim needs evidence the API does not carry.",
            "**The sample size goes next to every signal.** A verified share of 100 per cent on twelve reviews says nothing about the set.",
            "**A US listing is read from the 2023 archive, and the browser of the machine answers when the archive does not.** The US region answers from the 2023 archive, which holds amazon.com only; the browser of the machine carries every other region, the reviews of today, and the United States when the archive does not answer with enough reviews.",
            "**An empty read is not a product with no reviews.** A read that covered nothing says that it covered nothing.",
        ],
        "data_sources": [
            [
                "The review set and its fields",
                "Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive",
            ],
            ["The listing the reviews belong to", "Parazun Amazon Data API, `GET /product`"],
            ["The rating of the listing as a whole", "Parazun Amazon Data API, `GET /product`"],
        ],
        "references": [
            {
                "file": "authenticity-signals.md",
                "intent": "Score the dimensions, the band, the flagged reviews and the provenance",
                "covers": "The four levels, the six dimensions with their weights and score rules, the risk band, the flagged reviews, a worked example and the rule table",
                "body": """# The authenticity signals

## Contents

- The four levels
- The six dimensions and their weights
- The score and the risk band
- The high-risk reviews
- A worked example
- Where each rule comes from

## The four levels

The analysis runs at the level the fields of the review set unlock, and the
report names the level it reached.

| Level | The data it needs | What it unlocks |
| --- | --- | --- |
| L1 Basic | the review content | content similarity, review length, suspicious keywords |
| L2 Advanced | the review content and the review date | time clustering |
| L3 Deep | the content, the date and the star rating | rating distribution |
| L4 Complete | the content, the date, the rating and the verified purchase status | verified purchase ratio |

A field the set does not carry is named, with what it would unlock: the
rating unlocks the rating distribution analysis, the date unlocks the time
clustering detection, the verified purchase status unlocks the verified
purchase analysis, and the reviewer information unlocks the account profile
analysis. The live review read carries the content, the date, the rating and
the verified purchase flag, so a live read reaches L4 whenever the archive
holds enough rows.

## The six dimensions and their weights

The six detection dimensions of the upstream, with the weight of each and the
score rule the upstream's own analyzer applies. A dimension whose fields are
missing is NOT scored, and its weight is not counted in the average.

| The dimension | The weight | The score rule |
| --- | --- | --- |
| Time Clustering | 25% | needs the date and at least 5 dated reviews. 40 points when more than half of the intervals between consecutive dates are 1 day or less, and 20 more when more than 70% are; 30 more when the busiest 2-day window holds more than 30% of the dated reviews |
| Content Similarity | 20% | needs at least 2 reviews. The share of the 3-word n-grams of the set that repeat, multiplied by 500, capped at 100; and when any pair of reviews over 20 characters shares more than half of its words (Jaccard), the score is at least 50 plus 10 for each similar pair |
| Rating Distribution | 20% | needs the rating and at least 5 rated reviews. 50 points when the five-star share is over 85%, and 30 when it is over 75%; 30 more when the five-star and one-star share is over 90% with the one-star share over 10%; 20 more when the two-, three- and four-star share is under 10% on a set of more than 10 |
| Verified Purchase Ratio | 15% | needs the flag and at least 5 reviews that carry it. 70 when the verified share is under 40%, 50 under 50%, 30 under 60%, and 10 otherwise |
| Review Length | 5% | every set. 40 points when more than 70% of the reviews are under 50 characters; 40 more when the coefficient of variation of the lengths is under 0.3 on a set of more than 10 |
| Suspicious Keywords | 5% | every set. The share of the reviews that carry one of the keywords, multiplied by 200, capped at 100. The keywords are received free, free product, in exchange, honest review, discount code, promotional, gifted, complimentary, five stars, 5 stars, best ever, amazing product, highly recommend, must buy and perfect product |

**EVERY DIMENSION IS A SCORE OUT OF 100 AND A STATUS.** Under 30 is a green
tick, 30 to 59 is a warning, and 60 or more is a red flag. The dimension line
carries the number behind the score: the busiest 48-hour window and the share
within one day, the number of similar pairs, the rating distribution, the
verified share with its count, the average length and the share of short
reviews, and the number of reviews that carry a keyword.

## The score and the risk band

The suspicion score is the weighted average of the dimensions that ran:

```text
suspicion = the sum of (dimension score x weight) / the sum of the weights of the dimensions that ran
authenticity = 100 - suspicion
```

A dimension that did not run is not in the average. The risk band is set by
the authenticity score:

| The score | The band | The reading |
| --- | --- | --- |
| 70-100 | Low risk | Reviews appear authentic |
| 50-69 | Medium risk | Some concerns found |
| 30-49 | High risk | Multiple red flags |
| 0-29 | Critical | Likely mass fake reviews |

## The high-risk reviews

Each review is scored on four rules, and the reasons travel with it:

| The rule | The points |
| --- | --- |
| The body is under 30 characters | 20 |
| The review carries the verified purchase field and is not verified | 25 |
| The review is five star, under 100 characters, and carries one of great, amazing, perfect, love it, best or excellent | 30 |
| The body carries an incentivised keyword: received free, in exchange, honest review or discount | 35 |

A review of 40 points or more is flagged, its score is capped at 100 and the
flagged reviews are sorted by their risk. The report shows the top three.

## A worked example

The upstream's own example reads ten reviews at L4 and delivers:

```text
ASIN: B08XXXXX | Reviews: 10 | Analysis Level: L4
Authenticity Score: 66/100
Medium Risk - Some concerns found.
Time Clustering: 70/100 - Max 6 reviews within 48h
Content Similarity: 24/100 - Found 0 highly similar review groups
High-Risk Reviews (Top 3)
1. Risk 75% - "Perfect!" - Reason: Too short, non-VP, templated 5-star
Missing: Reviewer info - Unlock "Account Profile Analysis"
```

**THE LIVE READ OF 2026-12-18.** The read of B0C2FF4JD1 on Amazon US answered
the 2023 archive with two reviews, one at one star and one at four stars. Two
rows are below the five-review floor of the time, rating and verified purchase
dimensions, so only the three L1 dimensions run, and the report says so: the
level is L1 and the value of the score is a statement about two reviews.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The score is an authenticity score from 0 to 100 | the skill, Rules | the upstream, line 20 | 0-100 comprehensive rating |
| Six detection dimensions carry a weight | the skill, Rules | the upstream, line 34 | Detection Dimensions |
| The analysis runs at the level the fields unlock | the skill, Rules | the upstream, line 23 | More data = deeper insights |
| The levels are L1 to L4 | the skill, Rules | the upstream, line 25 | Progressive Analysis Levels |
| The high-risk reviews are flagged with their reasons | the skill, Rules | the upstream, line 22 | Mark high-risk reviews with explanations |
| Missing data is named with what it would unlock | the skill, Rules | the upstream, line 116 | Account Profile Analysis |
| The risk band is set by the score | this reference, the risk band | the upstream, line 49 | Reviews appear authentic |
| The rating distribution is compared against a natural distribution | this reference, the dimensions | the upstream, line 40 | Chi-square test vs natural distribution |
| The review set can be read from a paste, a JSON input or the live read | this reference, the levels | the upstream, line 56 | Paste Reviews |
| Never state that a review set is fake | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
| The sample size goes next to every signal | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
| A US listing is read from the 2023 archive, and the browser of the machine answers when the archive does not | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
| An empty read is not a product with no reviews | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Are the reviews on B0SOMEASIN01 real?",
                "expected_output": "Should read the review set and its fields, should score the six detection dimensions with their weights, should give the authenticity score out of 100 and the risk band, should flag the high-risk reviews with their reasons, should name the analysis level and what the missing fields would unlock, and should not call the review set fake.",
                "assertions": [
                    "Reads the review set and reports the sample size and the fields it carries",
                    "Scores the six detection dimensions with their weights and the numbers behind each",
                    "Gives the authenticity score out of 100 and the risk band",
                    "Flags the high-risk reviews with their reasons",
                    "Names the analysis level and what the missing fields would unlock",
                    "Does not call the review set fake",
                ],
                "reads": ["the review read"],
            },
            {
                "id": 2,
                "prompt": "Our rating jumped from 4.1 to 4.5 overnight. What happened?",
                "expected_output": "Should read the review set, should report the time clustering and the rating distribution with their numbers and the analysis level, should say what the read can and cannot settle, and should name the seller's own history as the comparison that settles it.",
                "assertions": [
                    "Reads the review set and states the analysis level",
                    "Reports the time clustering and the rating distribution with their numbers",
                    "Says what the read can and cannot settle",
                    "Names the seller's own history as the comparison that settles it",
                ],
                "reads": ["the review read"],
            },
        ],
        "scripts": [
            {
                "file": "authenticity.py",
                "kind": "wrapper",
                "command": "authenticity",
                "doc": "The review authenticity read of one ASIN.",
            },
        ],
    },
]
