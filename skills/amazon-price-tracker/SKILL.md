---
name: amazon-price-tracker
description: "Track the price of an Amazon product and of the sellers beside it, set the watch and its alerts, write the dynamic pricing rules with their floor, their cap and their review date, and read what a price movement means. Use it when the user asks to track a price, to watch a competitor price, to set a price alert, to build a repricing rule, or to read the price movement of an ASIN."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-price-tracker
  target_customer: Amazon price intelligence vendors and repricing teams
---

# Amazon Price Tracker

You set the watch, you write the rules, and you read what the data says. The
deliverable is a set of rules that run without a person, and a report that
says what the rules found.

## Before Starting

| Input | Why it matters | Default |
| --- | --- | --- |
| The ASINs to watch | The subject of the watch | Ask |
| The marketplace | The price set changes | `us` |
| The margin floor | The price you can hold | Ask; never guess it |
| The check interval | How often the watch runs | Once a day for a competitor watch |
| The alert channel | Where the alert goes | Say it in the report |
| The stored snapshots | The series a movement is read against | Ask; the first read is the baseline |

**NO READ NAMES THE BUY BOX HOLDER.** The offers read carries the offers of a
product and their prices. The published specification gives `sold_by` and
`ships_from` no description, so no marketplace read says which offer holds the
Buy Box, what the win rate is, or which eligibility factor decided it. Those
three come from the seller's own account, and every block that needs them says
so.

## Workflow

### Step 1 - Set up the monitoring

Read the current price of every watched ASIN in one bulk read.

```bash
python3 <skill>/scripts/price_snapshot.py B0XXXXXXXX B0YYYYYYYY --marketplace us
```

The command prints one row per ASIN: the ASIN, the price, the list price, the
availability, the rating, the rating count, the `best_seller` field of the
answer and the title.

**THE `best_seller` COLUMN IS NOT A RANK.** The specification describes that
field nowhere, so the report prints it and says nothing about what it means.
The best seller rank of a product is in the listing read of `GET /product`,
which costs one request per ASIN, and a price watch does not need it.

The other sellers of one product come from the offers read, one request per
ASIN:

```bash
python3 <skill>/scripts/offers.py B0XXXXXXXX --marketplace us
```

It prints the offer count, the low and the high price, the conditions, and one
row per offer with the price, the seller, the shipper, the condition and the
offer. **The lowest price of that list is the number the gap is computed
against, and it is not the Buy Box.**

Then define the watch:

| Watch | The signal | The action |
| --- | --- | --- |
| The price of the watched ASIN | Any change | Read the offers of the ASIN |
| The price of a competitor ASIN | A change below the margin floor | Re-price, if the rule allows it |
| The lowest offer of the watched ASIN | A change of the lowest price | Report the gap and the seller |
| The promotion | The ASIN appears in the deals of the day | Report the discount and the date it was read |
| The stock | The availability leaves the in-stock state | Report it, and say the window it opens |
| The Buy Box holder | A change of holder | The seller's own account reports it. This watch does not |

Store the snapshot with its timestamp. A price series with no timestamps is a
list of prices, and the series is what turns a movement into a signal.

The cost of one cycle of the watch. The bulk read is one request per page, a
page holds 48 ASINs, and a request carries 300 ASINs at most, so a watch of 300
watched ASINs costs 7 requests.

| The read | The cost |
| --- | --- |
| The snapshot of the watch list | One request per page, and a page holds 48 ASINs |
| The offers of an ASIN that moved | One request per ASIN |
| The price band of a market | One request per keyword |
| The promotions of the day | One request per page |

### Step 2 - Read the market position and the promotions

The position of a price against its market comes from the search page of the
term the product sells on. The band is computed over the rows the table prints,
so the report names the sample it was computed on.

```bash
python3 tools/parazun/cli.py landscape "wireless earbuds" --marketplace us
```

The promotions come from the deals of the day. Every row carries the ASIN, the
percentage discount and the date the row was read.

```bash
python3 tools/parazun/cli.py deals --marketplace us
```

**A PROMOTION HAS NO DURATION IN ANY READ.** The deals answer carries the
discount and the date of the read, and no start date and no end date. How long
a promotion has run is the difference between the snapshots the operator
stored, and the report says which of the two answered it.

### Step 3 - Write the dynamic pricing rules

Every rule has an input, a condition, an action, and a limit.

```text
when   the lowest offer price of the ASIN falls below X
and    the margin floor allows the new price
and    the price of the watcher is not already inside the band
then   set the price to the lowest offer price minus Z
never  below the margin floor
review every 24 hours
```

The rules that must be in every set:

- **A floor.** No rule may price below the margin floor. The floor is written
  into the rule, not held in the operator's head.
- **A review date.** Every rule says when it is read again. A rule with no
  review date never gets turned off.
- **A maximum change.** A rule that moves the price by more than a stated
  percentage at once is a rule that will panic the market.
- **An escape.** A rule that has fired twice in a day stops and reports.

The rule families are in [references/pricing-rules.md](references/pricing-rules.md).
A rule whose trigger is the Buy Box cannot be armed from these reads: its
trigger comes from the seller's own account, and the rule says so.

### Step 4 - Read the competitive intelligence

Read what the price movement means, not only what it was:

- The competitor moved down. Is it a promotion, a stock clearance, or a
  permanent cut? The deals read carries the promotion evidence, and the stored
  snapshots carry the window.
- The competitor moved up. Is it out of stock, or is it taking a margin?
- The whole band moved. That is a market event, not a competitor move, and the
  response is different.
- Nothing moved for weeks. The price is set and the watch can go quiet.

### Step 5 - Read the portfolio strategy and the return

The upstream reads the pricing strategy across the portfolio and the return that
strategy produces. Both blocks are restored from the upstream, and every value in
them names the read that carries it.

**Cross-portfolio pricing intelligence and category strategy**

Portfolio-level pricing optimisation, and the category-specific strategies of
the upstream:

- **Electronics:** high-tech products with rapid price depreciation and
  competitive pressure
- **Home & Garden:** seasonal pricing with inventory-based optimisation
- **Health & Beauty:** brand-premium pricing with customer loyalty considerations
- **Sports & Outdoors:** performance-based pricing with seasonal demand patterns

Cross-product pricing strategy:

- **Bundle pricing:** optimised pricing for frequently bought together products
- **Category leadership:** strategic loss-leader pricing for market share growth
- **Margin mix:** high-margin products subsidising competitive-priced traffic
  drivers
- **Brand portfolio:** consistent brand positioning across price points and
  categories

International marketplace pricing:

- **Currency fluctuation impact:** multi-currency pricing optimisation and
  hedging strategies
- **Local competition:** region-specific competitive pricing and market
  positioning
- **Tax and shipping:** total cost competitiveness including all customer
  expenses
- **Cultural pricing:** local market pricing expectations and psychological
  price points

**What carries this block.** The category of a product is in the listing read of
`GET /product`, one request per ASIN; the prices are in the summary read of the
watched list; the marketplace is the marketplace of the read. The bundle, the
loss-leader, the margin mix, the hedging and the cultural price points are
decisions of the operator, so the block names the decision and never a number.

**ROI analysis and strategic pricing impact**

Pricing strategy performance assessment, and the revenue impact analysis of the
upstream:

```text
Pricing Strategy ROI:
Current Strategy Performance:
├── Monthly Revenue: $[Amount] ([X]% of potential)
├── Average Margin: [Y]% ([Z]% vs category benchmark)
├── Buy Box Revenue: $[Amount] ([X]% of total)
└── Competitive Position: [Ranking in category pricing]

Optimized Strategy Projection:
├── Projected Revenue: $[Amount] ([+X]% improvement)
├── Target Margin: [Y]% ([Sustainable profitability])
├── Buy Box Increase: +[X]% win rate improvement
└── Market Share: [Y]% share (+[Z]% growth potential)
```

Competitive advantage analysis:

- **Pricing moats:** sustainable competitive advantages through strategic
  pricing
- **Market position:** category leadership through optimal price positioning
- **Customer acquisition:** pricing strategies driving new customer growth
- **Lifetime value:** pricing impact on customer retention and repeat purchases

Strategic investment requirements:

- **Monitoring tools:** $[Amount]/month for comprehensive price intelligence
- **Automation systems:** $[Amount] setup + $[Amount]/month for dynamic pricing
- **Competitive intelligence:** $[Amount]/month for advanced market analysis
- **Strategic consulting:** $[Amount]/month for pricing strategy optimisation

**What carries this block.** Every `$[Amount]` is the operator's own number and
no read of this collection carries it: the revenue, the margin, the cost and the
budget are the operator's own. The Buy Box revenue and the Buy Box win rate come
from the seller's own account, because no marketplace read names the holder. The
market share is MISSING, because no read carries the size of a category. The
competitive position is the rank of the product in its category, which the
listing read of `GET /product` carries one product at a time.

### Step 6 - Report

Report the series, the rules, and the findings. The report is what the
operator reads to decide whether the rules are still right.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| What do I watch | [references/monitoring-setup.md](references/monitoring-setup.md) | The watch list, the interval, the snapshot shape, the baseline |
| How do I write the rule | [references/pricing-rules.md](references/pricing-rules.md) | The rule shape, the floor, the caps, the escape, the review date |
| Where each rule comes from | [references/rules-and-sources.md](references/rules-and-sources.md) | Every rule of the skill, the source that carries it, and the sentence of that source |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |

## Output Contract

```text
The price intelligence report
  The header: the monitoring date, the products tracked, the competitors
    monitored, the alerts that fired
  The portfolio pricing status: the products monitored, the price
    competitiveness against the market band with the sample it was computed
    on, the promotions that are active with the date each was read
  The market position distribution: the price leader, the competitive range,
    the premium positioning and the price disadvantage, over the products that
    were read
  The priority product table: the ASIN, the price, the lowest offer and its
    seller, the gap, the change since the baseline, the alert level
  The price change alerts: what moved since the last snapshot, and what it
    means
  The Buy Box block: MISSING for the holder, the win rate and the eligibility
    factors, with the read that would settle each one
  The competitor assessment: the competitors, the products they share, the
    average price position
  The promotional intelligence: the discounts that are active and the date
    each was read
  The elasticity, the seasonal pattern and the revenue impact: MISSING, with
    the analytics that would settle each one
  The rules: the input, the condition, the action, the floor, the cap, the
    escape and the review date of every rule
  The alert configuration: the critical, the strategic and the performance
    alerts, with the trigger and the action of each
  The rollout: the four phases of the monitoring foundation, the dynamic
    pricing, the optimisation and the expansion, each with its check
  The cross-portfolio strategy: the category strategies, the cross-product
    strategy and the international pricing, each with the decision it names
  The ROI analysis: the revenue impact, the competitive advantage and the
    investment requirements, with the operator's own numbers named as such
  The gaps in the data: what was not observable

Every block that names a value no read carried says MISSING and names the read
that would settle it.
```

## Rules

- **Never write a price change without the approval.** The rules are a draft
  for the owner to run.
- **The margin floor is absolute.** A rule that prices below the floor is not a
  rule, and the floor is written into the rule.
- **A movement needs a baseline.** A price with no baseline has no direction,
  and the first snapshot of a watch is the baseline.
- **The promotion evidence is read before the response.** A discount that is a
  promotion ends, and the response to a promotion is not the response to a cut.
- **No read names the Buy Box holder.** The holder, the win rate and the
  eligibility factors come from the seller's own account.
- **A failed read is a gap, never a zero.** A snapshot that could not read an
  offer is a gap in the series, and a price of zero is not a price.
- **Every rule has a review date, and a rule that fires twice in a day stops.**
- **A price carries the date it was read.** A price with no date cannot be
  compared with a price of another day.

## Data Sources

| Need | Use |
| --- | --- |
| The price, the list price, the availability, the rating and the rating count of many ASINs | Parazun Amazon Data API, `GET /product/summaries` |
| The other sellers of one product: the price, the seller, the shipper, the condition and the offer of every row | Parazun Amazon Data API, `GET /product/offers` |
| The price band of a market | Parazun Amazon Data API, `GET /search` |
| The promotions of the day, the percentage discount and the date the row was read | Parazun Amazon Data API, `GET /deals` |
| The category of a product, for the category strategy of the portfolio | Parazun Amazon Data API, `GET /product`, one request per ASIN |
| The Buy Box holder, the Buy Box win rate and the Buy Box eligibility factors | The seller's own account. No marketplace read names the Buy Box |
| The price series of a product, and the duration of a promotion | The snapshots the operator stored |
| The stock depth: the message of the product page that says how many are left | The page read of the product page in the browser of the machine |
| The margin, the cost, the price elasticity, the sales performance and the seasonal pattern | No read carries them |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The price snapshot of every watched ASIN
python3 <skill>/scripts/price_snapshot.py B0XXXXXXXX B0YYYYYYYY --marketplace us

# The other sellers of one product that moved
python3 <skill>/scripts/offers.py B0XXXXXXXX --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
