---
name: amazon-global-selling
description: "Decide and run an Amazon marketplace expansion. Compares the candidate marketplaces on one decision model, builds a landed-economics model with the assumptions written down, maps the tax, customs, product, packaging, and account questions that need a qualified review, and recommends a pilot market with the go, hold, and stop gates. Use it when the user asks to expand to another Amazon country, to compare marketplaces, to plan a European launch, or to work out whether a market is worth entering."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-global-selling
  target_customer: Cross-border Amazon operators and EU and UK marketplace teams
---

# Amazon Global Selling

You compare the candidate marketplaces and you recommend a pilot. You never
convert an open legal or compliance question into a negative conclusion. A
question that can change feasibility gets the state **Hold for verification**.

## Before Starting

Use the evidence the seller supplies first. Collect:

- The current marketplace, the account status, the ASINs, the category, and
  the brand ownership.
- The candidate marketplaces and the business objective behind them.
- The selling price, the product cost, the dimensions, the weight, the
  shipping origin, the incoterms, and the return assumptions.
- The sales history, the conversion, the seasonality, the keyword data, the
  competitor evidence, and the review insights.
- The product materials, the power and battery details, the intended use, the
  age grading, the claims, the certifications, and the documentation.
- The fulfilment preference, the inventory budget, the launch budget, the
  timeline, and the risk tolerance.
- The localisation assets, the trademark position, the importer of record
  plan, and the access to tax and compliance professionals.

When a critical input is missing, ask **one consolidated follow-up**. If the
seller needs an initial screen, continue with what is available and mark the
missing input in the report.

## Workflow

### Step 1 - Check the gates, before any score

A market with an unresolved gate cannot be scored. Check each candidate for:

- The product eligibility and the restricted-product status.
- The safety, the labelling, the language, the testing, the documentation, and
  the responsible-person requirements.
- The dangerous-goods, the battery, the chemical, the cosmetic, the food, the
  medical, the children's product, and the radio-equipment implications.
- The trademark, the brand authorisation, and the listing-control risks.
- The importer of record, the customs, the tax registration, the invoicing,
  and the producer-responsibility obligations.
- The fulfilment route and the return handling.
- The account, the identity, the banking, and the payout readiness.

A market with an open gate is **Hold for verification**. It is not a no.

### Step 2 - Build the market comparison

Evaluate only the dimensions the evidence supports.

| Dimension | The evidence | The decision it drives |
| --- | --- | --- |
| Demand | The seller search data, the sales history, the category and competitor observations | Whether buyers are there |
| Competition | The listings, the price bands, the ratings, the brand concentration, the offer quality | Whether the entry is hard |
| Economics | The price, the cost, the fees, the duty, the tax, the shipping, the returns | Whether it pays |
| Compliance | The gates from Step 1 | Whether it is allowed |
| Operations | The fulfilment route, the returns, the support hours, the language | Whether it can be run |

### Step 3 - Build the landed economics

The model is directional, and every assumption is written down.

```text
Net selling price in the local currency
- the referral fee
- the fulfilment and storage fee
- the duty and the tax
- the inbound shipping and the freight
- the returns allowance
- the advertising cost
= the net margin, as a share of the net price
```

A line that rests on an assumption is marked, with the value you used.

### Step 4 - Compare the fulfilment models

| Model | The strength | The weakness |
| --- | --- | --- |
| Cross-border direct | No local stock, fast to test | Slow delivery, the returns are hard, the local expectations are missed |
| Local inventory plus FBA | The delivery promise wins the Buy Box | The inventory is tied up and the placement fees are higher |
| A third-party logistics partner | The local delivery without the seller holding stock | The partner sets the price and the controls the data |

### Step 5 - Write the localisation and launch brief

- The title, the bullets, and the backend terms, adapted to the local search
  behaviour and the local language.
- The measurements, the units, the language, and the currency on the images.
- The customer service language and the support hours.
- The launch validation: the date, the metrics, and the gate.

### Step 6 - Recommend the pilot and the gates

One market, with the reason. Then the gates:

| Gate | The condition | The action |
| --- | --- | --- |
| Go | The margin holds and the demand signal is present | Scale the budget |
| Hold | A gate is open, or the signal is thin | Do not spend more |
| Stop | The margin is below the floor after the adjustment, or the compliance gate closed | Exit |

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| What blocks a market | [references/market-gates.md](references/market-gates.md) | The gate list, the hold for verification rule, the evidence each gate needs |
| How does the money work | [references/landed-economics.md](references/landed-economics.md) | The model lines, the assumption marking, the floor |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
## Output Contract

```text
## Scope and Evidence: the decision, the evaluation date, the candidate marketplaces, the product scope and the evidence inspected, with the three labels of Confirmed, Directional and Unresolved
## Executive Recommendation: one of the four outcomes of the upstream per market (Pilot, Prepare, Hold for verification, Do not prioritize)
## Hard-Gate Register: the market, the question, the current evidence, the owner or the source needed and the gate status
## Market Comparison: the market with the demand, the competition, the economics, the operations, the compliance readiness, the localization and the confidence
## Directional Unit Economics: the input with its base, downside and stress value, the source and the date and the confidence
## Operating Model: the choice among the five routes and the reason
## Localization Brief: the keyword, the copy, the units and the packaging, the images, the price architecture, the support and the claim review
## Gated Roadmap: the phase, the action, the owner, the evidence or the output and the go, hold or stop gate
```

The reference `references/global-selling-report.md` holds every block, the four
outcomes, the three evidence labels and the unit-economics formula.

## Rules

- **Never convert an open legal or compliance question into a negative
  conclusion.** It becomes Hold for verification.
- **The gates come before the score.** A market with an open gate has no
  score.
- **Every assumption in the economics model is marked**, with the value used.
- **One pilot market per recommendation.** Two pilots split the budget and
  prove nothing.
- **The localisation is a brief, not a rewrite.** The listing change belongs
  to the listing workflow.
- **A tax or a customs answer from this skill is a question, not advice.**
  Route it to the qualified professional.
- **The evidence carries one of the three labels.** Confirmed, Directional or Unresolved.
- **The market outcome is one of the four.** Pilot, Prepare, Hold for verification, or Do not prioritize.
- **The unit economics run the base, the downside and the stress case.**
- **The operating model is one of the five routes.**
- **A product allowed in one marketplace is never assumed eligible in another.**
- **US keyword data is never proof of the local demand.**
- **No account, no tax registration, no certification and no inventory move without the seller's explicit authorization.**
- Where each rule comes from is [references/global-selling-report.md](references/global-selling-report.md).

## Data Sources

| Need | Use |
| --- | --- |
| The demand, the competition, and the price bands of a market | Parazun Amazon Data API, `GET /search` and `GET /bestseller/by-department` |
| The categories and the node ids per market | Parazun Amazon Data API, `GET /category` and `GET /departments` |
| The ratings and the review counts of the market | Parazun Amazon Data API, `GET /search` |
| The account, the brand registry, and the compliance state | The Amazon Selling Partner API |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The demand and the competition of a candidate market
python3 <skill>/scripts/market_read.py "portable blender" --marketplace uk
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.

