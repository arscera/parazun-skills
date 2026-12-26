# The rules of this skill, and their sources

## Where each rule comes from

Every rule the skill states, the place it is stated, the source that carries
it, and the sentence of that source. A rule the upstream does not hold is a
rule of the collection, and it carries the date of the repair that wrote it.

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The financial frame comes first | the skill, Rules | the upstream, line 152 | the financial framework that governs all bid decisions |
| The max CPC is the profitability ceiling, not the bid | the skill, Rules | the upstream, line 167 | Formula: Max CPC = Selling Price × Target ACoS × Conversion Rate |
| The target ACoS is below the break-even ACoS | the skill, Rules | the upstream, line 123 | Target ACoS |
| The four campaigns are the Auto, the Manual Exact, the Manual Broad and the Product Targeting | the skill, Rules | the upstream, line 188 | Auto Discovery |
| The starting bids are relative to the Exact bid | the skill, Rules | the upstream, line 211 | Manual Exact |
| A migrated term becomes a negative in the source campaign | the skill, Rules | the upstream, line 129 | add the migrated term as NEGATIVE in the source campaign |
| A bid adjustment needs 20 or more clicks | the skill, Rules | the upstream, line 264 | keywords with 20+ clicks |
| A term with fewer than 20 clicks is undecided | the skill, Rules | the upstream, line 260 | Watch list |
| A term with 10 or more clicks and 0 sales is a negative exact or phrase | the skill, Rules | the upstream, line 259 | Add negatives |
| One change, one reason, one read-back date | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| Never invent a search volume | the skill, Rules | the collection, this repair, read 2026-12-18 | none |

## The two source kinds

**The upstream** is the vendored copy at
`docs/upstream/Amazon-Skills/amazon-ppc-campaign/SKILL.md`, and a quote of a row
is the sentence that carries the rule in that file. **The collection** is this
repair.

## The numbers this repair removed

The pre-fix skill carried a Max CPC multiplier of 0.40 and a budget split of
25, 40, 20 and 15 per cent, and the bid by intent type (40 per cent for a
competitor page). The upstream carries the conversion-rate formula and the
bid relative to the Exact bid. The reference `bidding-and-financials.md` now
carries the upstream numbers.
