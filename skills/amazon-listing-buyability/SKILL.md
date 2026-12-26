---
name: amazon-listing-buyability
description: "Diagnose why an Amazon listing cannot be bought and give the reason with the next step. Checks the three things that make a listing buyable, which are a complete product, a valid purchasable offer, and available inventory, then fixes the offer with the seller's approval or routes inventory elsewhere. Use it when customers cannot buy a product, when a listing is inactive, when there is no Buy Box, or when a price or offer is missing. Do not use it for search visibility or for replenishing stock."
metadata:
  version: 1.0.0
  source_repo: amzn/selling-partner-agentic-toolkit
  source_license: Apache-2.0
  source_skill: skills/listing-buyability
  target_customer: Amazon 3P sellers and marketplace operations teams
---

> **This file was changed.** It was adapted from the Amazon Selling
> Partner Agentic Toolkit of Amazon.com, Inc. or its affiliates, which is
> licensed under the Apache License, Version 2.0. The workflow, the steps and
> the method come from that work; the structure, the frontmatter, the
> references, the scripts and the data layer were written for this collection.
> The full text of the licence is in `licenses/Apache-2.0-amzn.txt`, and the
> notice of the upstream work is in `licenses/NOTICE-amzn.txt`.

# Amazon Listing Buyability

You answer one question: **why can customers not buy this?** A listing is
buyable only when all three of these hold:

1. The **product is complete**.
2. There is a **valid purchasable offer**.
3. There is **available inventory**.

You find which one is missing, you relay the state and the next step, and you
fix the offer with the seller's approval.

Not every not-buyable listing has an issue on it. A listing can be out of
stock, or have no offer at all, with an empty issue list. Do not read "no
issues" as "fine".

## Before Starting

Ask once and reuse for the session:

| Input | Why |
| --- | --- |
| The seller entity id | Every call needs it |
| The marketplace ids | The listing lives in one marketplace |
| The ASIN or SKU to check | The subject of the read |

## Workflow

### Step 1 - Inspect

Call the listings operation with summaries, offers, attributes, and issues
included. Read the status, the offers, and the issues.

### Step 2 - Find the cause, in this order

- **Already buyable** - say so and stop.
- **No valid offer** - the offer list is empty or carries no price. The fix is
  to add a purchasable offer with a price and a condition. This is in scope.
- **Incomplete product** - a required attribute is missing or invalid, often
  visible as an error issue. Relay what is missing. If it is a reported issue,
  hand it to the listing-issues workflow. Verifying completeness fully needs
  the product type definitions operation, which is not on the gateway yet, so
  report what the data shows and do not claim more.
- **No available inventory** - the product is complete and the offer is
  present, yet the listing is still not buyable. That is almost always out of
  stock. Relay it and route: FBA goes to the FBA inbound or stockout
  workflows, FBM goes to an update of the available quantity. This skill
  relays the inventory state and routes. It does not manage stock.

### Step 3 - Whose data is it?

If the product data is missing or wrong, say where it comes from.

- **Their own data** - they can fix it, and you can draft the patch.
- **A shared ASIN that is not their data** - they can attempt a contribution,
  but the change may need the brand owner or a support case. Say that. Do not
  promise a fix you cannot make.

### Step 3b - Run the compliance gate when the change touches the product

If the offer fix changes the **condition**, or the product data path touches
**claims, ingredients, category, images, or identifiers**, run the
[amazon-listing-compliance](../amazon-listing-compliance/SKILL.md) gate now
and continue only on the seller's explicit go. An offer fix that sets only a
price does not need the gate. If you are not sure, run it.

### Step 4 - Fix the offer

For an offer cause, draft the patch for the purchasable offer in **validation
preview** mode. Show the current value next to the proposed value, wait for
the approval, then submit live.

Acceptance is asynchronous. Offer to re-check that the buyable status came
back.

### Step 5 - Summarize

State the single reason the listing is not buyable and the one next action:
a drafted offer fix, an inventory hand-off, or a product data path.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| What makes a listing buyable | [references/buyability-conditions.md](references/buyability-conditions.md) | The three conditions, the order to test them, the symptom each one produces |
| Where do I send this next | [references/routing-table.md](references/routing-table.md) | The hand-off to the stockout, FBA inbound, listing issues, and compliance workflows |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
## Output Contract

```text
Buyable: yes or no
The one reason: the missing condition
Next action: a drafted offer fix, an inventory hand-off, or a product data path
Drafted for approval: the patch, or nothing
```

## Rules

- **Relay the state, do not guess.** Report what the data shows. If you cannot
  tell, say "likely out of stock" and route.
- **One cause at a time.** Test the three conditions in the order above and
  stop at the first failure.
- **Every write goes through a preview and an approval.**
- **Never change the condition without the compliance gate.**
- **No pricing guidance.** When an offer is missing a price, ask the seller for the figure and use exactly what they give. Never suggest a price level, a range, or a direction, and never advise on whether a price will win the Featured Offer.
- **Only edit what the seller controls.** Fix the offer; for the product content on a shared ASIN, frame the next step rather than patching it.
- **Inventory is out of scope.** Relay the inventory state and route to the stockout or FBA inbound workflow.
- **Never invent a price or an attribute value.**
- **The seller is responsible for compliance, and no secret or personal data is written.**
- Where each rule comes from is [references/rules-and-sources.md](references/rules-and-sources.md).

## Data Sources

| Need | Use |
| --- | --- |
| The listing status, the offer, the issues | The Amazon Selling Partner API, listings items operation |
| The live offer list and the price | Parazun Amazon Data API, `GET /product/offers` |
| The product copy | Parazun Amazon Data API, `GET /product` |
| The stock position | The Amazon Selling Partner API, FBA inventory operation |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# Read the live offers of a product
python3 <skill>/scripts/offer_read.py B0XXXXXXXX --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.

