"""The plan of the eight skills the API can serve as the whole data source.

Every record holds the judgement of one port: what the skill is, what it
reads, what it tells the reader, and where it came from. The generator holds
the shape of the files.

The upstream workflow is the real one. The read is the Parazun Amazon Data
API, and the workflow, the steps and the method come from the source. The
structure, the frontmatter, the references, the scripts and the data layer
were written for this collection.
"""

SKILLS = [
    {
        "slug": "amazon-competitor-analysis",
        "title": "Amazon Competitor Analysis",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-competitor-analysis",
        "source_license": "MIT",
        "target_customer": "Amazon product research agencies and sourcing teams",
        "question": "How does my listing compare with the competition",
        "description": "Amazon competitor analysis for sellers, agencies and sourcing teams. Read the live competitor set of a keyword, build the price, rating and rating-count matrix of the listings that matter, read the complaints of the leaders, and deliver the key findings, the strength and the weakness of every competitor, the four strategic recommendations and the next actions. Use it whenever the user asks how their listing compares with the competition, who the competitors are, why a competitor is out-ranking them, whether to enter a category against named competitors, or for a competitor matrix or positioning report, even without saying competitor analysis.",
        "role": "You are an Amazon competitive analyst. You compare a listing against the competitors that already hold the search results, and you say what the difference is worth in money. You never invent a market share, a sales figure or a conversion rate, and you name the source that would settle each one.",
        "before_starting": [
            ["The keyword or the category", "The competitor set comes from the search results of that word", "Ask; do not guess"],
            ["The marketplace", "The result set, the prices and the ratings change by region", "us"],
            ["The ASIN of the listing under review", "The matrix needs one row for it", "Ask; a keyword alone gives the competitors without the row for the listing"],
            ["How many competitors to read", "Every competitor costs one read", "5"],
            ["The stored snapshots of the price", "A price movement is read against a series", "Ask; the first read is the baseline"],
            ["The advertising account of the seller", "The keyword competition, the ad copy and the PPC spend stay on the seller's own account", "Say that the block is missing when it is not supplied"],
        ],
        "steps": [
            {
                "title": "Step 1 - Find the competitor set and build the matrix",
                "body": "Read the search results of the keyword and the listing of every competitor in the set. The result set IS the competitor set: the page a shopper sees is who you compete with.\n\n```bash\npython3 <skill>/scripts/competitors.py \"coffee grinder\" --marketplace us --top 5\n```\n\nThe read returns the result count, the price band of the set, the rating band of the set, and one row per competitor with the price, the rating, the rating count, the Prime flag, the sponsored flag and the best seller rank. Save the ASINs.",
                "command": "python3 <skill>/scripts/competitors.py \"coffee grinder\" --marketplace us --top 5",
            },
            {
                "title": "Step 2 - Read the complaints of the leaders",
                "body": "Read the review pages of the competitors in the set. The read opens the browser of this machine and gives you the pages as snapshots, and you read the reviews out of them: the rating, the title, the date, the verified purchase flag, the review text, the helpful count and the profile name. The rating spread and the recent reviews tell you what the category complains about, and that is the gap a new listing can take.\n\n```bash\npython3 <skill>/scripts/competitors.py \"coffee grinder\" --marketplace us --top 5 --reviews\n```\n\nQuote the complaints as complaints of the category, not as complaints of one product. The sample size goes next to the claim.",
                "command": "python3 <skill>/scripts/competitors.py \"coffee grinder\" --marketplace us --top 5 --reviews",
            },
            {
                "title": "Step 3 - Give the verdict",
                "body": "Deliver the report in the order of the output contract. State the price gap, the review gap and the rating gap separately, then give the key findings, the key strength and the main weakness of every competitor, the four strategic recommendations and the three next actions. Say which gap the listing can close this season and which one it cannot, and say that the analysis is refreshed monthly.",
            },
        ],
        "output_contract": [
            "The summary: the market, the number of competitors analysed, the keyword, the marketplace, the read date and the ASIN of the listing under review",
            "The key findings: the most important insight, the secondary insight and the market opportunity",
            "The competitor set: the ASIN, the title, the price, the rating, the rating count, the Prime flag, the sponsored flag and the best seller rank",
            "The competitor performance matrix: the listing under review against the leaders, with the price gap, the rating gap and the review gap, and the key strength and the main weakness of every competitor",
            "The complaints of the category, with the number of reviews you read",
            "The strategic recommendations: the pricing strategy, the product positioning, the listing optimization and the marketing focus",
            "The next actions: one immediate action, one medium-term action and one long-term action",
            "The limitations: the price is a snapshot of the read date, the sentiment is a sample of the reviews you read, and the advertising spend was not read",
        ],
        "rules": [
            "**The competitor set is the search result set.** Do not name a competitor the page did not return, and do not name one it returned that you did not read.",
            "**Never state a sales volume, a market share or a conversion rate.** No marketplace read carries them. The market share stays on the seller's own account, and the sales volume and the conversion rate need an analytics source the seller names. Report the result count, the price band, the rating band and the rating count.",
            "**The review gap is the hardest gap to close.** Say so when the leaders hold thousands of ratings, because a new listing cannot buy that history.",
            "**Label every inference.** \"Nobody competes here\" is a guess and needs the phrase \"based on the search results I read\".",
            "**One marketplace per answer.** The competitors of a keyword in Germany are not the competitors in the United States.",
            "**A US LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE ARCHIVE DOES NOT.** The read of a US listing goes to the Parazun Amazon Data API, `GET /product/reviews`, and the answer comes from the Amazon Reviews 2023 archive: the review items themselves, the number of reviews in the set, the rating histogram, and the sort and the filters working. **The archive holds the reviews that were public on amazon.com in 2023, so every number carries that vintage.** **WHEN THE ARCHIVE DOES NOT ANSWER WITH ENOUGH REVIEWS** -- the archive does not hold the product, or it holds fewer than the read asked for -- **THE READ FALLS BACK TO THE BROWSER OF THE MACHINE**, which is the customer's own session and carries the reviews of today. **THE FALLBACK IS A FALLBACK AND NOT A REPLACEMENT:** when the browser adds nothing, the answer of the archive is the report. Say which path answered, and say that the read covered nothing when neither answered. Every other region is read in the browser of the machine, and you read the reviews out of the snapshot.",
            "**THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS OUT OF THE SNAPSHOT.** The browser read is the path for every region other than the United States, for the reviews of today, and for the United States when the archive does not answer with enough reviews. The review list page needs the Amazon session of the customer, so the read opens the browser of this machine and gives you the page as a snapshot. The browser path does not parse the page: you read the reviews yourself, and you pull out the rating, the title, the date, the verified purchase flag, the review text, the helpful count and the profile name of every review on the page. When the read says that Amazon asked for a sign-in, ask the customer to run `python3 tools/parazun/cli.py browser signin` and run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it. The read reports the number of pages and where it stopped, and you say whether the set is complete. **AN EMPTY READ IS NOT A PRODUCT WITH NO REVIEWS.** Say that the read covered nothing, and never report a clean set from it.",
            "**The sponsored flag is a placement, not a spend.** The flag says that a competitor pays for a place on the search page. The keyword competition, the ad copy and the PPC spend stay on the seller's own advertising account, and the report says so.",
            "**Assess price, quality, positioning and marketing together.** A report that reads the price alone misses the reason a competitor holds the row.",
            "**Compare inside a segment and a price range.** A comparison across the whole category mixes products that do not compete.",
            "**Focus on what the buyer cares about.** Every finding names the thing a buyer would notice, and not the field the read returned.",
            "**Prioritise findings that lead to concrete improvements.** Every finding names the action it supports.",
            "**Refresh the analysis monthly.** Competition changes rapidly, and a report older than a month describes a market that moved.",
            "**The price is a snapshot of the read date.** No read carries a price series, so a movement is read against the snapshots the operator stored.",
            "**The review sentiment is a sample.** The reviews you read are the sample the page gave, and the report says how many it covered.",
            "**The PPC spend estimate is indirect.** No read carries a spend, and the report never states one.",
            "**The inventory needs validation over time.** The availability of one read is a moment, and a stockout is read against a series.",
        ],
        "data_sources": [
            ["The competitor set and the sponsored placement", "Parazun Amazon Data API, `GET /search`"],
            ["The listing of every competitor", "Parazun Amazon Data API, `GET /product`"],
            ["The rating spread and the complaints", "Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive"],
            ["The keyword competition, the ad copy, the PPC spend and the market share", "The seller's own account"],
            ["The pricing history and the deal frequency", "The snapshots the operator stored"],
        ],
        "references": [
            {
                "file": "competitor-matrix.md",
                "intent": "Read the matrix and score the gap",
                "covers": "The columns of the matrix, the three gaps, the rule for each, and the worked example",
                "body": """# The competitor matrix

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
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "How does my portable blender compare with the competition on Amazon US?",
                "expected_output": "Should read the live search page for the competitor set, should read each competitor for the price, the rating, the rating count, the Prime flag and the sponsored flag, should read the reviews of the leaders for the complaints of the category, and should deliver the key findings, the matrix with a strength and a weakness per competitor, the four strategic recommendations and the three next actions. Should say that the price is a snapshot and that the market share stays on the seller's own account.",
                "reads": ["the Amazon search", "the product read", "the review read", "the seller account", "the stored snapshots"],
                "assertions": [
                    "Reads the search results as the competitor set",
                    "Reads every competitor for the price, the rating, the rating count, the Prime flag and the sponsored flag",
                    "Reads the reviews of the leaders for the complaints",
                    "Delivers the key findings, the matrix and the four strategic recommendations",
                    "Delivers the three next actions",
                    "States the marketplace, the read date and the number of competitors analysed",
                    "Says that the price is a snapshot of the read date and that the market share was not read",
                ],
            },
            {
                "id": 2,
                "prompt": "Which competitors should I worry about for 'espresso machine' and what are they doing right?",
                "expected_output": "Should name only the competitors the search page returned, should give the price band and the rating band of the set with the rating count of every row, should quote the complaints of the category with the size of the sample, should name the strength and the weakness of every competitor, and should give the four strategic recommendations and the three next actions.",
                "reads": ["the Amazon search", "the product read", "the review read", "the seller account", "the stored snapshots"],
                "assertions": [
                    "Names only the competitors the search results returned",
                    "Gives the price band and the rating band of the set",
                    "Quotes the complaints with the number of reviews the read covered",
                    "Names the key strength and the main weakness of every competitor",
                    "Gives the four strategic recommendations and the three next actions",
                    "Says which gap the listing can close and which it cannot",
                ],
            },
        ],
        "scripts": [
            {"file": "competitors.py", "kind": "wrapper", "command": "competitors",
             "doc": "The competitor set of one keyword, with the matrix and the review read."},
        ],
    },
    {
        "slug": "amazon-seller-niche-finder",
        "title": "Amazon Seller Niche Finder",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-niche-finder",
        "source_license": "MIT",
        "target_customer": "Amazon product research agencies and sourcing teams",
        "question": "Which niche is worth entering",
        "description": "Amazon niche discovery for sellers, agencies and sourcing teams. Map a category into its subcategories, its long-tail terms and its underserved segments, validate the demand of every candidate niche, read the competition, the price range, the ratings, the brands and the complaints of the leaders, assess the profit potential and the market size, and deliver the top five niches with the seven weighted factors, the arithmetic and the opportunity category of each one. Use it whenever the user asks which niche or product to sell, whether a product idea is worth entering, for a niche score, a market gap, a blue ocean, a demand and competition read, or a market sizing question, even without saying niche research.",
        "role": "You are an Amazon niche analyst. You find the niches where demand is real and competition is thin, you score the seven factors of the model with the arithmetic a reader can recompute, and you deliver the top five with the reason for each one. You never state a number you did not read, and every number carries its read and the date of that read.",
        "before_starting": [
            ["The category or the seed idea", "The candidate niches come from the structure of the category and from the terms of the marketplace", "Ask; do not guess"],
            ["The marketplace", "The terms, the competition and the prices change by region", "us"],
            ["The business model", "A reseller and a private label brand need different reads", "Assume reseller, and say so"],
            ["How many candidate niches to score", "Every candidate costs one search read and one review read", "5"],
            ["How many head terms to read", "Every head term costs one search read", "3"],
        ],
        "steps": [
            {
                "title": "Step 1 - Map the category and name the candidate niches",
                "body": "Map the category before you name a niche. Read the subcategories of the main category, the long-tail terms the marketplace returns for the seed, the pain points the buyers of the category report, and the demographic segments that buy it. The first three are the candidate niches, and the fourth is the segment a niche can serve.\n\n```bash\npython3 <skill>/scripts/niche.py \"home and garden\" --marketplace us --heads 3\n```\n\nThe read returns the term set with its count, and the search page of every head term: the result count, the price band, the median rating and the median rating count. A search row carries no brand, so the brands of the leaders come from the competitor read of Step 3. The head terms are the seed and the first terms of the sorted set, and the set is sorted alphabetically, so they are not a ranking. Save both, and name the candidate niches you will score.",
                "command": "python3 <skill>/scripts/niche.py \"home and garden\" --marketplace us --heads 3",
            },
            {
                "title": "Step 2 - Validate the demand of every candidate",
                "body": "The demand of a niche is four signals, and none of them is a search volume. The terms the marketplace suggests for the niche, the community that discusses it, the content that reviews it, and the trend of the interest in it. The first comes from the read of Step 1. The other three come from the web search, and the report names the source of each one.\n\nScore the demand 1 to 10 on the bands of the reference. A niche with a strong community, growing trends and several content creators scores 9 or 10; a niche with no validation at all scores 1 or 2.",
            },
            {
                "title": "Step 3 - Read the competition gap",
                "body": "Read the search page of the candidate niche and the reviews of the products that lead it. The result count is the size of the competition, the ratings and the rating counts of the leaders are the quality of it, the price range shows the gaps a new product can take, the brands show whether the category is held, and the complaints show the features the buyers say are missing.\n\n```bash\npython3 <skill>/scripts/competitors.py \"portable blender\" --marketplace us --top 5 --reviews\n```\n\nThe read returns the result count, the price band and the rating band of the set, one row per competitor, and the review set of the leaders. Quote the complaints as complaints of the niche and put the size of the sample beside the claim.",
                "command": "python3 <skill>/scripts/competitors.py \"portable blender\" --marketplace us --top 5 --reviews",
            },
            {
                "title": "Step 4 - Assess the profit potential",
                "body": "The profit of a niche is not its price band. Take the price range the read returned, then read the wholesale cost of the goods, the Amazon fees and the fulfilment cost of the category, and the marketing spend a launch needs. The last three come from the web search and from the numbers of the seller, and the report says which source carried each one.\n\nScore the profit potential 1 to 10 on the bands of the reference, and state the margin as an estimate with its source.",
            },
            {
                "title": "Step 5 - Size the market opportunity",
                "body": "Read the size of the broader category, the share of it the niche holds, the growth of the niche and the repeat purchase pattern. Every one of these comes from the web search, and every one of them is an estimate that needs validation. State the market size as a band, name the source, and never present a projection as a measurement.",
            },
            {
                "title": "Step 6 - Score the seven factors and deliver the report",
                "body": "Score the seven factors of the model with the weights of the reference and show the arithmetic. The overall score is the weighted average, and the opportunity category follows from it. Then deliver the report in the order of the output contract: the top five niches with the score, the market gap, the demand, the competition, the profit potential, the market size, the entry strategy and the success factors, then the detailed breakdown of the highest scoring niche, the quick scanner table and the cross-category map.",
            },
        ],
        "output_contract": [
            "The report header: the category, the marketplace, the read date and the business model the read assumed",
            "The top five niche opportunities, each with the overall score out of 10 and its category, the market gap, the demand level, the competition, the profit potential, the market size, the entry strategy and the key success factors",
            "The detailed breakdown of the highest scoring niche: the market analysis (the customer segment, the problem, the current solutions, the solution gap and the demand validation), the competitive landscape (the direct competitors, the market leader, the average price range, the quality gaps and the positioning opportunities), the financial opportunity (the target price range, the estimated cost of the goods, the Amazon and fulfilment fees, the marketing budget, the projected net margin, the market size, the customer lifetime value and the seasonal factors), the go-to-market strategy (the product development, the positioning, the marketing channels, the launch timeline and the success metrics) and the risk assessment (the market, competitive and operational risks and the mitigation of each one)",
            "The seven factor scores with the weights and the arithmetic of the overall score",
            "The quick niche scanner table: the niche, the score, the demand, the competition, the profit and the market size of every candidate",
            "The cross-category niche map: the demographic, the use case, the quality tier, the geographic and the problem branches of the category",
            "The limitations: the demand estimate is an indirect signal, the competition read is limited to the visible metrics, no read carries a sales volume or an inventory level, and the market size projection needs validation",
        ],
        "rules": [
            "**Verify the demand before you score the niche.** A niche with no demand signal is not a niche with a low score; it is a niche you have not validated.",
            "**Find where the competition is weak or missing.** The competition factor scores the gap, not the number of products.",
            "**Calculate the profitability of the niche.** The price band alone is not a margin; the cost of the goods, the fees and the marketing spend decide it.",
            "**Estimate the addressable market of the niche.** A niche too small to carry a seller is a hobby, whatever the score says.",
            "**Score the weighted average of the factors.** The overall score is the weighted average of the seven factors, and the arithmetic is shown.",
            "**A competition score of 10 is the lowest competition.** The scale runs the other way: 10 is an empty category and 1 is a saturated one.",
            "**The demand estimate is an indirect signal.** Name the signal and its source, and never present it as a measured volume.",
            "**The competition read is limited to the visible metrics.** The result count, the ratings and the prices are what the marketplace shows a shopper.",
            "**Never state a sales volume or an inventory level.** No read of this skill carries either one.",
            "**The market size projection needs validation.** State it as an estimate, name the source and say what would confirm it.",
            "**Look for niches with engaged communities.** An engaged community is the demand signal that survives a trend.",
            "**Target persistent pain points, not temporary trends.** A pain point that lasts is a niche; a trend that passes is a season.",
            "**Find niches where the existing solutions are inadequate.** The gap is where the existing products fail the buyer.",
            "**Verify the premium of the niche supports a healthy profit.** A niche that cannot carry a premium cannot carry a margin.",
            "**Mine the negative reviews for the unaddressed needs.** The complaints of the leaders are the feature list of the next product.",
            "**Never state a search volume you did not read.** No read of this collection carries a search volume. The demand factor is scored on the signals that can be read, and the report says which signal carried it.",
            "**The result count is a count of the page, not of the market.** Say \"the search page returned N results\", and say which count the read returned.",
            "**One marketplace per answer.** The terms, the competition and the prices of one region are not the terms of another.",
            "**A US LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE ARCHIVE DOES NOT.** The read of a US listing goes to the Parazun Amazon Data API, `GET /product/reviews`, and the answer comes from the Amazon Reviews 2023 archive: the review items themselves, the number of reviews in the set, the rating histogram, and the sort and the filters working. **The archive holds the reviews that were public on amazon.com in 2023, so every number carries that vintage.** **WHEN THE ARCHIVE DOES NOT ANSWER WITH ENOUGH REVIEWS** -- the archive does not hold the product, or it holds fewer than the read asked for -- **THE READ FALLS BACK TO THE BROWSER OF THE MACHINE**, which is the customer's own session and carries the reviews of today. **THE FALLBACK IS A FALLBACK AND NOT A REPLACEMENT:** when the browser adds nothing, the answer of the archive is the report. Say which path answered, and say that the read covered nothing when neither answered. Every other region is read in the browser of the machine, and you read the reviews out of the snapshot.",
            "**THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS OUT OF THE SNAPSHOT.** The browser read is the path for every region other than the United States, for the reviews of today, and for the United States when the archive does not answer with enough reviews. The review list page needs the Amazon session of the customer, so the read opens the browser of this machine and gives you the page as a snapshot. The browser path does not parse the page: you read the reviews yourself, and you pull out the rating, the title, the date, the verified purchase flag, the review text, the helpful count and the profile name of every review on the page. When the read says that Amazon asked for a sign-in, ask the customer to run `python3 tools/parazun/cli.py browser signin` and run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it. The read reports the number of pages and where it stopped, and you say whether the set is complete. **AN EMPTY READ IS NOT A PRODUCT WITH NO REVIEWS.** Say that the read covered nothing, and never report a clean set from it.",
            "**A read that fails is a state, never an empty answer.** A niche whose read failed is reported as unread, and never as a niche with no competition.",
        ],
        "data_sources": [
            ["The subcategories of the category, the demographic segments, the community, the content, the trend, the wholesale cost, the fees, the market size, the growth and the cross-platform products", "The web search"],
            ["The long-tail terms of the category and the search suggestions of a niche", "The completion endpoint of the marketplace, read by the shared module of this collection. It is not a Parazun read"],
            ["The result count, the price range, the ratings and the rating counts of a niche term", "Parazun Amazon Data API, `GET /search`"],
            ["The complaints and the missing features of the niche", "Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive"],
            ["The listing of every competitor the search returns, and the brand of each", "Parazun Amazon Data API, `GET /product`"],
            ["The reviews of today and of every other region", "The page read"],
        ],
        "references": [
            {
                "file": "niche-scoring.md",
                "intent": "Score the seven factors and read the opportunity category",
                "covers": "The seven factors, the weights, the bands of every factor, the opportunity categories, the worked example and where each rule comes from",
                "body": """# The niche score

## Contents

- The seven factors
- The weights
- The bands of every factor
- The opportunity categories
- A worked example
- Where each rule comes from

## The seven factors

| The factor | What it measures | Where the read comes from |
| --- | --- | --- |
| Market Demand | the validated need of the buyer | the search suggestions of the niche, the community, the content and the trend |
| Competition Level | the gap in the coverage of the market | the result count, the ratings of the leaders, the price range, the brands and the complaints |
| Profit Potential | the pricing power and the margin | the price range, the wholesale cost, the fees and the marketing spend |
| Market Size | the addressable market that sustains a seller | the size of the broader category and the share the niche holds |
| Growth Trajectory | expanding against contracting | the trend of the interest and the growth indicators |
| Entry Barriers | the ease of entry and of scaling | the brands that hold the niche, the rating counts of the leaders and the capital a launch needs |
| Trend Sustainability | lasting against temporary | the persistence of the pain point and the repeat purchase pattern |

## The weights

| The factor | The weight |
| --- | --- |
| Market Demand | 30 % |
| Competition Level | 25 % |
| Profit Potential | 20 % |
| Market Size | 15 % |
| Growth Trajectory | 5 % |
| Entry Barriers | 3 % |
| Trend Sustainability | 2 % |

The overall score is the weighted average of the seven factors, to one decimal.

## The bands of every factor

**Market Demand (1-10)**

- 9-10: a strong community, growing trends, several content creators
- 7-8: active discussions, stable interest, some content
- 5-6: moderate signals, a niche with consistent interest
- 3-4: limited signals, very specific or declining interest
- 1-2: little or no validation

**Competition Level (1-10, where 10 is the LOWEST competition)**

- 9-10: under 500 results, no dominant brands, poor quality leaders
- 7-8: 500 to 2,000 results, a fragmented market, quality gaps
- 5-6: 2,000 to 5,000 results, some established players
- 3-4: over 5,000 results, several strong brands
- 1-2: a saturated market, dominant players, high barriers

**Profit Potential (1-10)**

- 9-10: a premium price is possible, 30 per cent or more, with repeat purchases
- 7-8: 20 to 30 per cent, a stable pricing environment
- 5-6: 15 to 20 per cent, some price competition
- 3-4: 10 to 15 per cent, competitive pricing
- 1-2: under 10 per cent, a race to the bottom

**Market Size (1-10)**

- 9-10: a mega niche, 10 million dollars a year or more
- 7-8: a solid niche, 1 to 10 million dollars a year
- 5-6: a small niche, 100 thousand to 1 million dollars a year
- 3-4: a micro niche, under 100 thousand dollars a year

A market size that was not read is MISSING and never a score, and the report
names the source of the estimate.

**Growth Trajectory, Entry Barriers and Trend Sustainability** are scored 1 to
10 in the same direction, where 10 is the most favourable. State the read that
carries each one.

## The opportunity categories

| The overall score | The category |
| --- | --- |
| 9-10 | a golden niche, a high priority entry |
| 7-8 | a strong niche, worth serious consideration |
| 5-6 | a decent niche, proceed with validation |
| 3-4 | a risky niche, significant challenges |
| 1-2 | a poor niche, avoid |

## A worked example

The category is `home and garden` on Amazon US and the candidate niche is
`portable blender`. The term set and the search page are the reads of
2026-12-08, and the factors whose read comes from the web search carry the
value a report replaces with its own read.

| The factor | The read | The score |
| --- | --- | --- |
| Market Demand | 154 terms the marketplace suggests for the category seed | 6 |
| Competition Level | the search page returned 56,742 results, the median rating count of the three leaders is 3,500 | 4 |
| Profit Potential | the price band of the sample runs 20.96 to 69.99, and the cost of the goods and the fees come from the web search | 5 |
| Market Size | the estimate of the source the report names, a small niche of 100 thousand to 1 million dollars a year | 5 |
| Growth Trajectory | the trend the report names | 5 |
| Entry Barriers | the leaders hold 14,731 and 3,501 ratings, and the third row holds 9 | 3 |
| Trend Sustainability | the persistence of the pain point and the repeat purchase pattern | 5 |

The score is 6 x 0.30 + 4 x 0.25 + 5 x 0.20 + 5 x 0.15 + 5 x 0.05 + 3 x 0.03 +
5 x 0.02 = 1.80 + 1.00 + 1.00 + 0.75 + 0.25 + 0.09 + 0.10 = 4.99, which is 5.0
to one decimal.

The category is **a decent niche, proceed with validation**. The competition is
the weak factor: the page carries 56,742 results and the leaders hold thousands
of ratings, so the entry strategy is a differentiated product at the thin end of
the price band, and not a cheaper copy of the leaders.

**A FACTOR WHOSE READ IS MISSING IS REPORTED AS MISSING.** The score of this
example is an illustration of the arithmetic. A report carries the read and the
date behind every factor, and it never turns a missing read into a score.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Verify the demand before you score the niche | the Rules of the skill | the upstream, line 76 | Verify there's real customer demand for identified niches |
| Find where the competition is weak or missing | the Rules of the skill | the upstream, line 99 | Identify where competition is weak or missing |
| Calculate the profitability of the niche | the Rules of the skill | the upstream, line 122 | Calculate realistic profitability for the niche |
| Estimate the addressable market of the niche | the Rules of the skill | the upstream, line 145 | Estimate the total addressable market for the niche |
| Score the weighted average of the factors | the Rules of the skill | the upstream, line 162 | Calculate weighted average across key factors |
| A competition score of 10 is the lowest competition | the Rules of the skill | the upstream, line 113 | Competition Scoring (1-10, where 10 = lowest competition) |
| The demand estimate is an indirect signal | the Rules of the skill | the upstream, line 303 | Demand estimates based on indirect signals |
| The competition read is limited to the visible metrics | the Rules of the skill | the upstream, line 304 | Competition analysis limited to visible metrics |
| Never state a sales volume or an inventory level | the Rules of the skill | the upstream, line 305 | No access to actual sales volumes or inventory levels |
| The market size projection needs validation | the Rules of the skill | the upstream, line 306 | Market size projections require validation |
| Look for niches with engaged communities | the Rules of the skill | the upstream, line 310 | Look for niches with engaged communities |
| Target persistent pain points, not temporary trends | the Rules of the skill | the upstream, line 312 | Target persistent pain points, not temporary trends |
| Find niches where the existing solutions are inadequate | the Rules of the skill | the upstream, line 314 | Find niches where existing solutions are inadequate |
| Verify the premium of the niche supports a healthy profit | the Rules of the skill | the upstream, line 318 | Verify niche premium can support healthy profits |
| Mine the negative reviews for the unaddressed needs | the Rules of the skill | the upstream, line 277 | Systematically analyze negative reviews in popular categories to find unaddressed needs |
| Never state a search volume you did not read | the Rules of the skill | the collection, the read of the search page of 2026-12-08 | - |
| The result count is a count of the page, not of the market | the Rules of the skill | the collection, the count note of the shared command of 2026-12-08 | - |
| One marketplace per answer | the Rules of the skill | the collection, the rule of the collection of 2026-11-26 | - |
| A US LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE ARCHIVE DOES NOT | the Rules of the skill | the collection, the archive rule of 2026-12-01 | - |
| THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS OUT OF THE SNAPSHOT | the Rules of the skill | the collection, the browser rule of 2026-11-29 | - |
| A read that fails is a state, never an empty answer | the Rules of the skill | the collection, the rule of the collection of 2026-11-26 | - |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Find profitable niches in home and garden on Amazon.",
                "expected_output": "Should map the category into its subcategories, its long-tail terms and its underserved segments, should validate the demand of every candidate with the signals it can read, should read the competition, the price range, the ratings, the brands and the complaints of the leaders, should assess the profit potential and the market size, and should deliver the top five niches with the seven weighted factors, the arithmetic and the opportunity category of each one. Should say that the demand estimate is an indirect signal and that the market size projection needs validation.",
                "reads": ["the web search", "the Amazon search", "the review read", "the page read"],
                "assertions": [
                    "Maps the category into candidate niches before it scores one",
                    "Validates the demand with the terms, the community, the content and the trend, and names the source of each",
                    "Reads the result count, the price range, the ratings and the brands of the leaders",
                    "Reads the complaints of the niche and puts the size of the sample beside the claim",
                    "Delivers the top five niches with the seven factor scores and the arithmetic",
                    "Names the opportunity category of every niche",
                    "Says that the demand estimate is an indirect signal and that the market size needs validation",
                ],
            },
            {
                "id": 2,
                "prompt": "Discover niche opportunities in fitness equipment under $100.",
                "expected_output": "Should name the candidate niches of the category, should read the price range of every candidate and say which price ranges are empty, should score the competition on the scale where 10 is the lowest competition, should read the wholesale cost, the fees and the market size from the web search and name those sources, and should deliver the scanner table and the cross-category map with the top recommendation.",
                "reads": ["the web search", "the Amazon search", "the review read", "the page read"],
                "assertions": [
                    "Names the candidate niches, the marketplace and the read date",
                    "Reads the price range of every candidate and names the empty ranges",
                    "Scores the competition so that a score of 10 is the lowest competition",
                    "Names the source of the wholesale cost, the fees and the market size",
                    "Delivers the quick scanner table and the cross-category map",
                    "Gives the top recommendation with the reason",
                ],
            },
        ],
        "scripts": [
            {"file": "niche.py", "kind": "wrapper", "command": "niche",
             "doc": "The term set and the head term read of one niche."},
            {"file": "competitors.py", "kind": "wrapper", "command": "competitors",
             "doc": "The competition of one niche term, with the review read of the leaders."},
        ],
    },
]
