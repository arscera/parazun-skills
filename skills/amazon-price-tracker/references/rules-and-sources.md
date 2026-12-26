# The rules of this skill, and their sources

## Where each rule comes from

Every rule the skill states, the place it is stated, the source that carries
it, and the sentence of that source. A rule the upstream does not hold is a
rule of the collection, and it carries the date of the repair that wrote it.

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Never write a price change without the approval | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| The margin floor is absolute | the skill, Rules, and the pricing rules | the upstream, line 232 | Price floor protection: Never below [X]% margin |
| A movement needs a baseline | the skill, Rules | the upstream, line 60 | Deploy real-time price monitoring across all target competitors and market segments with historical baseline establishment |
| The promotion evidence is read before the response | the skill, Rules | the upstream, line 39 | Promotion detection and competitive pricing intelligence with strategic response recommendations |
| No read names the Buy Box holder | the skill, Rules, and the monitoring setup | the collection, this repair, read 2026-12-06 | none |
| A failed read is a gap, never a zero | the skill, Rules, and the monitoring setup | the collection, this repair, read 2026-12-06 | none |
| Every rule has a review date, and a rule that fires twice in a day stops | the skill, Rules, and the pricing rules | the collection, this repair, read 2026-12-06 | none |
| A price carries the date it was read | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| One marketplace per watch | the monitoring setup | the collection, this repair, read 2026-12-06 | none |
| A watch with no alert rule is a log | the monitoring setup | the upstream, line 339 | Establish alert systems and notification frameworks for proactive management |
| Never delete a snapshot | the monitoring setup | the collection, this repair, read 2026-12-06 | none |
| A rule that has no read-back result is marked as such | the pricing rules | the collection, this repair, read 2026-12-06 | none |
| Never write a rule that changes the price and the campaign in the same step | the pricing rules | the collection, this repair, read 2026-12-06 | none |

## What the two source kinds mean

**The upstream** is the vendored copy at
`docs/upstream/Amazon-Skills/amazon-price-tracker/SKILL.md`. Its rule list
is `rules.json` beside it, and the quote of a row is the sentence that carries
the rule in that file.

**The collection** is this repair. A rule of the collection exists because the
API or the shared command line forces it, and it never replaces a rule the
upstream wrote.

## The upstream rules this skill does not state

The upstream states five more rules, and this skill does not carry them.

| The rule of the upstream | Why it is not here |
| --- | --- |
| Monitor continuously | The watch interval is an input of this skill, and the operator sets it |
| Protect the margin | The floor rule carries it, with the number of the operator |
| Focus on the Buy Box | No read of this collection names the Buy Box holder, so the skill sends the reader to the seller's own account instead of stating a priority it cannot measure |
| The total value is not only the price | No read carries the shipping cost or the tax of an offer, so the rule would point at nothing. The skill says the total cost to the buyer is MISSING |
| Time the moves with data | The rule families carry it, each with its trigger and its review date |

The three limits of the upstream are stated in the skill in their own words:
the monitoring is manual without automation, the Buy Box read is manual without
automation, and the pricing strategy is manual without automation.
