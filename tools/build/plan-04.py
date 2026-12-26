"""The plan of the last eight skills the API can serve in part."""

SKILLS = [
    {
        "slug": "amazon-rank-tracker",
        "title": "Amazon Rank Tracker",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-rank-tracker",
        "source_license": "MIT",
        "target_customer": "Amazon advertising teams",
        "question": "How did the rank of my product move",
        "description": "Amazon product rank tracking for sellers and agencies. Read the live listing of the product and the search page of its term, record the best seller rank and the position in the results, compare with the stored read, and deliver the rank tracker report of the upstream with its overview, its keyword table, its correlation factors, its competitive table, its trends, its improvement strategy, its alerts and its ROI. Use it whenever the user asks why the rank of their product changed, to track the best seller rank over time, or for a rank tracker or rank movement report, even without saying rank tracker.",
        "role": "You are an Amazon rank tracker and market analyst. You read the best seller rank of the listing and the search position of the term, compare with the seller's stored read, and deliver the report blocks of the upstream. You never report a movement you did not read twice.",
        "before_starting": [
            ["The ASIN and the term", "A rank is a rank inside a result set", "Ask; do not guess"],
            ["The marketplace", "The ranks are per region and per category", "us"],
            ["The stored read", "A movement needs two reads", "Ask; report the current state only"],
            [
                "The business data",
                "The CVR, the CTR, the sales velocity and the account health are the seller's own",
                "Ask; never state them as fact",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the current rank of both kinds",
                "body": """Read the listing for the best seller rank and the category, and the search page of the term for the position in the results.

```bash
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us
```

```bash
python3 <skill>/scripts/landscape.py "glass kettle" --marketplace us
```

The two numbers are different ranks, and the report keeps them apart: the best seller rank is a rank in a category, and the position is a rank in a result set.

**THE TWO RANKS MOVE FOR DIFFERENT REASONS.** The search position moves with the competition and the advertising of the sellers around the product. The best seller rank moves with the sales of the product inside its category.""",
                "command": "python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us",
            },
            {
                "title": "Step 2 - Compare with the stored read and correlate the factors",
                "body": "Compare with the stored read and classify the moves into the improved, the declined and the stable. Then fill the correlation blocks of `references/rank-report.md`: the content factors, the performance factors, the customer satisfaction and the authority, with a factor the read does not carry stated as not acquired.",
            },
            {
                "title": "Step 3 - Deliver the report and the action plan",
                "body": "Deliver the blocks in the order of the output contract: the overview, the keyword table, the correlation, the competitive analysis, the trends, the improvement strategy with its three priority areas, the alerts, the advanced analytics and the ROI.",
            },
        ],
        "output_contract": [
            "The header: the ASIN, the tracking period, the keywords monitored and the current average position",
            "The two ranks kept apart: the best seller rank and the search position, and the statement that the two ranks move for different reasons",
            "The overview: the portfolio summary, the position distribution over the five bands and the traffic impact correlation",
            "The keyword table and the change analysis with the success and risk factors",
            "The correlation blocks: the content, the performance, the satisfaction and the authority",
            "The competitive table and the gaps and the defensive and offensive strategies",
            "The trends: the six month evolution, the seasonal pattern and the algorithm impact",
            "The improvement strategy over the three priority areas, the daily alerts, the weekly and monthly reviews, the advanced analytics and the ROI",
        ],
        "rules": [
            "**The report opens with the ASIN, the tracking period, the keywords and the average position.**",
            "**The overview counts the page 1 keywords and the top 3 keywords.**",
            "**The position distribution has five bands.** Position 1 to 3, 4 to 10, 11 to 20, 21 and lower, and not ranking.",
            "**The keyword table carries the current, the previous, the change, the volume, the traffic share and the business impact.**",
            "**The correlation covers the content, the performance, the satisfaction and the authority.**",
            "**The competitor table carries the shared keywords and the ranking overlap.**",
            "**The strategy has three priority areas.** The high impact improvement, the growth opportunity and the new keyword expansion.",
            "**The daily alert fires on a move of 5 positions or more and a page move.**",
            "**The monthly review carries the ROI and the algorithm adaptation.**",
            "**The best seller rank and the search position are kept apart.**",
            "**The history is the seller's own store.**",
        ],
        "data_sources": [
            ["The best seller rank, the category and the listing", "Parazun Amazon Data API, `GET /product`"],
            [
                "The position of the product for a term and the competitor rows",
                "Parazun Amazon Data API, `GET /search`",
            ],
            [
                "The business data: the CVR, the CTR, the sales velocity and the account health",
                "The seller's own account",
            ],
            ["The previous read the seller keeps", "The snapshots the operator stored"],
        ],
        "references": [
            {
                "file": "rank-report.md",
                "intent": "The report blocks, the correlation factors, the alerts and the provenance",
                "covers": "The ten report blocks, the position bands, the correlation families, the improvement strategy, the alert framework and the rule table",
                "body": """# The report blocks, the correlation factors and the alert framework

## Contents

- The blocks of the report
- The position distribution and the traffic block
- The correlation blocks
- The improvement strategy and the alerts
- The rule table

## The blocks of the report

| The block | What it holds |
| --- | --- |
| the header | the ASIN, the tracking period, the keywords monitored and the current average position |
| the current ranking performance overview | the portfolio summary (the total, the page 1 count and share, the top 3 count, the average position and the trend), the position distribution and the traffic impact correlation |
| the detailed keyword ranking analysis | the priority keyword table, the improved, declined and stable lists with the success and risk factors |
| the ranking factors and the performance correlation | the content, the performance, the customer satisfaction and the authority factors |
| the competitive analysis | the competitor table, the keyword gaps and vulnerabilities, and the defensive and offensive strategies |
| the historical trends | the 6-month evolution, the seasonal pattern and the algorithm update impact |
| the improvement strategy | the three priority areas with the strategy, the timeline, the success probability and the ROI projection |
| the monitoring and the alerts | the daily alerts, the weekly report and the monthly review |
| the advanced analytics | the performance drivers, the predictive models and the strategic planning |
| the ROI analysis | the investment analysis and the returns |

## The position distribution and the traffic block

The distribution of the upstream counts the keywords at position 1 to 3, at 4
to 10, at 11 to 20, at 21 and lower, and the keywords that do not rank. The
traffic block names the estimated monthly clicks, the traffic value against
the PPC cost, the conversion impact and the revenue attribution.

## The correlation blocks

| The family | The factors |
| --- | --- |
| the content | the title optimisation, the content relevance, the category accuracy and the indexing health, each scored out of 10 |
| the performance | the conversion rate against the category benchmark, the click-through rate, the session duration and the sales velocity |
| the customer satisfaction | the review score with its count, the review velocity, the return rate and the questions answered |
| the authority | the account health out of 100, the inventory management out of 10 and the brand authority out of 10 |

A factor the read does not carry is stated as not acquired and never as a
zero.

## The improvement strategy and the alerts

| The priority area | The move |
| --- | --- |
| the high impact improvement | a keyword at position 4 to 10 to the top 3 |
| the growth opportunity | a keyword at position 11 to 20 to the page 1 |
| the new keyword expansion | a keyword that does not rank to the top 20 |

Each area names the strategy, the timeline, the success probability and the
ROI projection.

**THE DAILY ALERTS:** a move of 5 positions or more on a priority keyword, the
page movement (a keyword moving between the page 1, 2 and 3), a new keyword
that enters the top 100, and a competitor move that affects the position.

**THE WEEKLY REPORT** carries the portfolio summary, the competitor movement,
the optimisation impact and the recommendations. **THE MONTHLY REVIEW** carries
the ROI, the competitive position, the algorithm adaptation and the strategy
refinement.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The report opens with the ASIN, the tracking period, the keywords and the average position | the skill, Rules | the upstream, line 87 | Current Average Position |
| The overview counts the page 1 keywords and the top 3 keywords | the skill, Rules | the upstream, line 93 | Page 1 Rankings |
| The position distribution has five bands | the skill, Rules | the upstream, line 99 | Ranking Position Distribution |
| The keyword table carries the current, the previous, the change, the volume, the traffic share and the business impact | the skill, Rules | the upstream, line 118 | Traffic Share |
| The correlation covers the content, the performance, the satisfaction and the authority | the skill, Rules | the upstream, line 145 | Title Optimization Score |
| The competitor table carries the shared keywords and the ranking overlap | the skill, Rules | the upstream, line 172 | Ranking Overlap |
| The strategy has three priority areas | the skill, Rules | the upstream, line 229 | High-Impact Improvements |
| The daily alert fires on a move of 5 positions or more and a page move | the skill, Rules | the upstream, line 252 | Major Position Changes |
| The monthly review carries the ROI and the algorithm adaptation | the skill, Rules | the upstream, line 263 | Monthly Strategic Reviews |
| The best seller rank and the search position are kept apart | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The history is the seller's own store | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
""",
            },
            {
                "file": "rank-movement.md",
                "intent": "Read the two ranks and judge the movement",
                "covers": "The two ranks, the rules of a movement, the causes to check, and the worked example",
                "body": """# The rank movement

## Contents

- The two ranks
- The rules of a movement
- The causes to check
- A worked example

## The two ranks

| The rank | It is a rank in | It is read from |
| --- | --- | --- |
| The best seller rank | The category | `GET /product` |
| The search position | The result set of a term | `GET /search` |

**THE TWO RANKS MOVE FOR DIFFERENT REASONS.** The search position moves with
the competition and the advertising of the sellers around the product. The
best seller rank moves with the sales of the product inside its category.
A product that holds its position and loses its category rank has lost
category demand, not search visibility.

## The rules of a movement

1. **Two reads, two dates.**
2. **The same category for the best seller rank**, and the same term and
   marketplace for the position.
3. **A movement inside a wide set is small.** A drop of three places in a
   set of 20,000 is noise; a drop of three places in a set of 300 is a
   quarter of the second page.
4. **The position that leaves the result set is a stronger event than a
   drop.** Say "left the first page".
5. **The result count travels with the position.** The count changes, and the
   band of the position changes with it.

## The causes to check

The read does not carry the cause. It carries the number, and the seller
checks the cause in the account.

| The cause | Where the seller checks it |
| --- | --- |
| The stock ran out | The inventory of the seller |
| The price moved | The price history of the seller |
| The advertising stopped | The campaigns of the seller |
| A competitor entered | The search page, on the next read |
| The rating fell | The reviews, on the next read |

## A worked example

The stored read is from the 2026-11-20 and the new read is from the
2026-11-26.

| The rank | The old value | The new value | The movement |
| --- | --- | --- | --- |
| The best seller rank | 42 in Home and Kitchen | 47 in Home and Kitchen | down five places |
| The search position | 6 of 2,400 | 6 of 2,480 | no movement |

The best seller rank moved and the search position did not. The cause to
check is the demand inside the category, and the seller checks the stock and
the price of the account. The report says that the position held, so the
search visibility is not the problem.""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Track the rank of B0YOURPRODUCT on Amazon US and tell me what moved.",
                "expected_output": "Should read the listing and the search page, should keep the best seller rank and the search position apart, should compare with the stored read and name both dates, should deliver the overview, the keyword table and the correlation blocks, and should name the causes the seller has to check.",
                "assertions": [
                    "Reads the listing and the search page",
                    "Keeps the best seller rank and the search position apart",
                    "Compares with the stored read and names both dates",
                    "Delivers the overview and the keyword table with the position distribution bands",
                    "Names the factors the seller has to check",
                ],
                "files": [],
                "reads": ["the product read", "the Amazon search", "the stored snapshots"],
            },
            {
                "id": 2,
                "prompt": "My best seller rank is falling but I still rank on page one for my term.",
                "expected_output": "Should read both ranks, should say that the two ranks move for different reasons, should report the category demand as the thing to check, and should state the read date.",
                "assertions": [
                    "Reads both ranks",
                    "Says that the two ranks move for different reasons",
                    "Reports the factors to check",
                    "States the read date",
                ],
                "files": [],
                "reads": ["the product read", "the Amazon search"],
            },
        ],
        "scripts": [
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The best seller rank and the category of the product.",
            },
            {
                "file": "landscape.py",
                "kind": "wrapper",
                "command": "landscape",
                "doc": "The position of the product in the result set.",
            },
        ],
    },
    {
        "slug": "amazon-fba-calculator",
        "title": "Amazon FBA Calculator",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-fba-calculator",
        "source_license": "MIT",
        "target_customer": "Amazon finance and profit teams",
        "question": "What does this product cost to sell on FBA",
        "description": "Amazon FBA calculator, the complete fee breakdown and the profit analysis of one unit. Read the listing or take the measurements, classify the unit into the 2024 size tier, compute the fulfilment fee, the monthly and the long-term storage fee, the referral fee and the removal fee, and deliver the fee breakdown, the gross and net margin, the ROI and the optimisation suggestions. Use it when the user asks what the FBA fees are for a product, for the size tier of a unit, for the break-even price, or for the profit and the margin of an FBA product.",
        "role": "You are an Amazon FBA cost analyst. You take the measurements and the prices, classify the unit into the size tier, compute every fee line with the rate and its year, and deliver the profit metrics and the optimisation suggestions.",
        "before_starting": [
            [
                "The ASIN, or the dimensions and the weight",
                "The tier needs the measurements of the unit",
                "Ask; the listing gives them when there is an ASIN",
            ],
            ["The marketplace", "The programme and the rates are per region", "us"],
            [
                "The selling price, the product cost and the inbound shipping",
                "The profit and the ROI need them",
                "Ask; never invent a cost",
            ],
            ["The category", "The referral rate is the category rate", "Ask"],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the measurements",
                "body": """Read the listing. The package dimensions and the weight of the product decide the size tier, and the read carries them.

```bash
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us
```

Save the dimensions and the weight. Every number after this is arithmetic on those two.""",
                "command": "python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us",
            },
            {
                "title": "Step 2 - Classify the tier and compute every fee line",
                "body": "Read `references/fee-tiers.md`: the six size tiers, the 2024 fulfilment fees, the monthly and the peak storage rates, the long-term storage fee, the referral rates and the removal fees. Compute the billable weight as the greater of the unit weight and the dimensional weight, classify the tier, then compute the fulfilment fee, the storage fee for the month and the season, the long-term storage fee where the age applies, the referral fee on the selling price, and the removal fee where it applies.",
            },
            {
                "title": "Step 3 - Deliver the fee breakdown, the profit metrics and the suggestions",
                "body": "Deliver the tier with the measurement that decided it, the fee table with the rate and the year of each line, the gross margin, the net margin and the ROI from the seller's own cost, and the optimisation suggestions on the size, the weight and the inventory. State in one sentence that the package decides the tier: the tier is the tier of the package the listing reports, and not of the product inside it.",
            },
        ],
        "output_contract": [
            "The size tier classification, with the measurement that decided it",
            "The fee breakdown table: the fulfilment fee, the monthly storage fee, the long-term storage fee, the referral fee, the removal fee and the total, each with its rate and its year",
            "The profit metrics: the gross margin, the net margin and the ROI",
            "The optimisation suggestions: the size, the weight and the inventory levers",
        ],
        "rules": [
            "**The tier is decided by the weight and the dimensions.**",
            "**The fulfilment fee is the 2024 rate of the tier.**",
            "**The storage fee is monthly and changes in the peak season.**",
            "**The long-term storage fee starts at 271 days.**",
            "**The referral fee is the category rate.**",
            "**The profit metrics are the gross margin, the net margin and the ROI.**",
            "**The optimisation suggestions cover the size, the weight and the inventory.**",
            "**The rates carry their year.** The tables are the 2024 rates of the upstream, and a rate the seller supplies replaces the table with its own year.",
            "**The profit needs the cost of the goods.** Never state a profit without the seller's cost.",
        ],
        "data_sources": [
            ["The dimensions and the weight of the product", "Parazun Amazon Data API, `GET /product`"],
            ["The category of the product", "Parazun Amazon Data API, `GET /product`"],
            [
                "The fee schedule of the year",
                "The registration of the seller, and the rate table of the reference",
            ],
            [
                "The cost of the goods and the inbound shipping",
                "The seller's own account",
            ],
        ],
        "references": [
            {
                "file": "fee-tiers.md",
                "intent": "The size tiers, the 2024 rate tables, the output blocks and the provenance",
                "covers": "The six size tiers, the fulfilment, storage, long-term, referral and removal fee tables, the output blocks and the rule table",
                "body": """# The size tiers, the 2024 rate tables and the output blocks

## Contents

- The size tiers
- The fulfilment fee
- The storage fees
- The referral and the removal fees
- The output blocks
- Where each rule comes from

## The size tiers

| The tier | The max weight | The max dimensions |
| --- | --- | --- |
| Small Standard | 1 lb | 15 x 12 x 0.75 inches |
| Large Standard | 20 lb | 18 x 14 x 8 inches |
| Small Oversize | 70 lb | 60 x 30 inches |
| Medium Oversize | 150 lb | the length plus the girth of 108 inches or less |
| Large Oversize | 150 lb | the length plus the girth of 165 inches or less |
| Special Oversize | over 150 lb | over 165 inches |

The billable weight is the greater of the unit weight and the dimensional
weight; the girth is the two short sides twice, and the length plus the girth
is the measure of the oversize tiers.

**THE SIDES ARE COMPARED BY THEIR ROLE.** Sort the three sides of the package
from the longest to the shortest: the longest side is the length, the middle
side is the width and the shortest side is the height. A limit of the table is
then read by those roles and never by the order the listing gives them, so
18 x 14 x 8 inches means the longest side 18 inches or less, the middle side 14
inches or less and the shortest side 8 inches or less. Apply that reading to
every row of the table.

## The fulfilment fee

The 2024 rates of the upstream's own calculator:

| The tier | The fee |
| --- | --- |
| Small Standard | 3.22 plus 0.08 per ounce above 4 ounces, to 16 ounces |
| Large Standard | 3.86 up to 4 ounces, 4.08 to 8, 4.24 to 12, 4.75 to 16, 5.40 to 32, 6.10 to 48, and 6.10 plus 0.38 per pound above 3 pounds to 20 pounds |
| Small Oversize | 9.73 plus 0.42 per pound above 1 pound |
| Medium Oversize | 19.05 plus 0.42 per pound above 1 pound |
| Large Oversize | 89.98 plus 0.83 per pound above 90 pounds |
| Special Oversize | 158.49 plus 0.83 per pound above 90 pounds |

## The storage fees

| The tier | The standard month (Jan to Sep) | The peak month (Oct to Dec) |
| --- | --- | --- |
| Small Standard and Large Standard | 0.78 per cubic foot | 2.40 per cubic foot |
| Small, Medium, Large and Special Oversize | 0.56 per cubic foot | 1.40 per cubic foot |

The long-term storage fee: 1.50 per cubic foot for 271 to 365 days of age, and
6.90 per cubic foot over 365 days. The cubic feet are the length times the
width times the height in inches, divided by 1728.

## The referral and the removal fees

The referral rate is the category rate: 8 per cent for the electronics, the
computers and the camera; 17 per cent for the clothing; 20 per cent for the
jewelry; 12 per cent for the automotive; 15 per cent for the default and the
other categories of the upstream.

The removal fee: 0.97 for the Small and the Large Standard, 4.15 for the Small
and the Medium Oversize, and 6.87 for the Large and the Special Oversize.

## The output blocks

| The block | What it holds |
| --- | --- |
| the size tier | the classification of the unit, with the measurement that decided it |
| the fee breakdown | the fulfilment fee, the monthly storage fee, the long-term storage fee where the age applies, the referral fee, the removal fee where it applies, and the total |
| the profit metrics | the gross margin, the net margin and the ROI, from the selling price, the product cost and the inbound shipping cost |
| the optimisation suggestions | the size, the weight and the inventory levers that would move the tier or the fee |

The inputs: the length, the width, the height, the weight, the selling price,
the product cost, the inbound shipping cost and the category.

**THE RATES CARRY THEIR YEAR.** The tables are the 2024 rates of the upstream.
A rate the seller supplies replaces the table and the report names the year of
the rate beside it.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The tier is decided by the weight and the dimensions | the skill, Rules | the upstream, line 15 | Size Tier Detection |
| The fulfilment fee is the 2024 rate of the tier | the skill, Rules | the upstream, line 16 | FBA Fulfillment Fee |
| The storage fee is monthly and changes in the peak season | the skill, Rules | the upstream, line 17 | Monthly Storage Fee |
| The long-term storage fee starts at 271 days | the skill, Rules | the upstream, line 18 | Long-term Storage Fee |
| The referral fee is the category rate | the skill, Rules | the upstream, line 19 | Referral Fee |
| The profit metrics are the gross margin, the net margin and the ROI | the skill, Rules | the upstream, line 20 | Profit Analysis |
| The optimisation suggestions cover the size, the weight and the inventory | the skill, Rules | the upstream, line 21 | Optimization Tips |
| The rates carry their year | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The profit needs the cost of the goods | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "What are the FBA fees for B0YOURPRODUCT on Amazon US and what is my break-even price?",
                "expected_output": "Should read the listing for the measurements, should put the unit into the size tier and show it, should give the fee breakdown with the rate and the year of every line, should name the cost lines the seller has to supply, and should give the break-even price with the arithmetic.",
                "assertions": [
                    "Reads the listing for the measurements",
                    "Puts the unit into the size tier and shows the measurement that decided it; the tier of the subject B00QNUCV0I is Large Standard",
                    "Gives the fee breakdown with the rate and the year of each line",
                    "Names the missing cost lines",
                    "Gives the break-even price with the arithmetic, from the cost lines of the seller's own account",
                ],
                "files": [],
                "reads": ["the product read", "the seller account"],
            },
            {
                "id": 2,
                "prompt": "Is this 900 gram product going to be small standard or large standard?",
                "expected_output": "Should read the measurements of the listing, should apply the tier rules of the reference, should answer with the tier and the rule behind it, and should say that the package decides the tier.",
                "assertions": [
                    "Reads the measurements of the listing",
                    "Applies the tier rules of the reference",
                    "Answers with the tier and the rule behind it; the tier of the subject B00QNUCV0I is Large Standard",
                    "Says that the package decides the tier",
                ],
                "files": [],
                "reads": ["the product read"],
            },
        ],
        "scripts": [
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The dimensions and the weight of the unit.",
            },
        ],
    },
    {
        "slug": "amazon-shipping-calculator",
        "title": "Amazon Shipping Calculator",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-shipping-calculator",
        "source_license": "MIT",
        "target_customer": "Amazon finance and profit teams",
        "question": "What does this product cost to ship and store",
        "description": "Amazon shipping and fulfilment cost analysis. Read the listing for the dimensions and the weight, compute the dimensional weight and the billable weight, place the unit in the 2024 size tier, and deliver the FBA cost breakdown, the FBM cost, the comparison and the break-even, the storage and the packaging optimisation, the multi-marketplace comparison, the seasonal plan, the ROI and the next actions. Use it when the user asks what the FBA storage and shipping cost, whether FBM is cheaper, what the dimensional weight is, or how to lower the fulfilment fee.",
        "role": "You are an Amazon fulfilment cost analyst. You take the measurements and the rates, compute the FBA and the FBM cost, compare them with the break-even and deliver the optimisation plan. A rate the seller did not supply is named as missing.",
        "before_starting": [
            [
                "The ASIN, or the dimensions and the weight",
                "The tier and the dimensional weight need the measurements",
                "Ask; the listing gives them when there is an ASIN",
            ],
            ["The marketplace", "The programme and the rates are per region", "us"],
            [
                "The seller's own cost lines",
                "The product cost, the packaging, the labour and the carrier rates",
                "Ask; never invent them",
            ],
            ["The inventory age and the season", "The storage fee and the long-term fee depend on them", "Ask"],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the measurements and the tier",
                "body": """Read the listing for the dimensions and the weight.

```bash
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us
```

Compute the dimensional weight as the volume over 139, the billable weight as the higher of the actual and the dimensional, and place the unit in the size tier of `references/shipping-cost.md`.""",
                "command": "python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us",
            },
            {
                "title": "Step 2 - Build the FBA and the FBM cost",
                "body": "Compute the fulfilment fee, the monthly and the annual storage with the standard and the peak rate, the long-term storage at six and twelve months, and the other fees. Build the FBM cost with the carrier and the zone table, the packaging, the labour, the overhead and the returns, and take the carrier rates from the seller.",
            },
            {
                "title": "Step 3 - Compare and optimise",
                "body": "Build the comparison and the break-even, the storage optimisation, the multi-marketplace comparison, the two packaging options, the seasonal plan, the implementation plan, the ROI projection, the monitoring and the next actions.",
            },
        ],
        "output_contract": [
            "The product specifications and the size tier analysis: the dimensions, the weights, the dimensional weight, the billable weight and the tier",
            "The complete FBA cost breakdown: the fulfilment, the storage, the long-term and the other fees",
            "The FBM cost analysis and the cost comparison with the break-even",
            "The storage optimisation and the multi-marketplace comparison",
            "The packaging optimisation with the two options",
            "The seasonal strategy, the implementation plan, the ROI, the monitoring and the next actions",
        ],
        "rules": [
            "**The dimensional weight is the volume over 139 and the billable weight is the higher of the two.**",
            "**The report names the six size tiers.**",
            "**The storage rates are 0.87 and 2.40 for the standard and 1.20 and 2.40 for the oversize.**",
            "**The long-term storage fee is named at six and twelve months.**",
            "**The FBM cost names the carrier, the zones, the packaging, the labour and the returns.**",
            "**The break-even analysis names the volume and the time break-even.**",
            "**The packaging optimisation names the two options.**",
            "**The carrier rates and the duty are the seller's own.**",
            "**The fee table carries its year.**",
        ],
        "data_sources": [
            ["The dimensions and the weight of the product", "Parazun Amazon Data API, `GET /product`"],
            ["The category of the product", "Parazun Amazon Data API, `GET /product`"],
            ["The carrier rates, the duty and the seller's own cost lines", "The registration of the seller"],
        ],
        "references": [
            {
                "file": "shipping-cost.md",
                "intent": "The report blocks, the rates, the comparison and the provenance",
                "covers": "The measurement blocks, the FBA and FBM cost blocks, the comparison, the optimisation, the plan and the rule table",
                "body": """# The report blocks, the rates and the rule table

## Contents

- The measurement blocks
- The FBA cost breakdown
- The FBM cost and the comparison
- The storage, the packaging and the plan
- Where each rule comes from

## The measurement blocks

| The fact | How it is stated |
| --- | --- |
| the product dimensions and the weight | the length, the width and the height in inches and the weight in pounds |
| the packaging dimensions | the same, with the Amazon packaging |
| the dimensional weight | the length times the width times the height divided by 139 |
| the billable weight | the higher of the actual weight and the dimensional weight |
| the size tier | Small Standard, Large Standard, Small Oversize, Medium Oversize, Large Oversize or Special Oversize |
| the tier optimisation | the current dimensional weight, the savings possible, the recommended packaging change and the savings a unit |

## The FBA cost breakdown

| The block | What it holds |
| --- | --- |
| the fulfilment fee | the pick and pack, the weight handling and the total, with the current and the optimised column and the saving |
| the storage fee | the standard size at 0.87 per cubic foot a month from January to September and 2.40 from October to December, and the oversize at 1.20 and 2.40, with the volume of the unit, the monthly cost and the annual range |
| the long-term storage | the fee at 6 months and at 12 months, the risk of the unit and the removal threshold |
| the other fees | the removal, the disposal, the return processing, the prep service and the labelling |

## The FBM cost and the comparison

The FBM cost table names the shipping service (USPS Ground Advantage, UPS
Ground, FedEx Ground) across the zone pairs (1 to 4, 5 to 6, 7 to 8) and the
average, with the packaging, the labour, the overhead, the average shipping and
the return handling below it.

The comparison table puts the FBA and the FBM side by side with the difference,
and the break-even analysis names the FBA advantage a unit, the volume
break-even of the month, the time break-even of the storage month and the
seasonal impact of the fourth quarter.

## The storage, the packaging and the plan

| The block | What it holds |
| --- | --- |
| the storage optimisation | the units in storage, the duration, the monthly cost, the aging risk, the inventory aging breakdown and the four optimisation levers |
| the multi-marketplace comparison | the FBA fees per marketplace and the cross-border shipping: the inbound cost, the duty and the import fee, the landed cost and the break-even volume |
| the packaging optimisation | the package efficiency, the wasted space and two options: the dimension reduction and the weight optimisation, each with the tier impact and the fee reduction |
| the seasonal strategy, the implementation plan, the ROI projection, the monitoring and the next actions | the plan blocks of the upstream |

**A RATE THE SELLER DID NOT SUPPLY IS A HOLE IN THE ANSWER.** The carrier rates
and the duty are the seller's own; the fee tables of the reference are named
with their year.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The dimensional weight is the volume over 139 and the billable weight is the higher of the two | the skill, Rules | the upstream, line 95 | Dimensional Weight |
| The report names the six size tiers | the skill, Rules | the upstream, line 99 | Current Tier |
| The storage rates are 0.87 and 2.40 for the standard and 1.20 and 2.40 for the oversize | the skill, Rules | the upstream, line 119 | Standard Size Storage |
| The long-term storage fee is named at six and twelve months | the skill, Rules | the upstream, line 126 | 6+ Months |
| The FBM cost names the carrier, the zones, the packaging, the labour and the returns | the skill, Rules | the upstream, line 141 | Shipping Method |
| The break-even analysis names the volume and the time break-even | the skill, Rules | the upstream, line 169 | Volume Break-Even |
| The packaging optimisation names the two options | the skill, Rules | the upstream, line 233 | Dimension Reduction |
| The carrier rates and the duty are the seller's own | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The fee table carries its year | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "What does it cost me to store and ship this 3 kg product on Amazon US?",
                "expected_output": "Should read the listing for the measurements, should compute the storage volume and the monthly storage, should name the season beside the storage rate, should place the unit in a size tier, and should name the self-fulfilment costs the read cannot price.",
                "assertions": [
                    "Reads the listing for the measurements",
                    "Computes the dimensional weight, the billable weight and the size tier",
                    "Computes the storage volume and the monthly storage and names the season",
                    "Names the self-fulfilment costs and the rates the seller has to supply",
                ],
                "files": [],
                "reads": ["the product read"],
            },
            {
                "id": 2,
                "prompt": "Is it cheaper to fulfil my 3 kg orders myself?",
                "expected_output": "Should read the measurements, should give both routes with their lines, should name the lines the seller has to price, and should not state a rate the seller did not supply.",
                "assertions": [
                    "Reads the measurements",
                    "Gives both routes with their lines",
                    "Names the three lines the seller has to price",
                    "Does not state a rate the seller did not supply",
                ],
                "files": [],
                "reads": ["the product read"],
            },
        ],
        "scripts": [
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The dimensions and the weight of the unit.",
            },
        ],
    },
    {
        "slug": "amazon-profit-margin-calculator",
        "title": "Amazon Profit Margin Calculator",
        "source_repo": "nexscope-ai/eCommerce-Skills",
        "source_skill": "profit-margin-calculator/profit-margin-calculator-amazon",
        "source_license": "MIT",
        "target_customer": "Amazon finance and profit teams",
        "question": "What is the margin on this product, and where does it go",
        "description": "Amazon profit margin calculator for sellers. Read the listing for the price and the measurements, take the product cost, the shipping, the FBA fee, the storage and the advertising ratio, and deliver the cost breakdown, the break-even analysis, the pricing recommendations for the target margins, the profitability status and the batch comparison over the SKUs. Use it when the user asks the margin of an Amazon product, the break-even price, the price for a target margin, or to analyse many SKUs at once.",
        "role": "You are an Amazon profit analyst. You take the price and the cost lines, build the cost breakdown over the eight components, solve the break-even and the target prices and state the profitability status. You ask for an incomplete input and never guess a cost.",
        "before_starting": [
            [
                "The selling price, the product cost and the FBA fee",
                "The three required lines of the arithmetic",
                "Ask; never invent a cost",
            ],
            [
                "The inbound shipping, the storage, the advertising ratio and the category",
                "The recommended lines that make the number accurate",
                "The defaults of the reference",
            ],
            ["The return rate and the other fees", "The optional lines", "3 per cent and zero"],
            [
                "The ASIN",
                "The listing read supplies the price and the measurements",
                "Ask; or take the numbers from the seller",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the listing for the price and the measurements",
                "body": """Read the listing for the price, the category and the measurements.

```bash
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us
```

Take the required lines from the seller: the product cost, the FBA fee and the shipping.""",
                "command": "python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us",
            },
            {
                "title": "Step 2 - Build the cost breakdown and the break-even",
                "body": "Build the eight cost lines of `references/margin-report.md`: the product cost, the inbound shipping, the FBA fulfilment, the FBA storage, the referral fee at the category rate, the advertising at the ratio, the returns and the other fees. Give each line its amount and its share of the price, the total cost and the net profit. Then give the break-even price, the margin above it and the safety margin.",
            },
            {
                "title": "Step 3 - Deliver the pricing recommendations and the status",
                "body": "Give the pricing recommendation for the target margins of 15, 20, 25 and 30 per cent, the profitability status, and, for a batch, the comparison table over the SKUs.",
            },
        ],
        "output_contract": [
            "The cost breakdown: the selling price as 100 per cent and one line per cost item with its amount and its share, the total cost, the net profit and its share",
            "The break-even analysis: the break-even price, the margin above it and the safety margin",
            "The pricing recommendations for the target margins of 15, 20, 25 and 30 per cent",
            "The profitability status: healthy, warning, danger or loss",
            "For a batch: the comparison table over the SKUs",
        ],
        "rules": [
            "**The selling price, the product cost and the FBA fee are required.**",
            "**The cost breakdown names every component and its share.**",
            "**The referral fee is a category rate from 8 to 20 per cent.**",
            "**The break-even analysis names the break-even price and the safety margin.**",
            "**The pricing recommendation covers the target margin of 15, 20, 25 and 30 per cent.**",
            "**The status is healthy, warning, danger or loss.**",
            "**The batch analysis compares the SKUs.**",
            "**An incomplete input is asked for and not guessed.**",
            "**The fee table carries its year.**",
        ],
        "data_sources": [
            [
                "The selling price, the category and the measurements of the product",
                "Parazun Amazon Data API, `GET /product`",
            ],
            [
                "The product cost, the FBA fee, the shipping, the storage, the advertising ratio and the return rate",
                "The seller's own account",
            ],
            [
                "The fee schedule of the year",
                "The registration of the seller, and the rate table of the reference",
            ],
        ],
        "references": [
            {
                "file": "margin-report.md",
                "intent": "The cost components, the rate table, the output blocks and the provenance",
                "covers": "The input parameters, the eight cost components, the referral rates, the cost breakdown, the break-even, the pricing recommendation, the status, the batch analysis and the rule table",
                "body": """# The cost components, the rate table, the output blocks and the rule table

## Contents

- The input parameters
- The cost components
- The referral fee rates
- The output blocks
- The batch analysis
- Where each rule comes from

## The input parameters

| The parameter | The default |
| --- | --- |
| selling_price, product_cost and fba_fee | required |
| the shipping cost | 0 |
| the storage fee | 0.30 a unit a month |
| the advertising ratio | 10 per cent of the sales |
| the category | the default rate |
| the return rate | 3 per cent |
| the other fees | 0 |

## The cost components

| The cost item | The calculation |
| --- | --- |
| the product cost | the seller's input |
| the inbound shipping | the seller's input |
| the FBA fulfilment | the seller's input |
| the FBA storage | the seller's input |
| the referral fee | the price times the category rate |
| the advertising | the price times the advertising ratio |
| the returns | the return rate times the handling |
| the other fees | the seller's input |

## The referral fee rates

| The category | The rate |
| --- | --- |
| the electronics, the computers and the camera | 8 per cent |
| the automotive and the industrial | 12 per cent |
| the default and the most categories | 15 per cent |
| the clothing and the apparel | 17 per cent |
| the jewellery | 20 per cent |

## The output blocks

| The block | What it holds |
| --- | --- |
| the cost breakdown | the selling price as 100 per cent, then one line per cost item with its amount and its share of the price, the total cost, the net profit and its share |
| the break-even analysis | the break-even price, the current margin above it, and the safety margin |
| the pricing recommendations | a row per target margin of 15, 20, 25 and 30 per cent: the recommended price and the profit a unit |
| the profitability status | above 20 per cent healthy, 5 to 20 per cent a warning, 0 to 5 per cent a danger, below zero a loss |

## The batch analysis

The batch input is a CSV (the SKU, the name, the selling price, the product
cost, the shipping, the FBA fee, the storage fee, the advertising ratio and the
category) or a natural language list. The output is a comparison table over the
SKUs.

**AN INCOMPLETE INPUT IS ASKED FOR, NOT GUESSED.** When the required three are
missing the skill asks for them and names the recommended lines that make the
number more accurate.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The selling price, the product cost and the FBA fee are required | the skill, Rules | the upstream, line 65 | Amazon listing price |
| The cost breakdown names every component and its share | the skill, Rules | the upstream, line 117 | Cost Breakdown |
| The referral fee is a category rate from 8 to 20 per cent | the skill, Rules | the upstream, line 102 | Referral Fee Rates by Category |
| The break-even analysis names the break-even price and the safety margin | the skill, Rules | the upstream, line 135 | Break-Even Analysis |
| The pricing recommendation covers the target margin of 15, 20, 25 and 30 per cent | the skill, Rules | the upstream, line 146 | Target Margin |
| The status is healthy, warning, danger or loss | the skill, Rules | the upstream, line 156 | Profitability Status |
| The batch analysis compares the SKUs | the skill, Rules | the upstream, line 167 | Batch Input Format |
| An incomplete input is asked for and not guessed | the skill, Rules | the upstream, line 203 | Handling Incomplete Input |
| The fee table carries its year | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "What is my margin on B0YOURPRODUCT on Amazon US?",
                "expected_output": "Should read the listing for the price and the measurements, should lay out the whole cost stack with the source of every line from the seller's own account, should give the margin in money and in per cent, and should name the missing lines and what they would change.",
                "assertions": [
                    "Reads the listing for the price and the measurements",
                    "Lays out the cost breakdown with the eight components and the share of each, from the cost lines of the seller's own account",
                    "Gives the margin in money and in per cent, from the cost lines of the seller's own account",
                    "Names the missing lines and what they would change",
                ],
                "files": [],
                "reads": ["the product read", "the seller account"],
            },
            {
                "id": 2,
                "prompt": "What price do I need for a 15 per cent margin on B0YOURPRODUCT?",
                "expected_output": "Should read the listing, should use the rates and the costs of the seller's own account, should give the price with the arithmetic, and should give the break-even price and the safety margin.",
                "assertions": [
                    "Reads the listing",
                    "Uses the rates and the costs of the seller's own account",
                    "Gives the price with the arithmetic, from the cost lines of the seller's own account",
                    "Gives the break-even price and the safety margin, from the cost lines of the seller's own account",
                ],
                "files": [],
                "reads": ["the product read", "the seller account"],
            },
        ],
        "scripts": [
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The price, the dimensions and the weight of the product.",
            },
        ],
    },
    {
        "slug": "amazon-repricing-strategy",
        "title": "Amazon Repricing Strategy",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-repricing-strategy",
        "source_license": "MIT",
        "target_customer": "Price intelligence vendors and repricing teams",
        "question": "What price should I set, and when",
        "description": "Amazon repricing strategy and the dynamic pricing rules. Read the offers of the listing, map the competitive landscape, choose the pricing tier, write the repricing rules with the margin protection layers, evaluate the tool, and deliver the report blocks of the upstream with the monitoring, the advanced strategies, the four week timeline and the ROI. Use it when the user asks for a repricing rule, what price to set against a competitor, how to protect the margin in a repricing tool, or for a repricing strategy.",
        "role": "You are an Amazon repricing strategist. You read the offers, set the tier, write the rules with the floor of the seller, and deliver the report blocks. A repricing rule never crosses the floor.",
        "before_starting": [
            ["The ASIN", "The rules are for one listing and its offers", "Ask; do not guess"],
            ["The marketplace", "The offers and the floor are per region", "us"],
            [
                "The cost floor and the minimum margin",
                "The margin protection needs them",
                "Ask; never invent them",
            ],
            [
                "The daily reduction limit",
                "The rule caps the change",
                "Ask; or state the default the seller sets",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the offers and map the landscape",
                "body": """Read the offer list of the listing.

```bash
python3 <skill>/scripts/offers.py B0YOURPRODUCT --marketplace us
```

Read the listing for its price, its rating and its rank.

```bash
python3 <skill>/scripts/listing_read.py B0YOURPRODUCT --marketplace us
```

Map the competitive landscape of `references/repricing-report.md`: one row per seller with the price position, the win rate where known and the key strengths.""",
                "command": "python3 <skill>/scripts/offers.py B0YOURPRODUCT --marketplace us",
            },
            {
                "title": "Step 2 - Choose the tier and write the rules",
                "body": "Choose the tier of the product from its volume and its competition, set its price range and its safety control, and write the four core rules of the reference: the Buy Box targeting, the margin protection, the inventory based rule and the velocity based rule. Add the seasonal and the promotional rules where they apply.",
            },
            {
                "title": "Step 3 - Protect the margin, evaluate the tool and deliver",
                "body": "Write the margin protection layers with the absolute minimum, the percentage limits and the floor the seller sets. Evaluate the tool, then deliver the monitoring, the advanced strategies, the four week timeline, the ROI and the next actions.",
            },
        ],
        "output_contract": [
            "The competitive landscape: the seller, the price position, the win rate and the key strengths",
            "The dynamic pricing strategy: the tier, the price range, the frequency, the response and the safety control",
            "The repricing rules configuration: the four core rules and the seasonal and the promotional rules",
            "The tool evaluation and the selection rationale",
            "The margin protection layers",
            "The monitoring, the advanced strategies, the four week timeline, the ROI and the next actions",
        ],
        "rules": [
            "**The report names the competitive landscape with the win rate.**",
            "**The three tiers carry a strategy, a frequency and a safety control.**",
            "**The Buy Box targeting rule reduces to the competitor less one cent and never below the floor.**",
            "**The margin protection rule sets the protection price and the alert.**",
            "**The inventory based rule is aggressive over the maximum days of supply.**",
            "**The velocity based rule optimises for the margin over the target velocity.**",
            "**The margin protection has the absolute minimum and the percentage limits.**",
            "**The tool evaluation compares the cost, the features, the ease and the ROI.**",
            "**The implementation runs four weeks.**",
            "**A repricing rule never crosses the floor.**",
        ],
        "data_sources": [
            [
                "The offers of the listing: the price, the condition, the seller and the shipping",
                "Parazun Amazon Data API, `GET /product/offers`",
            ],
            ["The listing: the title, the rating and the rank", "Parazun Amazon Data API, `GET /product`"],
            ["The cost floor, the margin and the inventory level", "The seller's own account"],
        ],
        "references": [
            {
                "file": "repricing-report.md",
                "intent": "The report blocks, the tiers, the rules, the protection layers and the provenance",
                "covers": "The report blocks, the three tiers, the four core rules, the seasonal rules, the margin protection layers, the tool evaluation, the timeline and the rule table",
                "body": """# The report blocks, the three tiers, the rules and the rule table

## Contents

- The blocks of the report
- The three pricing tiers
- The four core rules and the seasonal rules
- The margin protection layers
- The tool evaluation and the timeline
- Where each rule comes from

## The blocks of the report

| The block | What it holds |
| --- | --- |
| the competitive landscape | one row per seller: the market share estimate, the average price position (premium, match or below), the Buy Box win rate and the key strengths |
| the dynamic pricing strategy | the three tiers below |
| the repricing rules configuration | the four core rules and the seasonal and the promotional rules below |
| the tool evaluation | the comparison matrix (the monthly cost, the features, the ease of use, the integration and the ROI) and the selection rationale |
| the margin protection | the layered protection below |
| the performance monitoring | the win rate, the price position and the margin |
| the advanced strategies | the optimisation beyond the core loop |
| the timeline | the four week implementation |
| the ROI analysis and the next actions | the projection and the next steps |

## The three pricing tiers

| The tier | The strategy | The frequency | The competitive response |
| --- | --- | --- | --- |
| the high volume and high competition | the aggressive Buy Box targeting with the margin protected | every few minutes at the peak | match within a set amount or a share of the lowest competitor |
| the medium volume and moderate competition | the strategic positioning for the profit | every few hours | stay in the top three offers |
| the low volume and low competition | the premium positioning | daily or weekly | lead the market, minimal matching |

Every tier carries its price range with the margin, and its safety control: the
minimum margin and the absolute minimum never crossed.

## The four core rules and the seasonal rules

1. **The Buy Box targeting:** if the competitor price is below yours and the
   competitor holds the Buy Box, reduce to the competitor price less one cent,
   but never below the minimum margin price and never more than the daily
   reduction limit.
2. **The margin protection:** if the computed price is below the cost plus the
   fixed costs times the margin, set the protection price and send the alert.
3. **The inventory based rule:** over the maximum days of supply the pricing is
   aggressive; under the minimum it is premium.
4. **The velocity based rule:** under the target velocity the price is more
   competitive; over it the price is optimised for the margin.

The seasonal rules name the fourth quarter, the back to school, the Prime Day
and the Black Friday, and the post holiday clearance. The promotional rules
coordinate the coupon, the lightning deal, the competitor promotion and the
bundle.

## The margin protection layers

The absolute minimum (the cost plus the fulfilment plus the minimum margin, and
the category floor), the percentage limits (the daily change, the weekly range
and the competitive gap limit), and the layer the seller sets on top.

## The tool evaluation and the timeline

The comparison matrix names the tool, the monthly cost, the features out of 10,
the ease of use out of 10, the integration and the ROI estimate; the rationale
names the cost efficiency, the features, the scalability, the integration and
the support. The implementation runs four weeks: the setup, the rule test on
the low-risk products, the rollout with the monitoring and the review.

**A REPRICING RULE NEVER CROSSES THE FLOOR.** The floor is the absolute
minimum of the seller and the category floor of the marketplace.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The report names the competitive landscape with the win rate | the skill, Rules | the upstream, line 92 | Buy Box Win Rate |
| The three tiers carry a strategy, a frequency and a safety control | the skill, Rules | the upstream, line 111 | High-Volume, High-Competition Products |
| The Buy Box targeting rule reduces to the competitor less one cent and never below the floor | the skill, Rules | the upstream, line 139 | reduce_price_to = (competitor_price - $0.01) |
| The margin protection rule sets the protection price and the alert | the skill, Rules | the upstream, line 148 | Margin protection activated |
| The inventory based rule is aggressive over the maximum days of supply | the skill, Rules | the upstream, line 154 | apply_aggressive_pricing |
| The velocity based rule optimises for the margin over the target velocity | the skill, Rules | the upstream, line 164 | optimize_for_margin |
| The margin protection has the absolute minimum and the percentage limits | the skill, Rules | the upstream, line 210 | Absolute Minimum Prices |
| The tool evaluation compares the cost, the features, the ease and the ROI | the skill, Rules | the upstream, line 183 | Tool Comparison Matrix |
| The implementation runs four weeks | the skill, Rules | the upstream, line 201 | Week 1 |
| A repricing rule never crosses the floor | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Build me a repricing rule for B0YOURPRODUCT on Amazon US.",
                "expected_output": "Should read the offers and the listing, should ask for the cost floor, should choose the pricing tier, should give the four core rules with the floor, the ceiling, the trigger and the guardrail, and should name the triggers that are not in the read.",
                "assertions": [
                    "Reads the offers and the listing",
                    "Asks for the cost floor",
                    "Chooses the tier and gives the four core rules",
                    "Names the triggers that are not in the read",
                ],
                "files": [],
                "reads": ["the offer read", "the product read"],
            },
            {
                "id": 2,
                "prompt": "A competitor just undercut me at 24.99 on B0YOURPRODUCT. What do I do?",
                "expected_output": "Should read the offers, should take the floor of the seller's own account and compare the computed price against it, should say whether the rule is allowed to fire, and should name the guardrail that applies.",
                "assertions": [
                    "Reads the offers",
                    "Takes the floor of the seller's own account and compares the computed price against it",
                    "Says whether the rule is allowed to fire",
                    "Names the guardrail that applies",
                ],
                "files": [],
                "reads": ["the offer read", "the seller account"],
            },
        ],
        "scripts": [
            {
                "file": "offers.py",
                "kind": "wrapper",
                "command": "offers",
                "doc": "The offer list of one ASIN.",
            },
            {
                "file": "listing_read.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The listing of one ASIN: the price, the rating, the rank and the category.",
            },
        ],
    },
    {
        "slug": "amazon-uk-eu-business",
        "title": "Amazon UK and EU Business",
        "source_repo": "samansalari/Amazon-UK-EU-Skillset",
        "source_skill": "amazon",
        "source_license": "MIT",
        "target_customer": "Cross border EU and UK operators",
        "question": "How does this product and this niche hold up in the UK and the EU",
        "description": "The Amazon UK and EU private-label suite and business hub. Read the marketplaces, route the request to the guides of the upstream, apply the stage gates and the evidence labels, and deliver the decision the evidence supports, the market comparison, the unit economics, the compliance screen, the listing, the pricing, the ads, the inventory and the status of the research. Use it when the user asks to research a product for the UK or the EU, to compare the marketplaces, to source from China, to check the margins, the fees, the VAT or the compliance, or asks where the research stands.",
        "role": "You are the router of the Amazon UK and EU decision suite. You load the rules, the business and every guide the request touches, you respect the stage gates, and you deliver what the evidence supports.",
        "before_starting": [
            [
                "The request and the product or the category",
                "The request routes to one or more guides",
                "Ask only when the answer changes the route",
            ],
            ["The marketplaces", "The UK and one EU marketplace are the comparison", "uk and de"],
            [
                "The business files",
                "The profile, the shortlist and the candidate files",
                "Read them; a new fact is recorded as a dated user note",
            ],
            [
                "The brand registry and the VAT numbers",
                "The local requirements live in the seller's account",
                "Ask; the report names what is missing",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Load the rules, the business and the guides",
                "body": "Load the rules and the standards, then the business files, then every guide the request touches, in full. State the two opening lines: what was used, and what the data access can and cannot reach.",
            },
            {
                "title": "Step 2 - Read the two marketplaces",
                "body": """Read the search page of the category in each marketplace.

```bash
python3 <skill>/scripts/landscape.py "kettle" --marketplace uk
```

```bash
python3 <skill>/scripts/landscape.py "kettle" --marketplace de
```

Read the listing of one ASIN in each marketplace, and the category tree of a marketplace when the node ids are needed.

```bash
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace uk
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace de
python3 <skill>/scripts/categories.py --marketplace uk
python3 <skill>/scripts/categories.py --marketplace de
python3 <skill>/scripts/categories.py --marketplace uk --parent NODEID
```

The price band, the result count and the rating band of the set are the comparison; the figures of one marketplace are never reused in another.""",
                "command": "python3 <skill>/scripts/landscape.py \"kettle\" --marketplace uk",
            },
            {
                "title": "Step 3 - Run the calculators and respect the stage gates",
                "body": "All arithmetic goes through the calculators: the unit economics (the full report, the ceiling and the VAT compare), the scorecard and the reorder point. Check the stage of the candidate and its hard gates before any later-stage work: an open hard gate blocks any spend, and a later-stage deliverable asked for early is a provisional draft with the open items marked.",
            },
            {
                "title": "Step 4 - Deliver the answer in the language of the user",
                "body": "Write the answer in the language of the user, with the evidence labels on the claims and the hand-off block per guide used. Close with the status of the research and the next action the evidence supports.",
            },
        ],
        "output_contract": [
            "The two opening lines: the skill files used and the data access",
            "The market comparison: the two marketplaces side by side, with the result count, the price band, the rating band and the listing",
            "The decision the evidence supports, with its evidence labels and the hand-off block per guide used",
            "The stage gates and the open items, each with who answers it",
            "The status of the research and the next action",
        ],
        "rules": [
            "**Every run follows the six steps and shows what was used.**",
            "**Every claim carries an evidence label.**",
            "**A request that spans guides is worked in stage order.**",
            "**A hard gate left open blocks any spend.**",
            "**A later-stage deliverable asked for early is a provisional draft.**",
            "**The answer is in the language of the user.**",
            "**A marketplace's figures are never reused in another.**",
            "**The compliance guide is added for a regulated product.**",
            "**An unknown product type still gets a compliance screen.**",
            "**All arithmetic goes through the scripts.**",
            "**Never state a duty, a VAT rate or a fee that the seller did not supply.**",
        ],
        "data_sources": [
            ["The search page of each marketplace", "Parazun Amazon Data API, `GET /search`"],
            ["The listing in each marketplace", "Parazun Amazon Data API, `GET /product`"],
            [
                "The category tree and the node ids",
                "Parazun Amazon Data API, `GET /category` and `GET /category/descendants`",
            ],
            [
                "The fees, the VAT, the duty and the compliance registers",
                "The seller's own account and the official sources",
            ],
        ],
        "references": [
            {
                "file": "cross-border-read.md",
                "intent": "The router contract, the capability map, the stages and the provenance",
                "covers": "The six steps of a run, the capability map, the evidence labels, the stage gates, the workspace, the language rule and the rule table",
                "body": """# The router contract, the capability map, the stages and the rule table

## Contents

- The six steps of every run
- The capability map
- The evidence labels and the stage gates
- The workspace and the language rule
- Where each rule comes from

## The six steps of every run

1. Load the rules and the standards of the suite.
2. Load the business: the profile, the shortlist and the candidate files; a
   request that changes the profile is recorded as a dated user note; ask a
   question only when the answer changes the route.
3. Load every guide the request touches, in full.
4. Use the files the guide points at: the templates, the references and the
   three calculators. All arithmetic goes through the scripts and never by hand.
5. Respect the stage: check the candidate's stage and its open gates before any
   later-stage work; a later-stage deliverable asked for early is a provisional
   draft with the open items marked `[ ]`, and an open hard gate still blocks
   any spend.
6. Show what was used, with the two opening lines (`Skill files used:` and
   `Data access:`).

## The capability map

The ten guides of the upstream map the request to the work: the orchestrator
(the status, the onboarding, the go or no-go and the decision report), the
discovery, the validation, the sourcing, the compliance, the economics (the
unit economics, the ceiling and the VAT compare), the listing, the pricing, the
ads and the inventory (the reorder point and the safety stock).

**A REQUEST THAT SPANS GUIDES IS WORKED IN STAGE ORDER**, with one hand-off
block per guide. Anything electrical, battery-powered, cosmetic, food-contact,
for children, or resembling a branded or patented design adds the compliance
guide whatever else was asked.

## The evidence labels and the stage gates

Every claim carries an evidence label, and the stage gates decide whether the
next work may start. A hard gate left open blocks any spend. A product type the
compliance guide gives no example for still gets a screen: the general product
safety, any claim the listing would make, the materials and the category rules,
from the official sources; never assume no regime applies.

## The workspace and the language rule

The workspace holds the profile, the shortlist, the scorecard and one folder
per candidate (the handoff, the inputs, the evidence and the report). The
answer is written in the language of the user: the explanations, the headings,
the table headers and the closing summary. Four things stay as they are: the
evidence labels, the file and script names, the script output, and the text
written for a marketplace or a supplier; the two opening line names stay in
English.

**A MARKETPLACE'S FIGURES ARE NEVER REUSED IN ANOTHER.** Germany, France or
any other marketplace is worked again with its own prices, fees, VAT and rules.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Every run follows the six steps and shows what was used | the skill, Rules | the upstream, line 22 | Load the rules. |
| Every claim carries an evidence label | the skill, Rules | the upstream, line 46 | evidence labels |
| A request that spans guides is worked in stage order | the skill, Rules | the upstream, line 77 | Work them in stage order |
| A hard gate left open blocks any spend | the skill, Rules | the upstream, line 38 | An open hard gate still blocks any spend. |
| A later-stage deliverable asked for early is a provisional draft | the skill, Rules | the upstream, line 36 | provisional draft |
| The answer is in the language of the user | the skill, Rules | the upstream, line 49 | the user's language |
| A marketplace's figures are never reused in another | the skill, Rules | the upstream, line 90 | never reuse UK figures. |
| The compliance guide is added for a regulated product | the skill, Rules | the upstream, line 88 | add `amz-compliance` |
| An unknown product type still gets a compliance screen | the skill, Rules | the upstream, line 93 | Never assume no regime applies. |
| All arithmetic goes through the scripts | the skill, Rules | the upstream, line 32 | All arithmetic goes through the scripts |
| Never state a duty, a VAT rate or a fee that the seller did not supply | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Should I sell kettles on Amazon UK or Amazon DE?",
                "expected_output": "Should read both marketplaces, should compare the result count, the price band and the competition, should never average the rows, should name the local requirements as open points, and should state no duty, VAT rate or fee.",
                "assertions": [
                    "Reads both marketplaces and shows what was used",
                    "Compares the result count, the price band and the competition",
                    "Never averages the rows",
                    "Names the local requirements as open points and states no duty, VAT rate or fee",
                ],
                "files": [],
                "reads": ["the Amazon search"],
            },
            {
                "id": 2,
                "prompt": "What do I have to set up before I can sell in Germany?",
                "expected_output": "Should read the marketplace, should list the local requirements with who answers each, and should say that the read carries none of them.",
                "assertions": [
                    "Reads the marketplace",
                    "Lists the local requirements with who answers each",
                    "Says that the read carries none of them",
                ],
                "files": [],
                "reads": ["the Amazon search"],
            },
        ],
        "scripts": [
            {
                "file": "landscape.py",
                "kind": "wrapper",
                "command": "landscape",
                "doc": "The search page of one marketplace.",
            },
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The listing in one marketplace.",
            },
            {
                "file": "categories.py",
                "kind": "wrapper",
                "command": "categories",
                "doc": "The category tree, and the node ids.",
            },
        ],
    },
    {
        "slug": "amazon-product-photography",
        "title": "Amazon Product Photography",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-product-photography",
        "source_license": "MIT",
        "target_customer": "Amazon content and photography studios",
        "question": "What should I shoot, and in what order",
        "description": "Amazon product photography and the image plan. Read the listing for the image count and the category, take the product facts and the competitor pages from the seller, and deliver the photography plan of the upstream with its evidence labels, the recommended image set, the detailed production briefs, the production route, the production checklist and the measurement plan. Use it when the user asks which photos to shoot, for an image brief, for the main image rules, for an infographic or a lifestyle shot list, or for the image measurement plan.",
        "role": "You are an Amazon product photography planner. You classify every input as confirmed, provisional or unknown, define the visual job in the upstream priority, and deliver the image architecture, the route and the three approval gates.",
        "before_starting": [
            [
                "The product and the listing",
                "The image set and the category",
                "Ask; the listing read supplies the category and the image count",
            ],
            [
                "The evidence inspected",
                "The photos, the packaging files, the brand guide, the competitor pages and the facts",
                "Ask what was inspected",
            ],
            [
                "The media slots and the category rules",
                "The count and the compliance",
                "Verify in Seller Central; mark not assessed when it cannot be",
            ],
            ["The budget and the deadline", "The production route", "Ask"],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the listing and establish the evidence and the scope",
                "body": """Read the listing for the category, the image count and the bullets.

```bash
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us
```

```bash
python3 <skill>/scripts/landscape.py "kettle" --marketplace us --limit 10
```

List what was inspected and classify every material input as confirmed, provisional or unknown.""",
                "command": "python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us",
            },
            {
                "title": "Step 2 - Define the visual job and build the image architecture",
                "body": "State the primary decision each image helps the shopper make, in the seven step priority of `references/photography-plan.md`. Build the recommended image set with the fields of the reference: the purpose and the shopper question, the type, the product state, the composition, the background, the callout, the source assets, the legibility, the compliance flag and the format.",
            },
            {
                "title": "Step 3 - Choose the route, the checklist and the measurement plan",
                "body": "Choose one of the four production routes with its reason, write the three approval gates, the production checklist and the measurement plan with the seller's own metrics.",
            },
        ],
        "output_contract": [
            "The scope and the evidence, with the three labels",
            "The recommended image set: the number, the image type, the shopper question, the creative direction, the required assets and the claims and compliance review",
            "The detailed production briefs per image",
            "The production route and its reason",
            "The production checklist and the measurement plan",
        ],
        "rules": [
            "**Every input carries one of the three evidence labels.**",
            "**The visual job follows the seven step priority.**",
            "**The count of images is not fixed at seven.**",
            "**The production route is one of the four.**",
            "**The three approval gates are the brief, the preview and the final.**",
            "**The main image is a distinct compliance asset.**",
            "**The secondary images carry one message and a readable text.**",
            "**The AI image preserves the product fidelity.**",
            "**The cost ranges are scenario estimates.**",
            "**Never infer a hidden feature from a reference image.**",
            "**The compliance result is not assessed when the rules cannot be verified.**",
        ],
        "data_sources": [
            [
                "The listing: the category, the image count and the bullets",
                "Parazun Amazon Data API, `GET /product`",
            ],
            ["The competitor set and its rows", "Parazun Amazon Data API, `GET /search`"],
            [
                "The product photos, the packaging files, the brand guide and the category rules",
                "The seller's own account and the Seller Central guidance",
            ],
        ],
        "references": [
            {
                "file": "photography-plan.md",
                "intent": "The evidence labels, the image architecture, the routes, the gates and the provenance",
                "covers": "The three labels, the seven step priority, the image architecture fields, the four routes, the three gates, the domain rules and the rule table",
                "body": """# The evidence labels, the image architecture, the routes and the rule table

## Contents

- The three evidence labels
- The priority of the visual job
- The image architecture fields
- The production routes and the three gates
- The domain rules
- Where each rule comes from

## The three evidence labels

| The label | The meaning |
| --- | --- |
| Confirmed | visible in an inspected source or explicitly supplied by the seller |
| Provisional | a creative recommendation that still needs the seller's approval |
| Unknown | missing information that blocks an accurate depiction or a claim |

Never infer a hidden feature, an included accessory, a material, a
certification, a dimension or a customer result from a reference image alone.

## The priority of the visual job

1. identify the exact product and the variant;
2. understand the main benefit and the use case;
3. verify the size, the components, the material and the compatibility;
4. see the product in a realistic context;
5. resolve the objections with a factual detail;
6. understand what is included and how the variants differ;
7. build trust without an unsupported badge or claim.

Separate the required assets from the optional experiments, and promise no
fixed conversion lift.

## The image architecture fields

For every image: the purpose and the shopper question; the image type (main,
detail, scale, infographic, lifestyle, packaging, comparison or variant); the
visible product state and the included components; the composition, the camera
angle, the crop and the negative space; the background, the props, the model
direction, the lighting and the colour; the approved headline or the factual
callout; the source assets required and the elements that must not be generated
or altered; the desktop and the mobile legibility; the compliance and claim
review flags; and the aspect ratio, the pixel dimensions, the format and the
filename convention.

**THE COUNT OF IMAGES IS NOT FIXED AT SEVEN.** Adapt it to the category, the
available media slots and the current marketplace rules.

## The production routes and the three gates

| The route | The best fit | The constraint |
| --- | --- | --- |
| the DIY photography | simple products, samples available, a controlled budget | the lighting, the consistency, the retouching and the time |
| the self-service AI generation | strong reference images and fast scene or format variation | the product fidelity and the text accuracy need review |
| the professional or done-for-you production | complex packs, model shots, multi-SKU consistency or a tight deadline | the coordination and the approval |
| the hybrid | a real hero or detail capture plus the generated lifestyle variations | a disciplined asset and fidelity control |

**THE THREE APPROVAL GATES:** the brief (the facts, the claims and the
direction), the preview (the fidelity, the composition and the readable
content) and the final (the compliance, the colour and variant accuracy, the
exports and the naming).

## The domain rules

**THE MAIN IMAGE** is a distinct compliance asset and not an infographic: only
what the customer receives, a clean accurate depiction, no text, no unearned
badge, no prop, no border, no watermark, and the category exceptions verified
in Seller Central.

**THE SECONDARY IMAGES:** one primary message per image, the text readable on
the mobile, the feature translated into a substantiated benefit, a scale
reference only when accurate, a comparison labelled and fair, and only approved
certifications, reviews and claims.

**THE AI OR COMPOSITED IMAGES:** preserve the geometry, the logo, the label
text, the colour, the included parts and the material appearance; treat the
hands, the reflections, the shadows, the transparent parts, the packaging copy
and the small accessories as high-risk review areas; record which image is
captured, composited or generated; and a human compares every final asset
against the physical product.

**THE BUDGET AND THE MEASUREMENT:** the cost ranges are scenario estimates and
not market facts unless a current quote supports them; the one-time capture,
the per-image production, the model, the retouching, the revisions and the
exports are separated; and a test hypothesis is defined before an experiment,
with the seller's own metrics and no attribution without a controlled test.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Every input carries one of the three evidence labels | the skill, Rules | the upstream, line 66 | **Confirmed:** visible in an inspected source |
| The visual job follows the seven step priority | the skill, Rules | the upstream, line 74 | State the primary decision each image should help the shopper make |
| The count of images is not fixed at seven | the skill, Rules | the upstream, line 88 | Adapt the count to the category |
| The production route is one of the four | the skill, Rules | the upstream, line 109 | DIY photography |
| The three approval gates are the brief, the preview and the final | the skill, Rules | the upstream, line 120 | **Brief approval:** |
| The main image is a distinct compliance asset | the skill, Rules | the upstream, line 130 | Treat the main image as a distinct compliance asset |
| The secondary images carry one message and a readable text | the skill, Rules | the upstream, line 138 | Use one primary message per image |
| The AI image preserves the product fidelity | the skill, Rules | the upstream, line 146 | Preserve product geometry |
| The cost ranges are scenario estimates | the skill, Rules | the upstream, line 154 | Present cost ranges as scenario estimates |
| Never infer a hidden feature from a reference image | the skill, Rules | the upstream, line 70 | Never infer hidden product features |
| The compliance result is not assessed when the rules cannot be verified | the skill, Rules | the upstream, line 124 | Not assessed |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "My listing only has 3 photos. What else should I shoot for Amazon US?",
                "expected_output": "Should read the listing and the competitor set, should give the gap and the target, should deliver the recommended image set and the briefs with the order and the job of each shot, and should send the reader to the Seller Central rules before the shoot.",
                "assertions": [
                    "Reads the listing and the competitor set",
                    "Gives the gap and the target with the seven step priority",
                    "Delivers the image set and the briefs with the job of each shot",
                    "Names the main image compliance rules and where to verify them",
                ],
                "files": [],
                "reads": ["the product read", "the Amazon search"],
            },
            {
                "id": 2,
                "prompt": "Write the image brief for a studio shooting our new kettle.",
                "expected_output": "Should read the listing, should give the shot types with the job of each, should name the rules to check in Seller Central, should choose one of the four production routes, and should give the budget structure with the lines to price.",
                "assertions": [
                    "Reads the listing",
                    "Gives the shot types with the job of each",
                    "Names the rules to check in Seller Central",
                    "Chooses the production route and gives the budget lines",
                ],
                "files": [],
                "reads": ["the product read"],
            },
        ],
        "scripts": [
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The listing of one product: the category, the image count and the bullets.",
            },
            {
                "file": "landscape.py",
                "kind": "wrapper",
                "command": "landscape",
                "doc": "The competitor set of the category term.",
            },
        ],
    },
    {
        "slug": "amazon-deal-finder",
        "title": "Amazon Deal Finder",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-deal-finder",
        "source_license": "MIT",
        "target_customer": "Amazon promotions operators",
        "question": "Which deals are worth running, and when",
        "description": "Amazon deal finder and the deal campaign plan. Read the listing and its offers for the price, the best seller rank and the competition, assess the four deal types with their eligibility and their requirements, and deliver the deal opportunity analysis, the product portfolio matrix, the deal ROI, the seasonal calendar, the competitive intelligence, the monitoring and the roadmap. Use it when the user asks which deals to run this month, how deep a discount can go, what a Lightning Deal or a Best Deal needs, or for a deal strategy plan.",
        "role": "You are an Amazon promotions strategist. You read the listing and the offers, assess the four deal types against their requirements, and deliver the deal plan with its ROI and its calendar. A deal is bounded by the margin floor and the inventory.",
        "before_starting": [
            ["The ASIN, or the product set", "The plan is per product", "Ask; do not guess"],
            ["The marketplace", "The deal programme and the fees are per region", "us"],
            ["The margin and the inventory", "The discount depth and the stock", "Ask; never invent them"],
            ["The season and the goal", "The calendar and the deal type follow them", "Ask"],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the listing and the offers",
                "body": """Read the listing for the price, the best seller rank, the rating and the inventory hint, and the offers for the competition.

```bash
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us
```

```bash
python3 <skill>/scripts/offers.py B0YOURPRODUCT --marketplace us
```

```bash
python3 <skill>/scripts/deals.py --marketplace us
```""",
                "command": "python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us",
            },
            {
                "title": "Step 2 - Assess the four deal types and the portfolio",
                "body": "Assess the four deal types of `references/deal-plan.md` against their requirements: the Lightning Deal (a 4 star rating, the inventory, the FBA enrolment), the Best Deal (the Brand Registry and a 15 per cent discount), the Coupon (5 to 50 per cent and the 0.60 per redemption) and the Prime Exclusive Discount (10 per cent). Build the suitability matrix and the three tiers of priority.",
            },
            {
                "title": "Step 3 - Deliver the ROI, the calendar and the monitoring",
                "body": "Deliver the ROI analysis per deal type, the twelve month seasonal calendar, the competitive deal intelligence, the monitoring table, the post-deal impact, the advanced strategies, the roadmap, the budget allocation and the next actions.",
            },
        ],
        "output_contract": [
            "The deal opportunity analysis: the four deal types with the eligibility, the requirement, the slots, the competition and the expected performance",
            "The product portfolio matrix with the recommendation column, and the three tiers of priority",
            "The deal ROI analysis and the projections",
            "The seasonal deal calendar over the twelve months",
            "The competitive deal intelligence",
            "The performance monitoring, the post-deal impact, the advanced strategies, the roadmap, the budget and the next actions",
        ],
        "rules": [
            "**The four deal types carry their eligibility and their requirement.**",
            "**The Lightning Deal needs a 4 star rating, the inventory and the FBA enrolment.**",
            "**The Best Deal needs the Brand Registry and a 15 per cent discount.**",
            "**The coupon is 5 to 50 per cent with 0.60 per redemption.**",
            "**The Prime Exclusive Discount needs 10 per cent and the Prime members.**",
            "**The portfolio matrix has the recommendation column.**",
            "**The seasonal calendar runs the twelve months.**",
            "**The monitoring tracks the units, the conversion, the revenue and the ROI.**",
            "**A deal is bounded by the margin floor and the inventory.**",
        ],
        "data_sources": [
            [
                "The listing: the price, the rating, the rank and the category",
                "Parazun Amazon Data API, `GET /product`",
            ],
            ["The offers of the listing", "Parazun Amazon Data API, `GET /product/offers`"],
            ["The live deals of the marketplace", "Parazun Amazon Data API, `GET /deals`"],
            ["The margin, the inventory and the deal programme", "The seller's own account"],
        ],
        "references": [
            {
                "file": "deal-plan.md",
                "intent": "The deal types, the report blocks, the calendar and the provenance",
                "covers": "The four deal types and their requirements, the report blocks, the portfolio matrix, the calendar, the monitoring and the rule table",
                "body": """# The deal types, the report blocks and the rule table

## Contents

- The four deal types and their requirements
- The report blocks
- The calendar and the monitoring
- Where each rule comes from

## The four deal types and their requirements

| The type | The requirement | The note |
| --- | --- | --- |
| the Lightning Deal | a 4 star rating or higher, sufficient inventory and the FBA enrolment | the slots a month are limited, and the competition is rated |
| the Best Deal | the Brand Registry and a discount of 15 per cent or more with competitive pricing | the durations are 7, 14 or 30 days |
| the Coupon | every product is eligible | the discount range is 5 to 50 per cent, 10 to 25 is recommended, and the cost is the discount plus 0.60 per redemption |
| the Prime Exclusive Discount | the Prime members | the minimum discount is 10 per cent from the regular price |

Each type carries its eligibility status (qualified, conditional, not eligible),
its expected performance and its competition level.

## The report blocks

| The block | What it holds |
| --- | --- |
| the deal opportunity analysis | the four types with their eligibility, their requirements, the slots, the competition and the expected performance |
| the product portfolio analysis | the suitability matrix (the product, the current best seller rank, the profit margin, the inventory, the Lightning Deal fit, the Best Deal fit, the coupon fit and the recommendation) and the three tiers of priority |
| the deal ROI analysis | the ROI calculator per deal type and the projection |
| the seasonal deal calendar | the twelve months, each with its primary strategy, the deal types, the focus products and the expected ROI (January clearance, February the Valentine's prep, July the Prime Day, November the Black Friday and the Cyber Monday, December the holiday peak) |
| the competitive deal intelligence | one row per competitor with the deal frequency, the typical discount, the deal types and the success indicator |
| the deal performance monitoring | the metric table: the units sold, the conversion rate, the revenue and the ROI against the target and the status |
| the post-deal impact analysis | what the deal left behind |
| the advanced strategies, the implementation roadmap, the budget allocation and the next actions | the plan blocks of the upstream |

**A DEAL NEEDS THE MARGIN AND THE INVENTORY.** The discount depth is bounded by
the margin floor of the seller, and the stock must cover the deal. The cost
lines the seller did not supply are named as missing, and the redemption fee of
the coupon is the 0.60 of the upstream.

## The calendar and the monitoring

The calendar runs the twelve months of the upstream, and the monitoring names
the four metrics with their target and the status. The post-deal block reads
what the deal did after it ended: the rank, the velocity and the reviews.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The four deal types carry their eligibility and their requirement | the skill, Rules | the upstream, line 93 | Lightning Deals: |
| The Lightning Deal needs a 4 star rating, the inventory and the FBA enrolment | the skill, Rules | the upstream, line 95 | 4+ star rating, sufficient inventory, FBA enrolled |
| The Best Deal needs the Brand Registry and a 15 per cent discount | the skill, Rules | the upstream, line 102 | Brand Registry, 15%+ discount, competitive pricing |
| The coupon is 5 to 50 per cent with 0.60 per redemption | the skill, Rules | the upstream, line 109 | 5%-50% |
| The Prime Exclusive Discount needs 10 per cent and the Prime members | the skill, Rules | the upstream, line 116 | Minimum 10% discount from regular price |
| The portfolio matrix has the recommendation column | the skill, Rules | the upstream, line 124 | Recommendation |
| The seasonal calendar runs the twelve months | the skill, Rules | the upstream, line 203 | Expected ROI |
| The monitoring tracks the units, the conversion, the revenue and the ROI | the skill, Rules | the upstream, line 245 | Metric |
| A deal is bounded by the margin floor and the inventory | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
""",
            },
            {
                "file": "deal-depth.md",
                "intent": "The discount depth, the return and the slot calendar",
                "covers": "The depth rules and the floor, the return formula, the slot calendar of the programme and a worked example",
                "body": """# The deal depth and the return

## Contents

- The depth rules
- The return formula
- The slot calendar
- A worked example

## The depth rules

| The rule | It is |
| --- | --- |
| The floor | The price below which the sale loses money. It comes from the seller |
| The price band of the set | The band the deal price has to sit in, or the product is out of the set |
| The ceiling of the depth | The deepest discount the margin allows. It is the floor that decides it |
| The weekly cap | The programme limit on the number of deals of a period |
| The season | A peak week is not the week to take the deepest discount |

## The return formula

The return on a deal is the money left after the discount and the fees,
divided by the money left before the discount.

1. The price before the deal is the price of the listing.
2. The price after the deal is the price before the deal times one minus the
   depth.
3. The margin before the deal is the price before the deal minus the fees and
   the costs.
4. The margin after the deal is the price after the deal minus the fees and
   the costs.
5. The return is the margin after the deal divided by the margin before the
   deal.

**A DEEP DISCOUNT ON A THIN MARGIN CAN LEAVE A NEGATIVE MARGIN.** The report
says so in the row, not in a footnote.

## The slot calendar

The slots come from the programme of the marketplace: the daily deals, the
lightning deals, the weekly deals and the seasonal slots. The read carries
the deals that are running, and it does not carry the calendar.

| The slot | It is | The read |
| --- | --- | --- |
| The deal of the day | A discount for a day | The deals surface |
| The lightning deal | A short discount with a high fee | The programme page |
| The weekly deal | A discount for a week | The programme page |
| The seasonal slot | A discount of a season | The programme page |

## A worked example

The price of the listing is 29.99. The fees and the costs of the seller are
11.00, and the fee of the programme takes 8 per cent of the price after the
discount.

A depth of 10 per cent gives a price of 26.99. The fee of the programme is
2.16. The margin before the deal is 29.99 - 11.00 = 18.99, and the margin
after the deal is 26.99 - 11.00 - 2.16 = 13.83. The return is 13.83 / 18.99 =
72.8 per cent.

A depth of 20 per cent gives a price of 23.99, a programme fee of 1.92, and a
margin of 23.99 - 11.00 - 1.92 = 11.07, which is a return of 58.3 per cent.

A depth of 35 per cent gives a price of 19.49, a programme fee of 1.56, and a
margin of 19.49 - 11.00 - 1.56 = 6.93. The depth is still legal, and the
margin has fallen by two thirds. The floor of the seller decides whether
that depth is allowed at all, and the report names the floor beside the row.
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Which deals should I run this month for my kettles on Amazon US?",
                "expected_output": "Should read the listing, the offers and the deals of the marketplace, should assess the four deal types with their eligibility and their requirements, should give the depth, the margin and the return with the arithmetic, should name the missing cost lines, and should say that the slot calendar comes from the programme.",
                "assertions": [
                    "Reads the deals of the marketplace and the listing",
                    "Assesses the four deal types with their requirements",
                    "Gives the depth, the margin and the return with the arithmetic, from the cost lines of the seller's own account",
                    "Names the missing cost lines and says the slot calendar comes from the programme",
                ],
                "files": [],
                "reads": ["the deal read", "the product read", "the seller account"],
            },
            {
                "id": 2,
                "prompt": "How deep can I discount my 29.99 kettle and still make money?",
                "expected_output": "Should read the listing and the price band of the set, should take the floor and the costs from the seller, should give the deepest discount the floor allows, and should show the return of each depth.",
                "assertions": [
                    "Reads the listing and the price band of the set",
                    "Takes the floor and the costs from the seller's own account",
                    "Gives the deepest discount the floor of the seller's own account allows",
                    "Shows the return of each depth, from the cost lines of the seller's own account",
                ],
                "files": [],
                "reads": ["the product read", "the seller account"],
            },
        ],
        "scripts": [
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The listing of one product: the price, the rating, the rank and the category.",
            },
            {
                "file": "offers.py",
                "kind": "wrapper",
                "command": "offers",
                "doc": "The offer list of one ASIN.",
            },
            {
                "file": "deals.py",
                "kind": "wrapper",
                "command": "deals",
                "doc": "The live deals of the marketplace.",
            },
        ],
    },
]
