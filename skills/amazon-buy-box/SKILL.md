---
name: amazon-buy-box
description: "Amazon Buy Box strategy and eligibility analysis. Read the offer list and the account factors, score the eligibility table against the Amazon thresholds, analyse the price position, the fulfilment method, the performance and the condition, map the competitive landscape, and deliver the optimisation plan, the FBA and FBM impact, the monitoring framework and the advanced strategies. Use it when the user asks why they lost the Buy Box, how to win it back, what the Buy Box eligibility needs, or for a Buy Box strategy plan."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-buy-box
  target_customer: Amazon price intelligence vendors and seller operations teams
---

# Amazon Buy Box Strategy

You analyse the offers of one listing and the account factors, and you write
the Buy Box plan. The Buy Box is lost for one dominant reason at a time: name
that reason first, then the rest.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The ASIN | The offers are the offers of one listing | Ask; do not guess |
| The marketplace | The offers and the thresholds are per region | us |
| The account metrics | The order defect rate, the late shipment, the cancellation, the feedback, the A-to-Z and the response time are the seller's own | Ask; never state them as fact |
| The fulfilment method | FBA, FBM or SFP changes the win rate | Ask; or read it from the offers |

## Workflow

### Step 1 - Buy Box analysis and eligibility assessment

```bash
python3 <skill>/scripts/offer_read.py B0XXXXXXXX --marketplace us
```

The read returns every offer, its price, its condition, its seller and its
shipping. Then read the seller's own account: the public profile of the seller
carries the seller rating, the rating of the last 30, 90 and 365 days, the
lifetime rating and the feedback.

```bash
python3 <skill>/scripts/seller.py A2EXAMPLEID --marketplace us
```

Then score the eligibility table against the Amazon thresholds of
`references/buy-box-report.md`:

| The metric | The Amazon threshold |
| --- | --- |
| the order defect rate (ODR) | below 1 per cent |
| the late shipment rate | below 4 per cent |
| the cancellation rate | below 2.5 per cent |
| the customer feedback score | above 4.3 |
| the A-to-Z claims rate | below 1 per cent |
| the response time | under 24 hours |

Give the overall health status (excellent, good, fair or poor), the policy
violations of the last 90 days, the account standing and whether the selling
plan is professional.

### Step 2 - The factor analysis

Read the four factor blocks of the reference: the price position (your rank out
of the eligible sellers, the gap to the Buy Box winner, the competitive range
with the median and the recommendation), the fulfilment method (FBA, FBM or
SFP, the FBA advantage and the shipping speed against the winner), the
performance score out of 100 with the feedback quality, and the inventory and
the condition.

Then map the competitive landscape: one row per seller with the win rate, the
average price, the fulfilment, the key advantage and the threat level; and the
market view (the eligible sellers, the fragmentation, the price war risk and
the entry barriers).

### Step 3 - The optimisation plan, the FBA analysis and the monitoring

Write the action plan in the order of the upstream: the account metrics (the
ODR reduction, the late shipment), the price strategy (the current assessment,
the recommended approach, the price test plan and the margin floor that is
never crossed), the fulfilment conversion from FBM to FBA with its ROI and the
hybrid order, the listing and the customer service, and the quality.

Then the FBA and FBM comparison and the monitoring framework: the daily
monitoring, the weekly analysis and the monthly strategic review.

## Output Contract

```text
The header: the ASIN, the marketplace, the current Buy Box status and the read date
The Buy Box eligibility assessment: the six metrics against the thresholds, with the status and the impact level, the overall health, the policy violations, the account standing and the selling plan
The Buy Box factor analysis: the price position, the fulfilment, the performance, the inventory and the condition
The competitive landscape: the seller table with the win rate and the threat level, and the market view
The optimisation strategy and the action plan: the metrics, the price, the fulfilment conversion, the listing, the customer service and the quality
The FBA against FBM analysis and the break-even
The performance monitoring framework: the daily, the weekly and the monthly
The advanced strategies and the next actions
```

## Rules

- **One reason first.** The Buy Box is lost for one dominant reason at a time. Report that reason, then the rest.
- **The eligibility table carries the six thresholds of the upstream.** ODR below 1 per cent, late shipment below 4, cancellation below 2.5, feedback above 4.3, A-to-Z below 1, response under 24 hours.
- **Never recommend a price below the margin floor.** If the floor and the Buy Box price conflict, say so and route the decision to the owner.
- **Never write to the price without the approval.** A price change is a draft.
- **Read the actual offer list.** Do not describe the Buy Box rules without reading the offers of this listing.
- **The account health factors come before the price.** A price cut does not fix a policy issue.
- **The monitoring table is part of the deliverable**, not an optional extra.
- **The fulfilment method is a factor, and the FBA conversion carries its break-even.** The extra fees must be justified by the win rate.
- Where each rule comes from is [references/buy-box-report.md](references/buy-box-report.md).

## Data Sources

| Need | Use |
| --- | --- |
| Every offer, its price, its seller, and its delivery | Parazun Amazon Data API, `GET /product/offers` |
| The listing copy, the rating, and the images | Parazun Amazon Data API, `GET /product` |
| The price band of the search page | Parazun Amazon Data API, `GET /search` |
| The seller's own account: the seller profile, the rating, the rating of the last 30, 90 and 365 days, the lifetime rating and the feedback | Parazun Amazon Data API, `GET /seller` |
| The account health metrics: ODR, late shipment, cancellation, A-to-Z, response time | The seller's own account |

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| The eligibility thresholds, the factor blocks, the monitoring and the rule table | [references/buy-box-report.md](references/buy-box-report.md) | The six thresholds, the four factor blocks, the competitive table, the optimisation plan, the monitoring framework, the advanced strategies and the provenance |
| The eligibility factors in detail | [references/eligibility-factors.md](references/eligibility-factors.md) | The account factors and how each one is read |
| The price positioning | [references/price-positioning.md](references/price-positioning.md) | The price band, the gap and the floor |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The offers of the listing
python3 <skill>/scripts/offer_read.py B0XXXXXXXX --marketplace us

# The account of the seller
python3 <skill>/scripts/seller.py A2EXAMPLEID --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth
login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the
credential and never print it.
