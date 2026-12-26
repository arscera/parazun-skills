# The rules of this skill, and their sources

## Where each rule comes from

Every rule the skill states, the place it is stated, the source that carries
it, and the sentence of that source. A rule the upstream does not hold is a
rule of the collection, and it carries the date of the repair that wrote it.

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Never state a search volume you did not read | the skill, Rules | the upstream, line 196 | It does not provide exact monthly search volumes or sales estimates. |
| One read per marketplace | the skill, Rules | the upstream, line 82 | For multi-marketplace research, run the script once per marketplace. |
| Label every inference | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| A keyword with no suggestions is a finding, not a failure | the skill, Rules | the collection, this repair, read 2026-12-06 | none |
| An axis no read answered is unknown | the skill, Rules | the collection, this repair, read 2026-12-06 | none |

## What the two source kinds mean

**The upstream** is the vendored copy at
`docs/upstream/Amazon-Skills/amazon-keyword-research/SKILL.md`. Its rule list
is `rules.json` beside it, and the quote of a row is the sentence that carries
the rule in that file.

**The collection** is this repair. A rule of the collection exists because the
API or the shared command line forces it, and it never replaces a rule the
upstream wrote.
