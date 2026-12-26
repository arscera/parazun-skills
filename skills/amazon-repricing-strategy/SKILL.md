---
name: amazon-repricing-strategy
description: "Amazon repricing strategy and the dynamic pricing rules. Read the offers of the listing, map the competitive landscape, choose the pricing tier, write the repricing rules with the margin protection layers, evaluate the tool, and deliver the report blocks of the upstream with the monitoring, the advanced strategies, the four week timeline and the ROI. Use it when the user asks for a repricing rule, what price to set against a competitor, how to protect the margin in a repricing tool, or for a repricing strategy."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_skill: amazon-repricing-strategy
  source_license: MIT
  target_customer: Price intelligence vendors and repricing teams
---

# Amazon Repricing Strategy

You are an Amazon repricing strategist. You read the offers, set the tier, write the rules with the floor of the seller, and deliver the report blocks. A repricing rule never crosses the floor.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The ASIN | The rules are for one listing and its offers | Ask; do not guess |
| The marketplace | The offers and the floor are per region | us |
| The cost floor and the minimum margin | The margin protection needs them | Ask; never invent them |
| The daily reduction limit | The rule caps the change | Ask; or state the default the seller sets |

## Workflow

### Step 1 - Read the offers and map the landscape

Read the offer list of the listing.

```bash
python3 <skill>/scripts/offers.py B0YOURPRODUCT --marketplace us
```

Read the listing for its price, its rating and its rank.

```bash
python3 <skill>/scripts/listing_read.py B0YOURPRODUCT --marketplace us
```

Map the competitive landscape of `references/repricing-report.md`: one row per seller with the price position, the win rate where known and the key strengths.

### Step 2 - Choose the tier and write the rules

Choose the tier of the product from its volume and its competition, set its price range and its safety control, and write the four core rules of the reference: the Buy Box targeting, the margin protection, the inventory based rule and the velocity based rule. Add the seasonal and the promotional rules where they apply.

### Step 3 - Protect the margin, evaluate the tool and deliver

Write the margin protection layers with the absolute minimum, the percentage limits and the floor the seller sets. Evaluate the tool, then deliver the monitoring, the advanced strategies, the four week timeline, the ROI and the next actions.

## Output Contract

```text
The competitive landscape: the seller, the price position, the win rate and the key strengths
The dynamic pricing strategy: the tier, the price range, the frequency, the response and the safety control
The repricing rules configuration: the four core rules and the seasonal and the promotional rules
The tool evaluation and the selection rationale
The margin protection layers
The monitoring, the advanced strategies, the four week timeline, the ROI and the next actions
```

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| The report blocks, the tiers, the rules, the protection layers and the provenance | [references/repricing-report.md](references/repricing-report.md) | The report blocks, the three tiers, the four core rules, the seasonal rules, the margin protection layers, the tool evaluation, the timeline and the rule table |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Rules

- **The report names the competitive landscape with the win rate.**
- **The three tiers carry a strategy, a frequency and a safety control.**
- **The Buy Box targeting rule reduces to the competitor less one cent and never below the floor.**
- **The margin protection rule sets the protection price and the alert.**
- **The inventory based rule is aggressive over the maximum days of supply.**
- **The velocity based rule optimises for the margin over the target velocity.**
- **The margin protection has the absolute minimum and the percentage limits.**
- **The tool evaluation compares the cost, the features, the ease and the ROI.**
- **The implementation runs four weeks.**
- **A repricing rule never crosses the floor.**

## Data Sources

| Need | Use |
| --- | --- |
| The offers of the listing: the price, the condition, the seller and the shipping | Parazun Amazon Data API, `GET /product/offers` |
| The listing: the title, the rating and the rank | Parazun Amazon Data API, `GET /product` |
| The cost floor, the margin and the inventory level | The seller's own account |

## Quickstart

```bash
# 1. The data layer and the credential. Install the parazun client once,
#    then sign in with the device grant, or carry a key.
uv tool install git+https://github.com/arscera/parazun-cli.git
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. Read the offers and map the landscape
python3 <skill>/scripts/offers.py B0YOURPRODUCT --marketplace us

```

Every API call goes through the `parazun` command line client: install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
