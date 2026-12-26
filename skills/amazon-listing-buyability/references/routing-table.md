# The Routing Table

Where a buyability finding goes when it is not the offer.

| The finding | The route | What that skill does |
| --- | --- | --- |
| The product is complete and the offer is present, but the listing is not buyable | amazon-stockout-prevention | Measures the cover, checks the inbound shipments, and proposes the restock |
| The seller ships FBA and the stock is the problem | amazon-fba-inbound | Creates and runs the inbound shipment |
| The seller ships FBM and the available quantity is zero | The seller | Updates the quantity. This skill does not manage stock |
| A required attribute is missing | The product data path, or amazon-listing-issues | A formal reported issue goes to the issue workflow |
| The offer needs a condition change | amazon-listing-compliance, then this skill | The gate runs first, then the offer patch |
| The product data belongs to another seller on a shared ASIN | The seller | An attempt at a contribution, or a support case. The seller cannot force the change |
| The account carries a policy flag | amazon-suspension-appeal, or the account health dashboard | A policy issue is a separate process from a buyability issue |
| The offer is absent because the listing is a draft | The seller | The listing has to be published first |

## The hand-off format

A hand-off states four things:

```text
The finding: the condition that failed, and the evidence
The impact: what the shopper sees now
The route: the skill or the owner
The one next action: the first thing that happens
```

A hand-off without the one next action is a note. The seller has to know
what to do first.

## The order of the routes

1. The offer, because it is in scope here.
2. The inventory, because it is the most common cause.
3. The product data, because it needs the seller or the brand owner.
4. The account, because it is the slowest and the broadest.

## What never gets routed away

- **The buyability status.** This skill reports it.
- **The evidence.** The hand-off carries the data, not a summary of the data.
- **The date of the read.** The state is a fact about a moment.
