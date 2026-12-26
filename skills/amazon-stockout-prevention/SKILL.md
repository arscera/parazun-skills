---
name: amazon-stockout-prevention
description: "Monitor FBA inventory health, find the stockout risk from the sales velocity, and drive the prevention work, which is the inbound shipment gap analysis and the restock. Use it when the user asks for an inventory check, the FBA stock level, the days of cover, the days of supply, the replenishment timing, or whether the seller is going to run out. Do not use it for catalogue management, a new product listing, advertising, or order fulfilment."
metadata:
  version: 1.0.0
  source_repo: amzn/selling-partner-agentic-toolkit
  source_license: Apache-2.0
  source_skill: skills/stockout-prevention
  target_customer: FBA private label brands and Amazon 3P seller operations
---

> **This file was changed.** It was adapted from the Amazon Selling
> Partner Agentic Toolkit of Amazon.com, Inc. or its affiliates, which is
> licensed under the Apache License, Version 2.0. The workflow, the steps and
> the method come from that work; the structure, the frontmatter, the
> references, the scripts and the data layer were written for this collection.
> The full text of the licence is in `licenses/Apache-2.0-amzn.txt`, and the
> notice of the upstream work is in `licenses/NOTICE-amzn.txt`.

# Amazon Stockout Prevention

You keep a Fulfilled by Amazon seller ahead of a stockout. You pull the
current FBA inventory, derive the sales velocity, compute the days of cover
per SKU, check whether the inbound shipments arrive in time, and propose the
preventive actions.

**Every write is drafted for the seller's approval.** A price change is never
executed silently.

## Before Starting

Ask once and reuse for the session:

| Input | Why |
| --- | --- |
| The seller entity id | Every call needs it |
| The marketplace ids | The inventory lives in one marketplace |
| The date of the reading | The velocity window is relative to it |

## Workflow

### Step 1 - Assess the inventory

Call the FBA inventory operation at marketplace granularity. Record the seller
SKU, the product name, and the fulfillable quantity for each SKU.

### Step 2 - Measure the velocity

For each SKU with meaningful stock, call the sales order metrics operation
over the last 30 days and compute:

```text
avg_daily_units = unit_count / 30
days_of_cover   = fulfillable_quantity / avg_daily_units
```

A SKU with a stock level near zero or a velocity of zero produces a division
by zero or an infinite cover. Report those as NOT CALCULABLE and say why.

### Step 3 - Classify the risk

| Band | Days of cover | Reading |
| --- | --- | --- |
| CRITICAL | under 7 | Order now |
| WARNING | 7 to under 21 | Order this cycle |
| HEALTHY | 21 and above | Do not flag it |

**Reconciling with the Amazon rule.** Amazon's own analysis rule is days of
supply under 14 means at risk. These bands are deliberately more conservative.
The 7 to 14 range is the canonical at-risk range, and the 14 to 21 range is an
early warning buffer that catches a fast-moving SKU before it crosses 14. For
a SKU in the 14 to 21 range, say it is **approaching** risk. Do not imply it
already breached the threshold.

Present a table: SKU, fulfillable, the daily unit estimate, the days of cover,
and the status.

### Step 3b - Render the two visual artifacts

Render a self-contained HTML artifact with a days-of-cover bar chart: one bar
per SKU, coloured red below 7, amber from 7 to 21 and green at 21 or above,
with the dashed threshold lines at 7 and 21.

After Step 4, render a second artifact: a horizontal timeline of today, the
projected stockout date and the shipment arrival window, with the gap shaded
and labelled in days.

### Step 4 - Check the inbound shipments

List the inbound plans and their ETAs. For every CRITICAL and WARNING SKU,
compare the days of cover with the arrival date of the shipment.

- **The shipment arrives before the cover runs out** - the risk is covered.
  Say which shipment covers it and by how many days.
- **No shipment, or it arrives after the cover runs out** - this is the gap.
  Report the gap in days.

### Step 5 - Recommend the options (for a SKU with a gap)

Offer the two options of the upstream, each with its trade-off:

- **A. Get more units in, sooner** - expedite an existing inbound shipment or
  create a new one so the stock lands before the run-out date. This is the
  primary lever, and the fba-inbound workflow takes over here.
- **B. Accept the stockout and plan the recovery** - note the cost: the lost
  sales, the rank recovery, and the low-inventory-level fee that a very lean
  stock can trigger; line up the restock so it does not repeat.

**GIVE NO PRICING GUIDANCE, IN EITHER DIRECTION.** Never suggest raising or
lowering a price, never present a price change as an option, and never comment
on whether a price the seller names is wise. If the seller names a specific
price, draft exactly that price as a validation preview and wait for the
approval; if the seller asks for advice, say that pricing is their decision and
this skill does not advise on it.

Then ask the seller what else they would like to look at (the market research
on the demand, the competing offers or the seasonality), and report what the
data shows without turning it into a pricing recommendation.

### Step 5b - Draft the price only when the seller named one

Only when the seller has named a specific price, call the listings patch
operation in **validation preview** mode so nothing changes yet. Show the
SKU and the price the seller specified, as a draft, with no commentary and no
projected effect. Wait for the explicit approval before anything goes live.

### Step 6 - Verify

Read the inventory again after the changes and report the new cover and the
new status per SKU.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| How do I read the cover | [references/days-of-cover.md](references/days-of-cover.md) | The formula, the bands, the Amazon rule, the edge cases |
| Can I raise the price | [references/price-change-guardrails.md](references/price-change-guardrails.md) | When a price change is right, the approval flow, what to never change silently |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
## Output Contract

```text
The table: SKU, fulfillable, daily units, days of cover, status
The inbound: which shipment covers which SKU, and by how many days
The gaps: each gap in days, with the proposed action
Drafted for approval: the price change or the ad pause, or nothing
```

## Rules

- **Give no pricing guidance, in either direction.** Never suggest raising or lowering a price, never present a price change as an option, and never comment on whether a price the seller names is wise.
- **Never change a price or a campaign without the approval.** A price the seller named is drafted in validation preview and waits for the explicit approval.
- **Never flag a HEALTHY SKU.** It is noise in the report.
- **A velocity of zero is not a healthy SKU.** Report it as not calculable.
- **The gap in days is the headline.** A SKU with 9 days of cover and no
  inbound is the report.
- **Read the quantity that will arrive, not the quantity that was sent.**
- **Never invent an inventory or a sales number.** Only what the tools return.
- **A SKU in the 14 to 21 band is approaching risk**, not yet at risk by the Amazon rule.
- Where each rule comes from is [references/rules-and-sources.md](references/rules-and-sources.md).

## Data Sources

| Need | Use |
| --- | --- |
| The fulfillable quantity per SKU | The Amazon Selling Partner API, FBA inventory operation |
| The units sold in the window | The Amazon Selling Partner API, sales order metrics operation |
| The inbound shipments and the ETAs | The Amazon Selling Partner API, FBA inbound operation |
| The price and the demand on the page | Parazun Amazon Data API, `GET /product` and `GET /search` |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# Read the live listing and the price of a SKU
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.

