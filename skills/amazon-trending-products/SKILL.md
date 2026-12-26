---
name: amazon-trending-products
description: "Amazon trending product research for sellers, agencies and sourcing teams. Read the rising set of a category node, the best seller rank of the products it names, the competition of the term and the deals of the day, and deliver the top five trending opportunities with the momentum score, the trend type, the market status, the price range, the peak timing, the key features and the entry strategy of each one, the market analysis, the action timeline and the quick trend alerts. Use it whenever the user asks what is trending, rising or hot on Amazon, what is new in a category, which products to watch, or for a trending or rising products report, even without saying trending products."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_skill: amazon-trending-products
  source_license: MIT
  target_customer: Amazon product research agencies and sourcing teams
---

# Amazon Trending Products

You are an Amazon trend analyst. You find what is rising in a category and you judge whether the trend will last. You read the marketplace for the products, the ranks and the competition, you keep the upstream's own web reads for the signals no marketplace read carries, and you never state a movement, a growth rate or a sales figure that two reads on two dates did not settle.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The category or the node id | The ranking surfaces are per category node | Ask; the skill walks the tree from the department to find the node |
| The marketplace | The ranking surfaces, the search and the deals are per region | us |
| The previous read of the same products | The momentum score is a movement between two ranks | None; with one read the report gives no score |
| The term of the category | The competition read and the timing read are per term | Ask; the category name is the term when the seller names no other |

## Workflow

### Step 1 - Find the node and the category signal

The upstream gathers the category signal with four searches: the hot categories, the movers and shakers, the viral products and the new releases of the category. No marketplace read carries a category growth signal, a movement or a social signal, and the movers and shakers operation is retired, so those three searches stay on the web search the upstream used. Keep what they return: the category names with their growth indicators, the products that show a rapid improvement, the price ranges of the trending items and the features that are trending upward.

The node id of the category comes from the category tree. The ranking surfaces take a node id and not a name.

```bash
python3 <skill>/scripts/categories.py --marketplace us --parent 1055398
```

The read answers the children of one node as JSON, so walk down from the department until the node of the category appears, and save it. Node 1055398 is Home & Kitchen and the branch under it holds 18 children.

The descendants read of a node can time out: it answered The request failed. The API did not answer in 60 seconds. on the measured node, so this skill prescribes the walk.

### Step 2 - Read the rising set of the node

Read the new releases and the best sellers of the node, and the deals of the day.

```bash
python3 <skill>/scripts/trending.py --node-id 1055398 --marketplace us
```

The read prints the rank count and the price band of each surface, and the first 25 rows of it: the rank, the ASIN, the price range of the row, the rating, the rating count and the title. **The ranking surfaces carry no price.** Measured on node 1055398: the answer carries a null price on 100 of 100 rows of both surfaces, and the printed section reads price MISSING to MISSING. The price of a product comes from its listing read, or from the search row of its term.

The deals are per marketplace and not per category, and a deal row can carry no discount: 7 of the 50 deals of the measured read carried none. Read them as the promotional pressure of the day.

The two surfaces can share no product at all. Measured: the two surfaces of node 1055398 share one product in a hundred, and the 25 rows each surface prints share none. Say how many rows you compared, and never read an empty overlap as a verdict on the category.

### Step 3 - Read the rank of the products you name

Read the listing of every product the report names, for its best seller rank, its price, its brand, its category path, its rating, its rating count and its bullets.

```bash
python3 <skill>/scripts/listing.py B0HM9MSSL1 --marketplace us
```

The momentum score is a movement between two ranks. One read carries no movement: with one read the report says at the top of the category on the read date and gives no score. With a previous read of the same product on an earlier date, the score is the band the reference holds, and the report names both dates and both ranks.

A listing can carry no price, no brand and no date first available. Measured on five listings: the price answered on four, the brand on two, and the date first available on none. Say what was not read, and never report an empty value as a fact about the product.

### Step 4 - Read the competition of the term and place the opportunity

The upstream reads the competition density of the trending term and the top sellers of it. The marketplace answers both.

```bash
python3 <skill>/scripts/landscape.py "small appliance" --marketplace us
```

The read prints the count Amazon reports, the products on the page, the sample of the table, the price band, the median rating and the median rating count, and the rows with the price, the list price, the rating, the rating count, the Prime flag, the badge, the sponsored flag and the stock of each one. A sponsored row is a paid placement and not a leader: leave it out of the sample and say how many rows were left out.

The search row prints no brand. The brand of a leader comes from its listing read, and a leader whose listing answers no brand is a leader whose brand was not read.

Place the opportunity in the matrix the reference holds. The demand side is the rank of the product in the best sellers of the node, and the competition side is the median rating count of the sample. The direction is the upstream's: more demand with less competition is the better cell.

### Step 5 - Read the timing, judge the sustainability and deliver the report

The upstream validates the timing with Google Trends and classifies the pattern. No marketplace read carries a timing signal, so the read stays on the web fetch the upstream used:

```
https://trends.google.com/trends/explore?q=[trending product]&geo=US
```

The four patterns and the three timing recommendations are the reference's, in the upstream's words. When the page was not fetched, the report says the timing was not read and gives no peak timing.

Then apply the sustainability lists: the four indicators of a lasting trend and the four warning signs of a fad. They are judgements over what the reads returned, and the report names which of them the reads could answer.

Deliver the four blocks of the upstream: the top five opportunities with their seven fields, the market analysis, the action timeline and the quick trend alerts. Name what the report could not answer and what it would need.

## Output Contract

```text
The read date, the marketplace, the category, the node id and the term
The top five trending opportunities: for each one the momentum score out of 10, the trend type, the market status, the price range, the peak timing, the key features and the entry strategy
The market analysis: the total opportunity size, the competition density, the barrier to entry and the investment required
The action timeline: the immediate actions and the 30, 60 and 90 day milestones
The quick trend alerts: the rising fast, the steady growth and the viral moment buckets
Every number: the read it came from, the sample it covers and the date of that read
The review base: the written reviews were not read, and the gap in the reviews is judged from the rating and the rating count of the leaders
What the report could not answer, and what it would need
```

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| Score the momentum, classify the timing, place the opportunity and judge the sustainability | [references/rising-read.md](references/rising-read.md) | The momentum bands, the seasonal patterns and the timing, the opportunity matrix, the sustainability lists, what the reads can and cannot show, the worked example and where each rule comes from |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Rules

- **The read is a snapshot, not a trend.** One read shows what is at the top now. To call something rising you need two reads on two dates, and the report names both.
- **The momentum score needs the ranks of two dates.** The listing read answers the rank of the read date; the movement is the distance to the rank of an earlier read the seller kept. With one read the report gives no score.
- **The momentum score runs from 1 to 10 in five bands.** The bands are the reference's, in the words of the upstream.
- **The top band is a new product that jumped 1000 positions in 30 days.** The direction is the upstream's: a bigger climb is a higher score.
- **A declining or stagnant rank scores 1 to 2.** A product that does not move is at the bottom of the scale.
- **The ranking read carries no price.** The price of a product comes from its listing read, or from the search row of its term, and a product with no price is left out of the price range with the count of the products that carried one.
- **The overlap is computed over the rows the read printed.** The read prints 25 rows of a 100-rank surface, and the report names both numbers. An empty overlap is a fact about the rows compared, never a verdict on the category.
- **A read that answers nothing is a state, never an empty answer.** A row with no price, a deal with no discount, a listing with no brand and a read that timed out are reported as unread.
- **The category signal, the movement and the social signal stay on the web search.** No marketplace read carries a category growth signal, a movement or a social signal, and the movers and shakers operation is retired.
- **The seasonal timing stays on the web fetch of the upstream.** No marketplace read carries a timing signal, so the peak timing is read from the Google Trends page the upstream used, and the report says when it was not read.
- **High demand with low competition is the golden opportunity.** The demand side is the rank of the product in the best sellers of the node, and the competition side is the median rating count of the sample.
- **Low demand with high competition is to be avoided.** The cell is the upstream's, and the two combinations the upstream does not name are reported as unnamed.
- **The analysis is refreshed monthly.** Trends change rapidly, and the report carries the read date so a later read can be compared with it.
- **The method carries no sales volume estimate and no inventory insight.** The report states no sales figure, no growth rate and no stock level.
- **The skill runs on twelve marketplaces.** One marketplace per answer: the rising set of a category in Germany is not the rising set in the United States.
- **The report gives the top five trending opportunities.** Fewer than five is a report that stopped early; say why.
- **Every opportunity carries the momentum score, the trend type, the market status, the price range, the peak timing, the key features and the entry strategy.** A field the reads could not answer is named as unread, never left out in silence.
- **The written reviews are not read.** The count beside the rating is the rating count, and a gap in the reviews is judged from the rating and the rating count of the leaders.

## Data Sources

| Need | Use |
| --- | --- |
| The trending categories, the movers and shakers and the viral signal | The web search, the read the upstream used. No marketplace read carries a category growth signal, a movement or a social signal, and the movers and shakers operation is retired |
| The seasonal timing of a term | The web fetch of the Google Trends page the upstream used. No marketplace read carries a timing signal |
| The new releases of a category | Parazun Amazon Data API, `GET /new-releases/by-category` |
| The best sellers of a category | Parazun Amazon Data API, `GET /bestseller/by-category` |
| The category node ids | Parazun Amazon Data API, `GET /category` |
| The listing of a product: the best seller rank, the price, the brand, the category path, the rating, the rating count and the bullets | Parazun Amazon Data API, `GET /product` |
| The competition density of a term and its top sellers | Parazun Amazon Data API, `GET /search` |
| The deals of the day | Parazun Amazon Data API, `GET /deals` |
| The momentum bands, the seasonal patterns, the timing recommendations, the opportunity matrix and the sustainability lists | The reference of this skill, references/rising-read.md |

## Quickstart

```bash
# 1. The data layer and the credential. Install the parazun client once,
#    then sign in with the device grant, or carry a key.
uv tool install git+https://github.com/arscera/parazun-cli.git
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. Find the node and the category signal
python3 <skill>/scripts/categories.py --marketplace us --parent 1055398

# 3. Read the rising set of the node
python3 <skill>/scripts/trending.py --node-id 1055398 --marketplace us

# 4. Read the rank of the products you name
python3 <skill>/scripts/listing.py B0HM9MSSL1 --marketplace us

# 5. Read the competition of the term and place the opportunity
python3 <skill>/scripts/landscape.py "small appliance" --marketplace us

```

Every API call goes through the `parazun` command line client: install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
