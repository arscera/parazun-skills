# The repricing rules

## Contents

- The four parts of a rule
- The four types of rule
- The guardrails
- A worked example

## The four parts of a rule

| The part | It is |
| --- | --- |
| The floor | The price below which the sale loses money. It is the seller's number, and it is in money and in per cent |
| The ceiling | The price above which the offer loses the Buy Box, or the price the brand holds |
| The trigger | The condition that fires the rule, and the read that carries it |
| The guardrail | The condition that stops the rule, so it cannot run away |

**A RULE WITHOUT A FLOOR IS NOT A RULE.** It is a hope with a percentage in
it, and the price war it starts is paid for by the margin of every other
listing of the seller.

## The four types of rule

| The type | The trigger | The read that carries it |
| --- | --- | --- |
| The match rule | The competitor price moved | The offers of the ASIN |
| The floor rule | The price fell below the floor | The offer price against the seller's floor |
| The ceiling rule | The price rose above the ceiling | The offer price against the brand price |
| The condition rule | The condition of the winning offer changed | The condition column of the offers |

**THE CONDITION RULE IS THE ONE PEOPLE FORGET.** A new offer at a lower price
with a used condition is not a competitor of a new offer, and the rule that
treats it as one drops the price for nothing.

## The guardrails

| The guardrail | It stops |
| --- | --- |
| The floor | A rule that cuts below the cost |
| The daily change limit | A rule that moves the price many times in a day |
| The margin check | A rule that moves the price while the campaign runs |
| The competitor check | A rule that follows a competitor that is itself out of stock |
| The rate limit | A rule that fires on a stale read |

## A worked example

The read of B0YOURPRODUCT gave four offers: the brand at 29.99 with a new
condition, a distributor at 28.49 with a new condition, an unknown seller at
26.99 with a new condition, and a used offer at 19.99.

The floor of the seller is 21.00, which is 70 per cent of the 29.99 price.

| The rule | The floor | The ceiling | The trigger | The guardrail |
| --- | --- | --- | --- | --- |
| The match rule | 21.00 | 29.99 | A new offer below the price of the brand | The competitor must be in stock and new |
| The floor rule | 21.00 | 29.99 | The computed price falls below 21.00 | The rule stops at the floor |
| The condition rule | 21.00 | 29.99 | The winning offer turns used | The rule does not fire below 24.99 |
| The ceiling rule | 21.00 | 32.99 | The price rises above the brand price | The rule does not fire in a peak week |

The unknown seller at 26.99 fires the match rule, and the computed price is
26.99, which is above the floor, so the rule is allowed to fire. The used
offer at 19.99 does not fire the match rule, because the competitor check
needs the condition to be new. The daily change limit stops the rules from
moving the price more than once a day.
