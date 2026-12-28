# Niche Scoring

The score is 1 to 10. It is the sum of four axis scores, each 1 to 10,
weighted by the business model. A reader must be able to disagree with one
axis and recompute, so always show the four numbers. The weighted sum is
rounded to one decimal, half up.

## The four axes

### Demand — 1 to 10

Read from the autocomplete term count.

| Term count | Score | Reading |
| --- | --- | --- |
| 0 | 1 | Nobody types this |
| Under 10 | 3 | A phrase, not a market |
| 10 to 40 | 5 | A real head term with a few variants |
| 40 to 120 | 8 | A broad market with long-tail depth |
| Over 120 | 10 | A large, fragmented market |

### Competition — 1 to 10

Read from the count of results and the review depth of the top rows.

| Signal | Score | Reading |
| --- | --- | --- |
| One brand, low review counts | 3 | Open field |
| Many brands, mixed review counts | 6 | Winnable |
| Many brands, median reviews over 1000 | 9 | Locked |
| Median reviews over 5000 | 10 | Closed, needs a different angle |

### Price room — 1 to 10

Read the median price of the search page, then subtract the referral fee and
the FBA fee for that size band.

| Margin after fees, as a share of price | Score | Reading |
| --- | --- | --- |
| Under 10 percent | 2 | The fee eats the margin |
| 10 to 25 percent | 5 | Thin, only works with low overhead |
| 25 to 40 percent | 8 | Healthy |
| Over 40 percent | 10 | Room to discount and advertise |

### Seasonality — 1 to 10

| Pattern | Score | Reading |
| --- | --- | --- |
| Flat through the year | 5 | Steady, predictable cash flow |
| One clear peak | 7 | Manageable, needs a build-up plan |
| Two or more peaks | 9 | Strong, needs inventory twice a year |
| A clear upward or downward trend | 6 | Read the direction before the score |

## Weights

| Business model | Demand | Competition | Price room | Seasonality |
| --- | --- | --- | --- | --- |
| Private label brand | 25 percent | 30 percent | 30 percent | 15 percent |
| Reseller | 30 percent | 25 percent | 35 percent | 10 percent |
| Amazon Associates publisher | 35 percent | 20 percent | 25 percent | 20 percent |

## Disqualifiers

A score never rescues these. Report them first and stop.

- **The median price sits under the referral fee.** The category cannot pay
  for the traffic it needs.
- **The top ten results are all one brand with over 5000 reviews.** There is no
  entry without a different product or a different price point.
- **The term has no suggestions and the search returns an accessory page.**
  The demand is for something else.
- **The category is restricted and the seller holds no approval.** The gating
  comes before the score.

## Worked example

Portable blender, Amazon.com.

- Demand: 146 terms across the expansion, so 10.
- Competition: 34 results, many brands, median 610 reviews, so 6.
- Price room: median price 24.99 dollars, referral fee about 15 percent, FBA
  fee about 5 dollars, so margin about 19 percent, so 5.
- Seasonality: one clear gift peak, so 7.

Weights for a private label brand give
0.25 x 10 + 0.30 x 6 + 0.30 x 5 + 0.15 x 7 = 2.50 + 1.80 + 1.50 + 1.05 = 6.85,
which is 6.9 out of 10.

The verdict: test, do not build a business on it. The price room is the
constraint, not the demand.

## What this score is not

It is not a search volume, a revenue forecast, or a profit forecast. It is a
comparison between a seed and another seed read the same way, on the same
marketplace, on the same day.
