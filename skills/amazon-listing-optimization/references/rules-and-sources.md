# The rules of this skill, and their sources

## Where each rule comes from

Every rule the skill states, the place it is stated, the source that carries
it, and the sentence of that source. A rule the upstream does not hold is a
rule of the collection, and it carries the date of the repair that wrote it.

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Never invent a product fact | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| Never invent a claim | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| Never write a keyword that the product cannot serve | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| Every score shows its arithmetic | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| The backend terms fit the byte budget | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| The copy comes before the report | the skill, Rules | the upstream, line 406 | Never output only a report without the actual listing copy. |
| The output language follows the marketplace | the skill, Rules | the upstream, line 408 | Output language must match the target marketplace. |

## What the two source kinds mean

**The upstream** is the vendored copy at
`docs/upstream/Amazon-Skills/amazon-listing-optimization/SKILL.md`. Its rule
list is `rules.json` beside it, and the quote of a row is the sentence that
carries the rule in that file.

**The collection** is this repair. A rule of the collection exists because the
API or the shared command line forces it, and it never replaces a rule the
upstream wrote.
