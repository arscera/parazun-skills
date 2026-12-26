> **This file was changed.** It was adapted from the Amazon Selling
> Partner Agentic Toolkit of Amazon.com, Inc. or its affiliates, which is
> licensed under the Apache License, Version 2.0. The workflow, the steps and
> the method come from that work; the structure, the frontmatter, the
> references, the scripts and the data layer were written for this collection.
> The full text of the licence is in `licenses/Apache-2.0-amzn.txt`, and the
> notice of the upstream work is in `licenses/NOTICE-amzn.txt`.

# The Carriers and the Shipping Options

The transportation step is where the cost and the time are decided. Read the
options, present the cost and the transit, and let the seller choose.

## The option families

| The family | Who provides it | The cost shape | The trade |
| --- | --- | --- | --- |
| The Amazon partnered carrier | The carrier on the Amazon rate card | The rate card, by weight, by volume, and by route | The cheapest for most shipments. The pickup and the drop-off are the seller's work |
| The seller's own carrier | The seller's contract | The seller's rate | The control over the packaging and the timing. The seller handles the freight claims |
| The freight forwarder | A forwarder | A quote | The cheapest for a large or an international shipment. The slowest and the least transparent |
| The Amazon Locker and the drop-off point | Amazon | Often free | No carrier booking. The shipment travels at the speed of the drop-off schedule |

## The rate types

| The rate | What it prices | When it applies |
| --- | --- | --- |
| The parcel rate | The weight or the dimensional weight, whichever is higher | A small parcel |
| The pallet rate | The pallet count and the class | A shipment over the parcel limit |
| The air rate | The weight and the route | A shipment that has to move fast |
| The ground rate | The weight and the distance | The default for a non urgent shipment |

**The dimensional weight is the trap.** A light product in a large box pays
for the box. The rate is the higher of the actual weight and the dimensional
weight. This is why the carton rules matter.

## What to present for each option

| Field | The content |
| --- | --- |
| The carrier | The name of the carrier |
| The service | The service level |
| The cost | The total, in the account currency |
| The transit | The estimated days to the destination |
| The delivery window | The window the seller can choose, if the carrier offers one |
| The constraint | The size and the weight limits of the option |

Present three to five options. A list of twenty is not a choice.

## The delivery window

A delivery window splits the shipment into several deliveries, each with its
own cost. It is worth it when the seller wants stock in more than one
fulfilment centre early, or when a single delivery would arrive after the
demand starts.

| The case | The window |
| --- | --- |
| One destination, one date | No window. Simpler and cheaper |
| Two destinations, the demand has already started | Split the shipment by the demand |
| A large shipment, the total transit is long | Split it, so part of it arrives earlier |

## The comparison the report carries

```text
The option | the carrier | the cost | the transit | the arrival date | the constraint
```

The cost is the whole cost: the freight, and the Amazon fees that come with
the fulfilment. A cheap carrier with a long transit can cost more when the
stock sits at the centre.

## The rules

- **Never choose for the seller.** The cost lands on the seller's account.
- **Always show the arrival date**, not only the transit days. The date is
  what the restock plan depends on.
- **The size and the weight limits are part of the option.** An option that
  cannot carry the shipment is not an option.
- **A shipment that is created but not received is not cover.** The
  stockout workflow counts the arrival, not the creation.
