# Days of Cover

The measure that decides whether a SKU is a restock or a worry.

## The formula

```text
avg_daily_units = units_sold_in_the_window / days_in_the_window
days_of_cover   = fulfillable_quantity / avg_daily_units
```

Use a 30-day window for a steady SKU. Use a shorter window for a fast mover
and say which window you used. A longer window smooths a seasonal spike and
hides a stockout.

## The bands

| Band | Days of cover | The action |
| --- | --- | --- |
| CRITICAL | under 7 | Order now |
| WARNING | 7 to under 21 | Order this cycle |
| HEALTHY | 21 and above | Do not flag it |

**The Amazon rule and the buffer.** Amazon's own analysis rule is days of
supply under 14 means at risk. These bands are more conservative on purpose.
The 7 to 14 range is the canonical at-risk range, and the 14 to 21 range is an
early warning buffer that catches a fast mover before it crosses 14.

For a SKU in the 14 to 21 range, write **approaching risk**. Do not write
that it breached the Amazon threshold. The difference matters when the seller
compares the report with the Amazon dashboard.

## The edge cases

| The case | The reading |
| --- | --- |
| The daily units are zero | The cover is infinite, or the SKU never sells. Report it as not calculable, not as healthy |
| The quantity is zero and the units are zero | The SKU is not selling. That is a demand finding, not a stock finding |
| The quantity is zero and the units are high | A stockout. The cover is zero |
| The window covers a promotion | The velocity is inflated and the cover is understated. Say the window had a promotion |
| The window covers a stockout | The velocity is understated and the cover is overstated. Say it |

**A velocity of zero is never a healthy SKU.** The two states, zero stock and
zero sales, look the same in the formula and mean opposite things.

## The inbound check

For every CRITICAL and WARNING SKU, compare the cover with the arrival date of
the inbound shipment.

```text
the gap = the arrival date - today - the days of cover
```

| The gap | The reading |
| --- | --- |
| Negative | The shipment arrives before the cover runs out. Report the days of margin |
| Zero | The shipment lands on the day the stock runs out. No margin |
| Positive | The gap. The order is late. Report the gap in days |

The quantity that matters is the quantity that will arrive, not the quantity
that was sent. A shipment that is created and not yet received is not cover.

## The report row

```text
SKU | fulfillable | daily units | days of cover | status | inbound arrival | the gap
```

Every row carries the window used for the velocity. A cover without the
window cannot be reproduced.
