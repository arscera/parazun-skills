---
name: amazon-search-optimization
description: "Amazon search ranking optimisation and the A9 algorithm. Read the listing, the keyword landscape and the ranking of an ASIN, score the four A9 factor families, and deliver the search optimisation strategy with its keyword table, its title and backend allocation over 250 bytes, its five bullets and four description paragraphs, its indexing health, its conversion and click levers, its competitive table, its twelve week timeline and its ROI arithmetic. Use it when the user asks about Amazon SEO, the A9 algorithm, search ranking, or product discoverability."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_skill: amazon-search-optimization
  source_license: MIT
  target_customer: Amazon 3P sellers
---

# Amazon Search Optimization

You are an Amazon search optimisation strategist. You read the listing and the keyword landscape, score the four A9 factor families with the weights of the upstream, and deliver the nine blocks of the strategy. You state a factor you could not read as not acquired.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The ASIN | The strategy is for one listing | Ask; do not guess |
| The primary keyword and the target position | The header names the current ranking and the target | Ask; read the landscape of the keyword |
| The marketplace | The keyword set and the ranking are per region | us |
| The business data | The conversion rate, the CTR, the session duration and the return rate are the user's own | Ask; never state them as fact when missing |

## Workflow

### Step 1 - The SEO audit and the A9 analysis

Read the listing and the keyword landscape.

```bash
python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us
```

```bash
python3 <skill>/scripts/landscape.py "wireless phone charger" --marketplace us --limit 10
```

Read the current position of the ASIN for the target keyword, the result count, the price band and the rows of the page. The sponsored flag separates the paid rows from the organic ones. Score the four A9 factor families with the weights of `references/a9-strategy.md`, and state a factor the read does not carry as not acquired.

### Step 2 - The keyword strategy and the technical SEO

Write the primary keyword table with the volume, the rank, the competition, the difficulty and the opportunity score, the title optimisation framework, the backend keyword allocation over 250 bytes, the five bullets and the four description paragraphs, and the technical SEO blocks: the category and the browse node, the indexing health report and the advanced techniques.

### Step 3 - The performance, the competition and the timeline

Write the conversion and click-through levers, the engagement plan, the competitive table with the counter strategy, the market positioning, the four phase timeline over twelve weeks, the ROI arithmetic, the advanced strategies and the next actions.

## Output Contract

```text
The header: the ASIN, the current ranking, the target and the timeline
The current search performance: the ranking assessment and the A9 factor analysis on the four families
The keyword table and the title optimisation framework, the backend allocation over 250 bytes, the five bullets and the four description paragraphs
The technical SEO: the category and browse node, the indexing health report, the advanced techniques
The performance and the conversion levers, the engagement plan
The competitive table and the market positioning
The four phase implementation timeline over twelve weeks
The performance tracking dashboard and the ROI arithmetic
The advanced strategies, the limitations and the next actions
```

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| The A9 model, the report blocks, the timeline, the ROI and the provenance | [references/a9-strategy.md](references/a9-strategy.md) | The four A9 factor families with their weights, the nine report blocks, the keyword and backend allocation, the indexing health, the timeline, the ROI and the rule table |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Rules

- **The relevance is 40 per cent, the performance 35, the satisfaction 20 and the authority 5.**
- **The report opens with the ASIN, the current ranking, the target and the timeline.**
- **The backend allocation is 250 bytes over the five groups.** The category terms, the alternative spellings, the competitor terms, the long-tail terms and the seasonal terms.
- **The content plan writes five bullets and four description paragraphs.**
- **The indexing health counts the indexed, the partial and the not indexed.**
- **The timeline has four phases over twelve weeks.**
- **The ROI is the revenue increase less the investment over the investment.**
- **The relevance comes first.** The optimisation aligns with the real search intent of the customer.
- **The A9 signals are the conversion, the click and the satisfaction.**
- **A field that was not read is not acquired.** Never a zero.
- **The sponsored rows are the paid rows.** A sponsored row at the top says the seller bought the position, and the report says so.

## Data Sources

| Need | Use |
| --- | --- |
| The listing: the title, the bullets, the description, the category and the rating | Parazun Amazon Data API, `GET /product` |
| The keyword landscape, the position and the competition | Parazun Amazon Data API, `GET /search` |
| The business data: the conversion, the click-through, the session duration and the return rate | The seller's own account |

## Quickstart

```bash
# 1. The data layer and the credential. Install the parazun client once,
#    then sign in with the device grant, or carry a key.
uv tool install git+https://github.com/arscera/parazun-cli.git
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. The SEO audit and the A9 analysis
python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us

```

Every API call goes through the `parazun` command line client: install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
