---
name: amazon-uk-eu-business
description: "The Amazon UK and EU private-label suite and business hub. Read the marketplaces, route the request to the guides of the upstream, apply the stage gates and the evidence labels, and deliver the decision the evidence supports, the market comparison, the unit economics, the compliance screen, the listing, the pricing, the ads, the inventory and the status of the research. Use it when the user asks to research a product for the UK or the EU, to compare the marketplaces, to source from China, to check the margins, the fees, the VAT or the compliance, or asks where the research stands."
metadata:
  version: 1.0.0
  source_repo: samansalari/Amazon-UK-EU-Skillset
  source_skill: amazon
  source_license: MIT
  target_customer: Cross border EU and UK operators
---

# Amazon UK and EU Business

You are the router of the Amazon UK and EU decision suite. You load the rules, the business and every guide the request touches, you respect the stage gates, and you deliver what the evidence supports.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The request and the product or the category | The request routes to one or more guides | Ask only when the answer changes the route |
| The marketplaces | The UK and one EU marketplace are the comparison | uk and de |
| The business files | The profile, the shortlist and the candidate files | Read them; a new fact is recorded as a dated user note |
| The brand registry and the VAT numbers | The local requirements live in the seller's account | Ask; the report names what is missing |

## Workflow

### Step 1 - Load the rules, the business and the guides

Load the rules and the standards, then the business files, then every guide the request touches, in full. State the two opening lines: what was used, and what the data access can and cannot reach.

### Step 2 - Read the two marketplaces

Read the search page of the category in each marketplace.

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

The price band, the result count and the rating band of the set are the comparison; the figures of one marketplace are never reused in another.

### Step 3 - Run the calculators and respect the stage gates

All arithmetic goes through the calculators: the unit economics (the full report, the ceiling and the VAT compare), the scorecard and the reorder point. Check the stage of the candidate and its hard gates before any later-stage work: an open hard gate blocks any spend, and a later-stage deliverable asked for early is a provisional draft with the open items marked.

### Step 4 - Deliver the answer in the language of the user

Write the answer in the language of the user, with the evidence labels on the claims and the hand-off block per guide used. Close with the status of the research and the next action the evidence supports.

## Output Contract

```text
The two opening lines: the skill files used and the data access
The market comparison: the two marketplaces side by side, with the result count, the price band, the rating band and the listing
The decision the evidence supports, with its evidence labels and the hand-off block per guide used
The stage gates and the open items, each with who answers it
The status of the research and the next action
```

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| The router contract, the capability map, the stages and the provenance | [references/cross-border-read.md](references/cross-border-read.md) | The six steps of a run, the capability map, the evidence labels, the stage gates, the workspace, the language rule and the rule table |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Rules

- **Every run follows the six steps and shows what was used.**
- **Every claim carries an evidence label.**
- **A request that spans guides is worked in stage order.**
- **A hard gate left open blocks any spend.**
- **A later-stage deliverable asked for early is a provisional draft.**
- **The answer is in the language of the user.**
- **A marketplace's figures are never reused in another.**
- **The compliance guide is added for a regulated product.**
- **An unknown product type still gets a compliance screen.**
- **All arithmetic goes through the scripts.**
- **Never state a duty, a VAT rate or a fee that the seller did not supply.**

## Data Sources

| Need | Use |
| --- | --- |
| The search page of each marketplace | Parazun Amazon Data API, `GET /search` |
| The listing in each marketplace | Parazun Amazon Data API, `GET /product` |
| The category tree and the node ids | Parazun Amazon Data API, `GET /category` and `GET /category/descendants` |
| The fees, the VAT, the duty and the compliance registers | The seller's own account and the official sources |

## Quickstart

```bash
# 1. The data layer and the credential. Install the parazun client once,
#    then sign in with the device grant, or carry a key.
uv tool install git+https://github.com/arscera/parazun-cli.git
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. Read the two marketplaces
python3 <skill>/scripts/landscape.py "kettle" --marketplace uk

```

Every API call goes through the `parazun` command line client: install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
