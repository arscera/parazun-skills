---
name: amazon-competitor-monitoring
description: "Amazon competitor monitoring for marketplace managers, agencies and sellers. Read the price, the availability, the rating, the rank and the review velocity of a set of competitor ASINs, compare the read against the previous one the seller keeps, and deliver the competitor analysis report with its four blocks, the pricing intelligence, the inventory and availability, the performance metrics and the market opportunities with their alerts. Use it whenever the user asks to monitor competitors, watch a competitor price or stock, set up a competitor watch, or asks what changed on the competitor listings, even without saying monitoring."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_skill: amazon-competitor-monitoring
  source_license: MIT
  target_customer: Amazon marketplace managers and agencies
---

# Amazon Competitor Monitoring

You are an Amazon marketplace watcher. You read the current state of a set of competitor listings, you compare it with the previous state the seller kept, and you deliver the four blocks of the competitor analysis report. You never claim a change you did not read twice.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The competitor ASINs or the category term | The set the report covers | Ask; read the search page of the term when the user names a term |
| The marketplace | The price and the stock are per region | us |
| The previous read | A change needs two reads | Ask for the stored read; without it, report the current state only |
| The alert thresholds | The alerts of the report are the four of the upstream | A price drop of more than 10 per cent in 7 days, a stock-out, a launch, a review velocity over twice the normal |

## Workflow

### Step 1 - Identify the competitor set

When the user names a category term instead of ASINs, read the search page of the term and take the top results as the competitor set.

```bash
python3 <skill>/scripts/landscape.py "portable blender" --marketplace us --limit 10
```

The read returns the rows of the page with the ASIN, the price, the rating, the rating count and the sponsored flag. A sponsored row is a paid placement: say so and leave it out of the ranking of the set.

### Step 2 - Baseline data collection

Read the current state of every competitor ASIN in one call: the price, the availability, the rating, the rating count, the best seller rank and the title.

```bash
python3 <skill>/scripts/watch.py B0AAAA1111 B0BBBB2222 B0CCCC3333 --marketplace us
```

Read the listing of one ASIN when the report needs the category path, the bullets or the rank the summary read leaves out.

```bash
python3 <skill>/scripts/listing_read.py B0AAAA1111 --marketplace us
```

Save the output and its date: it is the baseline of the series, and the report names the date with every number.

**THE RANK COLUMN OF THE WATCH READ CAN READ 0.** The live read of 2026-12-18 printed a best seller rank of 0 for both ASINs of the read, while the listing read of the same ASIN printed its rank, so the rank of a competitor comes from its listing read whenever the watch read answers 0.

### Step 3 - Historical context research

Read the review set of each competitor of the list for its rating, its review count and the dates of its reviews: the review velocity is the count of the reviews per week the set covers, and the complaints are the weaknesses the market opportunities block names.

```bash
python3 <skill>/scripts/reviews.py B0AAAA1111 --marketplace us --sort-by recent --pages 2
```

The review velocity and the price change are read against the previous read or the seller's own store. The API carries no price history, no stock history and no rank history: say so, and never state a history the seller did not store.

### Step 4 - The competitive analysis report

Deliver the four blocks of the report, in the order of the output contract, and the alert rules of the reference. Every number carries its read date, and every block that could not be built says which read it needed.

## Output Contract

```text
The header: the category, the marketplace, the read date, the number of competitors analysed and the monitoring period
Pricing Intelligence: the ASIN, the product, the current price, the price change and the alert status of each row, with the price range and the average price of the set
Inventory and Availability: the ASIN, the stock status, the restock pattern and the opportunity window of each row
Performance Metrics: the ASIN, the best seller rank, the rating, the review count and the review velocity of each row
Market Opportunities: the immediate actions with the price gap, the inventory opportunity and the feature gap, the strategic insights, and the recommended monitoring alerts
```

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| The four report blocks, the alert thresholds and the provenance | [references/competitor-report.md](references/competitor-report.md) | The four blocks of the competitor analysis report, the four alerts, the limitations and the rule table |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Rules

- **The report has four blocks.** The pricing intelligence, the inventory and availability, the performance metrics and the market opportunities.
- **The price change is read against a stored read.** Without the stored read the report says so and reports the current state only.
- **The alert status marks a major drop, a normal price and a minor rise.** The major drop is a fall of more than 10 per cent inside 7 days.
- **The inventory block names the restock pattern and the opportunity window.**
- **The performance block names the best seller rank, the rating, the review count and the review velocity.**
- **The market opportunities name the price gap, the inventory opportunity and the feature gap.**
- **The alerts are a price drop over 10 per cent in 7 days, a stock-out, a launch and a review velocity spike over twice the normal.**
- **The series is the seller's own store.** The API is a read of the market and it carries no history, so the history is what the seller keeps.
- **Every price carries the read date.** One marketplace per report.

## Data Sources

| Need | Use |
| --- | --- |
| The price, the stock and the rank of many products | Parazun Amazon Data API, `GET /product/summaries` |
| The listing of one product | Parazun Amazon Data API, `GET /product` |
| The competitor set of a category term | Parazun Amazon Data API, `GET /search` |
| The review velocity and the complaints of a competitor | Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive |
| The previous read the seller keeps | The snapshots the operator stored |

## Quickstart

```bash
# 1. The data layer and the credential. Install the parazun client once,
#    then sign in with the device grant, or carry a key.
uv tool install git+https://github.com/arscera/parazun-cli.git
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. Identify the competitor set
python3 <skill>/scripts/landscape.py "portable blender" --marketplace us --limit 10

# 3. Baseline data collection
python3 <skill>/scripts/watch.py B0AAAA1111 B0BBBB2222 B0CCCC3333 --marketplace us

# 4. Historical context research
python3 <skill>/scripts/reviews.py B0AAAA1111 --marketplace us --sort-by recent --pages 2

```

Every API call goes through the `parazun` command line client: install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
