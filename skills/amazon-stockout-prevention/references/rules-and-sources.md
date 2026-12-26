# The rules of this skill, and their sources

## Where each rule comes from

Every rule the skill states, the place it is stated, the source that carries
it, and the sentence of that source. A rule the upstream does not hold is a
rule of the collection, and it carries the date of the repair that wrote it.

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Give no pricing guidance, in either direction | the skill, Rules, and step 5 | the upstream, line 147 | **Give no pricing guidance, in either direction.** |
| Never change a price or a campaign without the approval | the skill, Rules | the upstream, line 154 | Read-only by default |
| Never flag a HEALTHY SKU | the skill, Rules | the upstream, line 69 | **HEALTHY** — days_of_cover ≥ 21 |
| A velocity of zero is not a healthy SKU | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The gap in days is the headline | the skill, Rules | the upstream, line 96 | gap_days |
| Read the quantity that will arrive, not the quantity that was sent | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| Never invent an inventory or a sales number | the skill, Rules | the upstream, line 156 | Never invent inventory or sales numbers |
| A SKU in the 14 to 21 band is approaching risk | the skill, Rules | the upstream, line 75 | approaching |

## The contradiction this repair corrected

The pre-fix skill named "raise the price" as a prevention option. The upstream
forbids it: "Give no pricing guidance, in either direction." The option is
removed and the guardrail is restored as a rule of the skill.
