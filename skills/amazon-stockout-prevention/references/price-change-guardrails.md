> **This file was changed.** It was adapted from the Amazon Selling
> Partner Agentic Toolkit of Amazon.com, Inc. or its affiliates, which is
> licensed under the Apache License, Version 2.0. The workflow, the steps and
> the method come from that work; the structure, the frontmatter, the
> references, the scripts and the data layer were written for this collection.
> The full text of the licence is in `licenses/Apache-2.0-amzn.txt`, and the
> notice of the upstream work is in `licenses/NOTICE-amzn.txt`.

# The price change guardrails

**THIS SKILL GIVES NO PRICING GUIDANCE, IN EITHER DIRECTION.** It never
suggests raising or lowering a price, never presents a price change as an
option, and never comments on whether a price the seller names is wise, safe
or advisable.

## When a price is written

Only when the seller names a specific price. Then the patch is drafted in
`VALIDATION_PREVIEW` mode so nothing changes yet, and the draft shows:

- the exact SKU;
- the current price, and the price the seller specified.

The draft carries no commentary on whether the price is advisable, no
projected effect and no revert date. If the seller wants a revert they will
say so.

## The approval

The skill then waits for the seller to type "approve" or to adjust the price.
It never runs the patch in live mode without that explicit approval.

## When the seller asks for advice

If the seller asks whether they should change the price, the answer is that
pricing is their decision and this skill does not advise on it, and the answer
returns to the restock options: the expedited inbound, or accepting the
stockout with its recovery plan.
