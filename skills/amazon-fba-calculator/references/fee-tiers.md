# The size tiers, the 2024 rate tables and the output blocks

## Contents

- The size tiers
- The fulfilment fee
- The storage fees
- The referral and the removal fees
- The output blocks
- Where each rule comes from

## The size tiers

| The tier | The max weight | The max dimensions |
| --- | --- | --- |
| Small Standard | 1 lb | 15 x 12 x 0.75 inches |
| Large Standard | 20 lb | 18 x 14 x 8 inches |
| Small Oversize | 70 lb | 60 x 30 inches |
| Medium Oversize | 150 lb | the length plus the girth of 108 inches or less |
| Large Oversize | 150 lb | the length plus the girth of 165 inches or less |
| Special Oversize | over 150 lb | over 165 inches |

The billable weight is the greater of the unit weight and the dimensional
weight; the girth is the two short sides twice, and the length plus the girth
is the measure of the oversize tiers.

**THE SIDES ARE COMPARED BY THEIR ROLE.** Sort the three sides of the package
from the longest to the shortest: the longest side is the length, the middle
side is the width and the shortest side is the height. A limit of the table is
then read by those roles and never by the order the listing gives them, so
18 x 14 x 8 inches means the longest side 18 inches or less, the middle side 14
inches or less and the shortest side 8 inches or less. Apply that reading to
every row of the table.

## The fulfilment fee

The 2024 rates of the upstream's own calculator:

| The tier | The fee |
| --- | --- |
| Small Standard | 3.22 plus 0.08 per ounce above 4 ounces, to 16 ounces |
| Large Standard | 3.86 up to 4 ounces, 4.08 to 8, 4.24 to 12, 4.75 to 16, 5.40 to 32, 6.10 to 48, and 6.10 plus 0.38 per pound above 3 pounds to 20 pounds |
| Small Oversize | 9.73 plus 0.42 per pound above 1 pound |
| Medium Oversize | 19.05 plus 0.42 per pound above 1 pound |
| Large Oversize | 89.98 plus 0.83 per pound above 90 pounds |
| Special Oversize | 158.49 plus 0.83 per pound above 90 pounds |

## The storage fees

| The tier | The standard month (Jan to Sep) | The peak month (Oct to Dec) |
| --- | --- | --- |
| Small Standard and Large Standard | 0.78 per cubic foot | 2.40 per cubic foot |
| Small, Medium, Large and Special Oversize | 0.56 per cubic foot | 1.40 per cubic foot |

The long-term storage fee: 1.50 per cubic foot for 271 to 365 days of age, and
6.90 per cubic foot over 365 days. The cubic feet are the length times the
width times the height in inches, divided by 1728.

## The referral and the removal fees

The referral rate is the category rate: 8 per cent for the electronics, the
computers and the camera; 17 per cent for the clothing; 20 per cent for the
jewelry; 12 per cent for the automotive; 15 per cent for the default and the
other categories of the upstream.

The removal fee: 0.97 for the Small and the Large Standard, 4.15 for the Small
and the Medium Oversize, and 6.87 for the Large and the Special Oversize.

## The output blocks

| The block | What it holds |
| --- | --- |
| the size tier | the classification of the unit, with the measurement that decided it |
| the fee breakdown | the fulfilment fee, the monthly storage fee, the long-term storage fee where the age applies, the referral fee, the removal fee where it applies, and the total |
| the profit metrics | the gross margin, the net margin and the ROI, from the selling price, the product cost and the inbound shipping cost |
| the optimisation suggestions | the size, the weight and the inventory levers that would move the tier or the fee |

The inputs: the length, the width, the height, the weight, the selling price,
the product cost, the inbound shipping cost and the category.

**THE RATES CARRY THEIR YEAR.** The tables are the 2024 rates of the upstream.
A rate the seller supplies replaces the table and the report names the year of
the rate beside it.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The tier is decided by the weight and the dimensions | the skill, Rules | the upstream, line 15 | Size Tier Detection |
| The fulfilment fee is the 2024 rate of the tier | the skill, Rules | the upstream, line 16 | FBA Fulfillment Fee |
| The storage fee is monthly and changes in the peak season | the skill, Rules | the upstream, line 17 | Monthly Storage Fee |
| The long-term storage fee starts at 271 days | the skill, Rules | the upstream, line 18 | Long-term Storage Fee |
| The referral fee is the category rate | the skill, Rules | the upstream, line 19 | Referral Fee |
| The profit metrics are the gross margin, the net margin and the ROI | the skill, Rules | the upstream, line 20 | Profit Analysis |
| The optimisation suggestions cover the size, the weight and the inventory | the skill, Rules | the upstream, line 21 | Optimization Tips |
| The rates carry their year | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The profit needs the cost of the goods | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
