# The report blocks, the rates and the rule table

## Contents

- The measurement blocks
- The FBA cost breakdown
- The FBM cost and the comparison
- The storage, the packaging and the plan
- Where each rule comes from

## The measurement blocks

| The fact | How it is stated |
| --- | --- |
| the product dimensions and the weight | the length, the width and the height in inches and the weight in pounds |
| the packaging dimensions | the same, with the Amazon packaging |
| the dimensional weight | the length times the width times the height divided by 139 |
| the billable weight | the higher of the actual weight and the dimensional weight |
| the size tier | Small Standard, Large Standard, Small Oversize, Medium Oversize, Large Oversize or Special Oversize |
| the tier optimisation | the current dimensional weight, the savings possible, the recommended packaging change and the savings a unit |

## The FBA cost breakdown

| The block | What it holds |
| --- | --- |
| the fulfilment fee | the pick and pack, the weight handling and the total, with the current and the optimised column and the saving |
| the storage fee | the standard size at 0.87 per cubic foot a month from January to September and 2.40 from October to December, and the oversize at 1.20 and 2.40, with the volume of the unit, the monthly cost and the annual range |
| the long-term storage | the fee at 6 months and at 12 months, the risk of the unit and the removal threshold |
| the other fees | the removal, the disposal, the return processing, the prep service and the labelling |

## The FBM cost and the comparison

The FBM cost table names the shipping service (USPS Ground Advantage, UPS
Ground, FedEx Ground) across the zone pairs (1 to 4, 5 to 6, 7 to 8) and the
average, with the packaging, the labour, the overhead, the average shipping and
the return handling below it.

The comparison table puts the FBA and the FBM side by side with the difference,
and the break-even analysis names the FBA advantage a unit, the volume
break-even of the month, the time break-even of the storage month and the
seasonal impact of the fourth quarter.

## The storage, the packaging and the plan

| The block | What it holds |
| --- | --- |
| the storage optimisation | the units in storage, the duration, the monthly cost, the aging risk, the inventory aging breakdown and the four optimisation levers |
| the multi-marketplace comparison | the FBA fees per marketplace and the cross-border shipping: the inbound cost, the duty and the import fee, the landed cost and the break-even volume |
| the packaging optimisation | the package efficiency, the wasted space and two options: the dimension reduction and the weight optimisation, each with the tier impact and the fee reduction |
| the seasonal strategy, the implementation plan, the ROI projection, the monitoring and the next actions | the plan blocks of the upstream |

**A RATE THE SELLER DID NOT SUPPLY IS A HOLE IN THE ANSWER.** The carrier rates
and the duty are the seller's own; the fee tables of the reference are named
with their year.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The dimensional weight is the volume over 139 and the billable weight is the higher of the two | the skill, Rules | the upstream, line 95 | Dimensional Weight |
| The report names the six size tiers | the skill, Rules | the upstream, line 99 | Current Tier |
| The storage rates are 0.87 and 2.40 for the standard and 1.20 and 2.40 for the oversize | the skill, Rules | the upstream, line 119 | Standard Size Storage |
| The long-term storage fee is named at six and twelve months | the skill, Rules | the upstream, line 126 | 6+ Months |
| The FBM cost names the carrier, the zones, the packaging, the labour and the returns | the skill, Rules | the upstream, line 141 | Shipping Method |
| The break-even analysis names the volume and the time break-even | the skill, Rules | the upstream, line 169 | Volume Break-Even |
| The packaging optimisation names the two options | the skill, Rules | the upstream, line 233 | Dimension Reduction |
| The carrier rates and the duty are the seller's own | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The fee table carries its year | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
