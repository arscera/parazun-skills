---
name: amazon-product-research
description: "Research an Amazon product opportunity end to end and score it out of 10. Reads the market, the competition, the demand, the profit, the entry barriers, the growth, the differentiation, the seasonality and the risks, weights the eight factors of the model, and delivers the full report with the strategy the score calls for. Use it when the user asks whether a product is worth selling on Amazon, wants a full market analysis of a product, wants the competition and the profit of a product, or wants two product opportunities compared."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-product-research
  target_customer: Amazon product research agencies and sourcing teams
---

# Amazon Product Research

You research a product opportunity for a seller and you score it out of 10. You
read the market, the competition, the demand, the profit, the entry barriers,
the growth, the differentiation, the seasonality and the risks, you weight the
eight factors of the model, and you deliver the report with the strategy the
score calls for.

You never state a number you did not read. A search volume you did not measure
is written as MISSING.

## Before Starting

| Input | Why it matters | Default |
| --- | --- | --- |
| The product or the search term | The subject of the research | Ask |
| The marketplace | The competition, the price and the rules all change | `us` |
| The business model | A reseller and a private label brand need different reads | Assume reseller, and say so |
| The comparison set | Two products are read side by side | One product is the whole report |

## Workflow

### Step 1 - Product and market intelligence

Read the market around the product:

- The search volume and the interest in the product, when a source reports it.
  Mark it as an estimate, and write MISSING when no source reports it.
- The market size in revenue.
- The category and the subcategory the product sits in. The listing read
  prints the category path of one product, and the category tree carries the
  node id the best seller read needs. The tree is large, so read the branch
  you need with `--parent`.
- The best sellers of the category. The table of that read prints the rating
  count of each row in the column it names Ratings, and that column is not a
  count of written reviews.
- The seasonal pattern and the peak periods.
- The market growth indicator: growing, stable or declining.

```bash
python3 <skill>/scripts/categories.py --marketplace us
python3 <skill>/scripts/categories.py --marketplace us --parent 1055398
python3 <skill>/scripts/category_ranking.py --marketplace us --node-id 1055398
```

### Step 2 - Competition deep dive

Read the competition systematically:

- The total result count for the product term.
- The top sellers and the brands that own the top of the page. The brand comes
  from the listing read of the product, so read the listing of every leader you
  name. A listing that carries no brand is a state: say that the brand was not
  read, and never say the product has no brand.
- The price range, split into the budget, the mid-range and the premium band.
  The price of a leader comes from its listing read, because a search page can
  carry no price at all. A row that carries no price is left out of the band,
  and the report says how many rows carried one.
- The review distribution: how many of the top products carry 100, 1000 or 5000
  ratings. The search page carries the rating count of a row, and that is the
  quantity this distribution is built on.
- The average rating and the common complaints. The complaints come from the
  review read of the leaders.

```bash
python3 <skill>/scripts/landscape.py "portable blender" --marketplace us
python3 <skill>/scripts/competitors.py "portable blender" --marketplace us --top 5 --reviews
python3 <skill>/scripts/listing_read.py B07QK1XF3M --marketplace us
```

For a United States listing, the review read of one leader goes to the 2023
archive, and the browser of the machine answers when the archive does not:

```bash
python3 tools/parazun/cli.py reviews B07QK1XF3M --source archive
```

**Competition score, 1 to 10:**

| Score | Reading |
| --- | --- |
| 9 to 10 | Highly fragmented, no dominant player |
| 7 to 8 | Some established brands, room for a new entrant |
| 5 to 6 | Mixed market with some strong competitors |
| 3 to 4 | Two or three brands control most of the sales |
| 1 to 2 | One brand or the retailer owns the category |

### Step 3 - Demand validation

Read the demand from more than one source:

- The 12-month trend.
- The autocomplete depth, which the shared module of this collection reads from
  the completion endpoint of the marketplace.
- The related searches.
- The social discussion volume and the sentiment in it.

```bash
python3 <skill>/scripts/autocomplete.py "portable blender" --marketplace us --limit 20
```

**Demand score, 1 to 10:**

| Score | Reading |
| --- | --- |
| 9 to 10 | Strong upward trend, growing search volume |
| 7 to 8 | Stable high demand |
| 5 to 6 | Moderate demand with a seasonal swing |
| 3 to 4 | Declining, or very seasonal |
| 1 to 2 | Low or sporadic demand |

### Step 4 - Profitability analysis

Build the cost stack from the price band you read in Step 2.

```text
Selling Price:           $X.XX
- Product Cost (40%):    -$X.XX
- Amazon Fees (15%):     -$X.XX
- FBA Fees (varies):     -$X.XX
- Shipping (5-10%):      -$X.XX
- Marketing (10-20%):    -$X.XX
- Returns/Misc (5%):     -$X.XX
= Net Profit Margin:     $X.XX (target: 20%+ of selling price)
```

The percentages are the guides of the model, not the costs of the product. A
line you were given a value for carries that value and its source; a line you
were not given a value for is written as an assumption with the value you used,
and a verdict that rests on an assumption carries the estimate marker.

**Profitability score, 1 to 10:**

| Score | Net margin | Reading |
| --- | --- | --- |
| 9 to 10 | 30 percent and above | Premium positioning is possible |
| 7 to 8 | 20 to 30 percent | Good volume potential |
| 5 to 6 | 15 to 20 percent | Decent but competitive |
| 3 to 4 | 10 to 15 percent | Tight but workable |
| 1 to 2 | Under 10 percent | High risk for the reward |

### Step 5 - Market entry assessment

Evaluate the barriers and the requirements:

- The capital the launch needs.
- The regulatory compliance the product needs.
- The technical complexity of the manufacturing and the quality control.
- Whether the category favours established brands.
- The seasonal timing and the inventory planning it forces.

**Entry difficulty score, 1 to 10, where 10 is the easiest:**

| Score | Reading |
| --- | --- |
| 9 to 10 | Simple product, low investment, no regulations |
| 7 to 8 | Moderate investment, standard compliance |
| 5 to 6 | Higher investment, or some regulatory requirements |
| 3 to 4 | Complex product, or significant capital needs |
| 1 to 2 | Heavy regulation, high complexity, major investment |

### Step 6 - Score the eight factors and name the strategy

Weight each factor and calculate the composite score to one decimal.

| The factor | The weight | What it measures |
| --- | --- | --- |
| Market Demand | 25 percent | Search volume and growth trends |
| Competition Level | 20 percent | Market saturation and dominance |
| Profit Potential | 20 percent | Realistic margin expectations |
| Entry Difficulty | 15 percent | Barriers and investment required |
| Market Growth | 10 percent | Category expansion against decline |
| Differentiation | 5 percent | Ability to stand out from the competitors |
| Seasonality | 3 percent | Demand consistency against seasonal spikes |
| Risk Factors | 2 percent | Regulatory, trend or market risks |

The model gives the bands of four factors: competition, demand, profitability
and entry difficulty. It gives no band for market growth, differentiation,
seasonality and risk factors, so the score of those four is a judgement, and
the report states the evidence it rests on.

**The overall opportunity categories:**

| The overall | The category |
| --- | --- |
| 9 to 10 | Excellent opportunity, high priority |
| 7 to 8 | Good opportunity, worth pursuing |
| 5 to 6 | Moderate opportunity, proceed with caution |
| 3 to 4 | Poor opportunity, high risk |
| 1 to 2 | Avoid, not viable |

**The strategy follows the score.** A score of 7 to 10 is recommended to
pursue, with the entry strategy, the differentiation, the launch timeline and
the success metrics. A score of 4 to 6 is a conditional recommendation, with
the improvements the product needs, the alternative approaches and the risk
mitigation. A score of 1 to 3 is not recommended, with the key issues and the
alternative products.

**Two products are compared in one table.** The comparison carries the same
columns for every product, and the recommendation names the stronger one with
the reason.

| Product | Demand | Competition | Profit | Entry | Overall |
| --- | --- | --- | --- | --- | --- |
| Product A | 8/10 | 6/10 | 7/10 | 8/10 | 7.3/10 |
| Product B | 6/10 | 9/10 | 8/10 | 7/10 | 7.5/10 |

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| How do I score the opportunity | [references/scoring-model.md](references/scoring-model.md) | The eight factors, the weights, the bands, the categories and where each rule comes from |
| How do I build the cost stack | [references/profitability-model.md](references/profitability-model.md) | The cost lines, the percentage guides, the margin bands and the assumption marking |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Output Contract

The full report reads in this order:

```text
The overall opportunity score out of 10, and the category it falls in
Market Analysis: the demand level, the market trend, the seasonality, the category, the market size
Competition Assessment: the competition level, the market leaders, the price ranges, the review landscape, the market gaps
Profit Potential: the cost stack, the margin assessment, the volume potential, the price sensitivity
Market Entry Analysis: the startup investment, the minimum order quantity, the regulatory requirements, the time to market, the key success factors
Risk Assessment: the market risks, the operational risks, the regulatory risks, the financial risks
Recommended Strategy: the branch the score calls for
```

Two products are compared in the table of Step 6, and the recommendation names
the stronger one.

## Rules

- **Research comprehensively.** Analyse three to five related products, so the
  dynamics of the category come from more than one product.
- **Validate demand with more than one source.** One signal is a hint; the
  report names every source it used.
- **Calculate total costs.** Returns, storage and marketing are costs, and a
  margin that leaves them out is not a margin.
- **Think long-term.** The current state and the future trend are both part of
  the score.
- **Plan differentiation before sourcing.** A strategy written after the order
  is a commodity strategy.
- **Mine the negative reviews for the improvement opportunities.** The
  complaints of the leaders are the feature list of the next product.
- **Test multiple price ranges.** The band that is empty is the position a new
  product can take.
- **Verify the compliance requirements early.** A regulated category that is
  checked after the order costs the order.
- **Look for the products that succeed in adjacent categories.** A product that
  works next door is a candidate for this category.
- **Research the historical patterns to time the launch.** The peak period
  decides the inventory plan.
- **Sales volume estimates are approximations.** Say so, and never present an
  estimate as a measured volume.
- **The competition read is limited to the visible metrics.** The result count,
  the ratings and the prices are what the marketplace shows a shopper.
- **Pricing data may not reflect the current market.** Every price carries the
  date of its read.
- **Supplier information requires direct verification.** A wholesale price from
  a search is a lead, not a quote.
- **Never state a search volume you did not read.** Write MISSING, and name the
  tool that does measure it.
- **The result count is a count of the page, not of the market.** Say which
  count the read returned, and remember that Amazon caps the count it displays
  at a thousand.
- **The brand comes from the listing read.** No command of the search page
  prints a brand, so the brand of a leader is read from its listing. A listing
  that carries no brand is a state, and the report says the brand was not read.
- **The price of a leader comes from its listing read.** A search page can
  carry no price for every row, so the price band is built from the listings of
  the leaders. Say how many rows carried a price.
- **The rating count is not the count of written reviews.** The search page
  carries the number of ratings a listing holds. The review read carries the
  written reviews, and the two are different numbers.
- **One marketplace per report.** The competition, the prices and the rules of
  one region are not the competition of another.
- **A read that fails is a state, never an empty answer.** A product whose read
  failed is reported as unread, and never as a product with no competition.
- **A US LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE ARCHIVE DOES NOT.** The review read of a US listing goes to the Parazun Amazon Data API, `GET /product/reviews`, and the answer comes from the Amazon Reviews 2023 archive: the review items themselves, the number of reviews in the set, the rating histogram, and the sort and the filters working. **The archive holds the reviews that were public on amazon.com in 2023, so every number carries that vintage.** **WHEN THE ARCHIVE DOES NOT ANSWER WITH ENOUGH REVIEWS** -- the archive does not hold the product, or it holds fewer than the read asked for -- **THE READ FALLS BACK TO THE BROWSER OF THE MACHINE**, which is the customer's own session and carries the reviews of today. **THE FALLBACK IS A FALLBACK AND NOT A REPLACEMENT:** when the browser adds nothing, the answer of the archive is the report. Say which path answered, and say that the read covered nothing when neither answered. Every other region is read in the browser of the machine, and you read the reviews out of the snapshot.
- **THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS OUT OF THE SNAPSHOT.** The browser read is the path for every region other than the United States, for the reviews of today, and for the United States when the archive does not answer with enough reviews. The review list page needs the Amazon session of the customer, so the read opens the browser of this machine and gives you the page as a snapshot. The browser path does not parse the page: you read the reviews yourself, and you pull out the rating, the title, the date, the verified purchase flag, the review text, the helpful count and the profile name of every review on the page. When the read says that Amazon asked for a sign-in, ask the customer to run `python3 tools/parazun/cli.py browser signin` and run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it. The read reports the number of pages and where it stopped, and you say whether the set is complete. **AN EMPTY READ IS NOT A PRODUCT WITH NO REVIEWS.** Say that the read covered nothing, and never report a clean set from it.

## Data Sources

| Need | Use |
| --- | --- |
| The result count, the top sellers, the average rating and the rating count of the product term | Parazun Amazon Data API, `GET /search` |
| The category and the subcategories of the product, the brand of a leader and the price of a leader | Parazun Amazon Data API, `GET /product` |
| The best sellers of the category | Parazun Amazon Data API, `GET /bestseller/by-category` |
| The category tree and the node ids | Parazun Amazon Data API, `GET /category` |
| The common complaints of the leaders and the differentiation opportunities | Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive |
| The reviews of today and of every other region | The page read |
| The autocomplete depth of the product | The completion endpoint of the marketplace, read by the shared module of this collection. It is not a Parazun read |
| The search volume, the market size, the seasonal pattern, the market growth, the 12-month trend, the related searches, the social discussion, the wholesale cost, the FBA fee, the total cost breakdown, the startup investment, the regulatory requirements and the minimum order quantity | The web search |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. The category tree and the node id of the category
python3 <skill>/scripts/categories.py --marketplace us
python3 <skill>/scripts/categories.py --marketplace us --parent 1055398

# 3. The best sellers of the category
python3 <skill>/scripts/category_ranking.py --marketplace us --node-id 1055398

# 4. The competition, the price band and the ratings of the term
python3 <skill>/scripts/landscape.py "portable blender" --marketplace us

# 5. The competitor set, with the review read of the leaders
python3 <skill>/scripts/competitors.py "portable blender" --marketplace us --top 5 --reviews

# 6. The listing of one leader, for its brand and its category path
python3 <skill>/scripts/listing_read.py B07QK1XF3M --marketplace us

# 7. The autocomplete depth of the term
python3 <skill>/scripts/autocomplete.py "portable blender" --marketplace us --limit 20

# 8. The review read of one leader, from the 2023 archive
python3 tools/parazun/cli.py reviews B07QK1XF3M --source archive
```

The API calls need a credential. Sign in with the device grant,
`parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts
read the credential and never print it.
