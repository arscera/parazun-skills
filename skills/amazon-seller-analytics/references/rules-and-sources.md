# The rules of this skill, and their sources

## Where each rule comes from

Every rule the skill states, the place it is stated, the source that carries
it, and the sentence of that source. A rule the upstream does not hold is a
rule of the collection, and it carries the date of the repair that wrote it.

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| A revenue estimate is a projection, never a figure | the skill, Rules | the upstream, line 339 | Revenue estimates are projections, not actual figures |
| The private metrics of a seller are out of reach | the skill, Rules | the upstream, line 340 | Cannot access private seller metrics or inventory data |
| The growth read sees the launches that are visible | the skill, Rules | the upstream, line 341 | Growth analysis limited to visible product launches |
| A price is the price of the read | the skill, Rules | the upstream, line 342 | Pricing data may not reflect real-time changes |
| Cross-reference the rank, the reviews and the search visibility | the skill, Rules | the upstream, line 346 | Cross-reference BSR, reviews, and search visibility |
| Track the seller over 6 to 12 months | the skill, Rules | the upstream, line 348 | Monitor changes over 6-12 month periods |
| Compare inside the market segment | the skill, Rules | the upstream, line 350 | Compare performance within specific market segments |
| Account for the season | the skill, Rules | the upstream, line 352 | Account for peak/off-season performance variations |
| Benchmark three to five sellers | the skill, Rules | the upstream, line 354 | Always analyze 3-5 sellers for market context |
| The seller id is never invented | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| A read that fails is a state, never an empty answer | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| The catalogue is a page, and the sample is part of the claim | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| A value no read carries is written as MISSING | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| The archive vintage goes with every review number | the skill, Rules | the collection, this repair, read 2026-12-06 | none |

## What the two source kinds mean

**The upstream** is the vendored copy at
`docs/upstream/Amazon-Skills/amazon-seller-analytics/SKILL.md`. Its rule list
is `rules.json` beside it, and the quote of a row is the sentence that carries
the rule in that file.

**The collection** is this repair. A rule of the collection exists because the
API or the shared command line forces it, and it never replaces a rule the
upstream wrote.
