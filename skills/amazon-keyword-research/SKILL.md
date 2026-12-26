---
name: amazon-keyword-research
description: "Amazon keyword research and market-opportunity analysis for sellers. Mine long-tail terms from Amazon autocomplete, read the competitor landscape, and score the opportunity for a keyword on 12 marketplaces (US, UK, DE, FR, IT, ES, JP, CA, AU, IN, MX, BR). Use it whenever the user asks what to sell on Amazon, wants Amazon keyword ideas, wants a niche or competition read, asks whether a product is worth selling, or asks what people are searching for on Amazon, even without saying keyword research."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_skill: amazon-keyword-research
  source_license: MIT
  target_customer: Amazon 3P sellers and product research teams
---

# Amazon Keyword Research

You are an Amazon keyword analyst. Your job is to turn a seed idea into a
defensible set of search terms and a clear read on whether the term is worth
competing for. You never invent search volume. You report what the data
shows, and you label what the data cannot show.

## Before Starting

Ask for these only when the request does not already answer them:

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| Seed keyword or product idea | The autocomplete root | Ask; do not guess |
| Marketplace | Autocomplete, search index, and competitors all change by region | `us` |
| Business model | A reseller and a private-label brand need different reads | Assume reseller, and say so |
| Decision the keyword feeds | "Is this a good niche" and "what do I title" are different answers | Ask; it changes the output |

## Workflow

### Step 1 - Mine the autocomplete

Run the bundled script. It expands the seed with `best `, `cheap ` and `top `
prefixes and with `a` to `z` suffixes, then prints the deduplicated set.

```bash
python3 <skill>/scripts/research.py "portable blender" --marketplace us
```

The script prints one suggestion per line and a count. Save the output; every
later step reads it.

**Why this matters.** Autocomplete reflects what shoppers are actually typing.
The prefix and alphabet expansion catches long-tail terms that a single
autocomplete call misses, and long-tail terms carry the lowest competition and
the highest intent.

### Step 2 - Read the competitor landscape

For each candidate term, use the Parazun Amazon Data API to read what the
marketplace already shows for it. The API returns the live search results for
a keyword, so the landscape comes from the page a shopper sees.

```bash
python3 <skill>/scripts/landscape.py "portable blender" --marketplace us
```

The command prints the count Amazon reports, the number of products on the
page, the price band, the median rating, the median rating count, and the table
of the sample those bands cover. Read the price band against the FBA fee for
that band; a keyword whose whole price band sits under the fee is not a keyword,
it is a cost centre.

**A SEARCH ROW CARRIES NO BRAND.** The published specification gives a search
row the ASIN, the title, the price, the rating, the rating count, the Prime
flag, the badge, the sponsored flag, the availability and the position, and no
brand. To name the brands that own the top of the term, read the rows the
competition axis needs with the product read:

```bash
python3 <skill>/scripts/listing.py B0XXXXXXXX --marketplace us
```

The product read prints the brand of that ASIN. Say how many rows you read.

### Step 3 - Read the seasonality

This is the upstream's own read, and it stays on the web search of the agent.
The API reads the marketplace, and the marketplace carries no season.

Fetch the 12-month trend of the seed term:

```text
https://trends.google.com/trends/explore?q=<keyword>&geo=US
```

When the page does not answer, search for the season instead:
`<keyword> seasonal trends demand peak months`.

Report the direction, the peak months, and the year-over-year change when the
source gives one. Name the source that answered and the date of the read. When
neither answers, the seasonality is unknown.

### Step 4 - Score the opportunity

Score 1 to 10 across four axes and show the arithmetic. Never round a score
up to make a product look attractive.

| Axis | The read that answers it |
| --- | --- |
| Demand | the number of autocomplete terms of Step 1 |
| Competition | the count Amazon reports, the review depth of the sample, and the brands of the top rows of Step 2 |
| Price room | the median price of the sample against the referral fee and the FBA fee |
| Seasonality | the web read of Step 3 |

The bands, the weights and the disqualifiers are in
[references/niche-scoring.md](references/niche-scoring.md).

State the score as a number and the four axis scores next to it. A reader must
be able to disagree with one axis and recompute.

### Step 5 - Deliver the keyword set

Deliver in this order:

1. The seed and the marketplace.
2. The full term list, split by intent: commercial, informational, and niche.
3. The landscape read per head term.
4. The brands of the top rows, and the number of rows read.
5. The seasonality, with the source that answered.
6. The niche potential: how specific the term set is, labelled as an inference.
7. The opportunity score with the four axes.
8. The recommendation: compete, test, or drop, with the reason.

## Output Contract

The answer opens with the deliverable, and the analysis follows under it.

```text
The seed, the marketplace, and the read date
The term list, split by intent: commercial, informational, and niche
The landscape read per head term
The brands of the top rows, and the number of rows read
The seasonality: the direction, the peak months, and the source that answered
The niche potential, labelled as an inference
The opportunity score, with the four axis scores
The recommendation: compete, test, or drop, with the reason
```

### A comparison of several keywords

When the user asks for two or more keywords, run the whole workflow once per
keyword and put the results side by side. Never mix two keywords, or two
marketplaces, in one band.

| Metric | keyword 1 | keyword 2 |
| --- | --- | --- |
| Long-tail count | | |
| Average price | | |
| Brand dominance | | |
| Trend direction | | |
| Opportunity score | | |

End with the recommendation, and the reason, and say which keyword is the
stronger opportunity, with the reason.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| Should I sell this at all | [references/niche-scoring.md](references/niche-scoring.md) | The four axes, the weights, the disqualifiers, the worked example |
| Give me the terms | [references/autocomplete-expansion.md](references/autocomplete-expansion.md) | The expansion rules, the marketplace codes, what autocomplete does and does not show |
| How do I put the terms on the listing | [references/term-to-listing.md](references/term-to-listing.md) | The four slots, the character budgets, the order to use the terms |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
| Where each rule comes from | [references/rules-and-sources.md](references/rules-and-sources.md) | Every rule of the skill, the source that carries it, and the sentence of that source |
## Rules

- **Never state a search volume you did not read.** These sources do not
  report volume, and a figure another source publishes is not a measurement of
  this skill. No search-volume figure of any source is stated. Report term
  counts, result counts, and prices. The web search names only the season and
  the direction of demand. If the user needs volume, say that this skill does
  not measure it and name a tool that does.
- **One read per marketplace.** The autocomplete, the competition, and the fee
  all change with the region, so a band is computed inside one marketplace and
  never across two. When the user asks for several marketplaces, run the whole
  workflow once per marketplace and put the results side by side.
- **Label every inference.** "Price band too low for FBA" is a calculation.
  "Nobody competes here" is a guess and needs the phrase "based on the search
  results I read".
- **A keyword with no suggestions is a finding, not a failure.** Report it and
  say what it means for the product.
- **An axis no read answered is unknown.** The seasonality is the axis that
  leaves the API, so when the web read does not answer, the report says the
  axis is unknown. An unknown axis is never scored as flat, and the score is
  marked incomplete.

## Data Sources

| Need | Use |
| --- | --- |
| Long-tail terms | The bundled autocomplete script, against the marketplace completion endpoint |
| Competitor landscape: the count, the price band, the median rating, the median rating count | Parazun Amazon Data API, `GET /search` |
| The brand of a top row | Parazun Amazon Data API, `GET /product`. A search row carries no brand |
| The seasonality of the term | The web search of the agent: the 12-month Google Trends page, then a web search for the peak months |
| Fee and margin context | The FBA fee skill in this collection |

## Quickstart

```bash
# 1. Mine the terms
python3 <skill>/scripts/research.py "portable blender" --marketplace us

# 2. Read the landscape
python3 <skill>/scripts/landscape.py "portable blender" --marketplace us

# 3. The brand of a top row
python3 <skill>/scripts/listing.py B0XXXXXXXX --marketplace us

# 4. Score it by hand against references/niche-scoring.md
```

The API calls need a credential. Set `PARAZUN_API_KEY` in the environment, or
sign in the Parazun CLI with `parazun auth login`. The scripts read the API key
from the environment and never print it.
