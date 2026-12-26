# The cost components, the rate table, the output blocks and the rule table

## Contents

- The input parameters
- The cost components
- The referral fee rates
- The output blocks
- The batch analysis
- Where each rule comes from

## The input parameters

| The parameter | The default |
| --- | --- |
| selling_price, product_cost and fba_fee | required |
| the shipping cost | 0 |
| the storage fee | 0.30 a unit a month |
| the advertising ratio | 10 per cent of the sales |
| the category | the default rate |
| the return rate | 3 per cent |
| the other fees | 0 |

## The cost components

| The cost item | The calculation |
| --- | --- |
| the product cost | the seller's input |
| the inbound shipping | the seller's input |
| the FBA fulfilment | the seller's input |
| the FBA storage | the seller's input |
| the referral fee | the price times the category rate |
| the advertising | the price times the advertising ratio |
| the returns | the return rate times the handling |
| the other fees | the seller's input |

## The referral fee rates

| The category | The rate |
| --- | --- |
| the electronics, the computers and the camera | 8 per cent |
| the automotive and the industrial | 12 per cent |
| the default and the most categories | 15 per cent |
| the clothing and the apparel | 17 per cent |
| the jewellery | 20 per cent |

## The output blocks

| The block | What it holds |
| --- | --- |
| the cost breakdown | the selling price as 100 per cent, then one line per cost item with its amount and its share of the price, the total cost, the net profit and its share |
| the break-even analysis | the break-even price, the current margin above it, and the safety margin |
| the pricing recommendations | a row per target margin of 15, 20, 25 and 30 per cent: the recommended price and the profit a unit |
| the profitability status | above 20 per cent healthy, 5 to 20 per cent a warning, 0 to 5 per cent a danger, below zero a loss |

## The batch analysis

The batch input is a CSV (the SKU, the name, the selling price, the product
cost, the shipping, the FBA fee, the storage fee, the advertising ratio and the
category) or a natural language list. The output is a comparison table over the
SKUs.

**AN INCOMPLETE INPUT IS ASKED FOR, NOT GUESSED.** When the required three are
missing the skill asks for them and names the recommended lines that make the
number more accurate.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The selling price, the product cost and the FBA fee are required | the skill, Rules | the upstream, line 65 | Amazon listing price |
| The cost breakdown names every component and its share | the skill, Rules | the upstream, line 117 | Cost Breakdown |
| The referral fee is a category rate from 8 to 20 per cent | the skill, Rules | the upstream, line 102 | Referral Fee Rates by Category |
| The break-even analysis names the break-even price and the safety margin | the skill, Rules | the upstream, line 135 | Break-Even Analysis |
| The pricing recommendation covers the target margin of 15, 20, 25 and 30 per cent | the skill, Rules | the upstream, line 146 | Target Margin |
| The status is healthy, warning, danger or loss | the skill, Rules | the upstream, line 156 | Profitability Status |
| The batch analysis compares the SKUs | the skill, Rules | the upstream, line 167 | Batch Input Format |
| An incomplete input is asked for and not guessed | the skill, Rules | the upstream, line 203 | Handling Incomplete Input |
| The fee table carries its year | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
