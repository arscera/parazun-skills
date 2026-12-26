# Bidding and Financials

The numbers that come before any bid. A bid without this frame is a guess.

## The three ACoS numbers

```text
ACOS = the advertising spend / the attributed sales
break-even ACoS = (the price - the landed cost - the fulfilment fee) / the price
target ACoS = the break-even ACoS - the profit margin you require
```

**The break-even ACoS** is the hard ceiling. At that ACoS the sale breaks
even, and every sale above it loses money on the advertising.

**The target ACoS** is below the break-even ACoS. The gap between the two is
what pays for the advertising and still leaves a profit.

**The target ACoS must be set before the campaigns exist.** A campaign
launched without one optimises for the wrong thing.

## The cost stack that feeds the break-even

| Line | The source |
| --- | --- |
| The price | The live price of the listing |
| The landed cost | The supplier cost plus the freight and the duty |
| The referral fee | The fee schedule for the category |
| The fulfilment fee | The fee schedule for the size and the weight band |
| The return allowance | A share of the sales, from the return rate |
| The advertising cost | The target ACoS times the price |

## The opening bid

```text
opening_bid = the price x the target ACoS x 0.40
```

The factor of 0.40 is deliberate. A new campaign collects data before it wins
volume, so the opening bid starts low and the search terms prove themselves.
A high opening bid on an unproven term spends the budget on learning that
costs money.

## The bid by keyword type

| The keyword type | The bid | The reason |
| --- | --- | --- |
| An exact term that already converts | The full opening bid | The term has proved itself |
| A broad term that is close to the exact term | 70 percent of the opening bid | The term may not convert yet |
| An automatic campaign | 50 percent of the opening bid | The campaign is a data collector |
| A product targeting campaign on a competitor | 40 percent of the opening bid | The click is expensive and the conversion is uncertain |
| A product targeting campaign on a complement | 60 percent of the opening bid | The intent is close |

## The adjustment rules

| The situation | The move | The cap |
| --- | --- | --- |
| The ACoS is under the target and the volume is good | Raise the bid | 10 to 20 percent at a time |
| The ACoS is under the target but the volume is low | Leave the bid, and check the conversion and the price | No change |
| The ACoS is 1 to 2 times the target, with enough clicks | Hold the bid and watch | One week |
| The ACoS is over 2 times the target, with enough clicks | Lower the bid by 30 percent, or negate the term | 30 percent at a time |
| The spend hit the daily budget with no conversion | Negate the term, or lower the bid to 0.20 | No negative bid |
| The clicks are below the threshold for a verdict | No change, and say the term is undecided | No change |

**The clicks threshold.** A term with one click and no sale is not a burner.
The threshold is usually around 15 to 20 clicks, or the spend that reached the
target ACoS on one sale. Say which threshold you used.

## The read-back

Every change carries the campaign, the term, the current bid, the new bid, the
reason, and the date the result is read. A change with no read-back date
never gets evaluated, and a change that is never evaluated never gets
reversed.

## The rules

- **Never set a target ACoS above the break-even ACoS.** It is a loss.
- **Never raise a bid on a term that has not converted.**
- **Never change a bid and the price in the same week.** Two changes at once
  hide each other.
- **Never judge a new term before the threshold of clicks.**
