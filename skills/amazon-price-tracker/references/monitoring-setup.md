# The Monitoring Setup

What the watch covers, how often it runs, and what a snapshot holds.

## The watch list

Every watched ASIN carries four things:

| The field | The content |
| --- | --- |
| The ASIN | The product |
| The marketplace | The market the watch runs in |
| The role | The watcher's own product, a competitor, or a reference |
| The baseline | The price and the lowest offer at the first read |

**The baseline is the point.** A price with no baseline has no direction.

**The baseline holds no Buy Box holder.** No read of this collection names the
holder of the Buy Box, so the baseline records the lowest offer of the first
read and the seller of that offer. The holder of the Buy Box is read in the
seller's own account.

## The interval

| The watch | The interval | The reason |
| --- | --- | --- |
| A competitor price | Once a day | The competitor moves slower than the price moves |
| The lowest offer of the watcher's own product | Every hour | The offers change during the day |
| The whole portfolio | Once a day | The portfolio read is a review, not a monitor |
| The stock of a competitor | Once a day | The stockout window is in days, not hours |

## The snapshot

One snapshot holds:

```text
the ASIN
the price
the list price
the availability
the rating
the rating count
the best_seller field of the answer
the timestamp
```

**Every snapshot has a timestamp.** A price series with no timestamps is a
list of prices.

**The `best_seller` field is not a rank.** The specification describes it
nowhere, so the snapshot stores it and the report says nothing about what it
means. The best seller rank of a product is in the listing read of
`GET /product`, which costs one request per ASIN.

## The baseline read

The first snapshot of a new watch is the baseline. It is recorded with the
same fields as every later snapshot, so the two can be compared.

## The storage

Keep the snapshots as one row per ASIN per read. The shape is:

```text
timestamp | asin | price | list_price | availability | rating | num_ratings | best_seller
```

A watch that stores only the current price has no series, and a series is
what turns a movement into a signal.

## The watch for a whole portfolio

| The read | The interval |
| --- | --- |
| The daily portfolio snapshot | Once a day, for every ASIN on the watch list |
| The weekly review | The price moves, the offer changes, and the alerts that fired |
| The monthly review | The rules are still right, and the watch list is still right |

## The rules of the set

- **One marketplace per watch.** The prices of two marketplaces are two price
  sets, and a comparison across them is not a movement.
- **A watch with no alert rule is a log.** Say what happens when the value
  moves.
- **Never delete a snapshot.** The series is the evidence.
- **A failed read is a gap, never a zero.** A price of zero is not a price.
