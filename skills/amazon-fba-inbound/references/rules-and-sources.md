# The rules of this skill, and their sources

## Where each rule comes from

Every rule the skill states, the place it is stated, the source that carries
it, and the sentence of that source. A rule the upstream does not hold is a
rule of the collection, and it carries the date of the repair that wrote it.

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Never advance a stage on an unconfirmed write | the skill, Rules | the upstream, line 167 | Always poll after a write — but bounded |
| Never poll more than three times | the skill, Rules | the upstream, line 168 | cap polling at 3 |
| Never choose a packing, placement, or transportation option for the seller | the skill, Rules | the upstream, line 156 | **Ask at every decision gate.** |
| A cancellation needs the explicit approval | the skill, Rules | the upstream, line 164 | **Cancellation needs confirmation.** |
| The placement and the transportation confirms sit behind a hard typed gate | the skill, Rules | the upstream, line 158 | **Irreversible / fee-charging confirms sit behind a hard typed gate.** |
| Set the packing information before the placement options | the skill, Rules | the upstream, line 95 | set packing info **before** generating placement options |
| A carrier mix is allowed only across different shipping modes and only when every shipment is PCP eligible | the skill, Rules | the upstream, line 126 | FBA_INB_0354 |
| A non-partnered carrier confirms the delivery window before the transportation | the skill, Rules | the upstream, line 129 | Non-partnered ordering |
| The cancellation void window is 24 hours for SPD and 1 hour for LTL | the skill, Rules | the upstream, line 165 | outside the void window |
| Never invent data | the skill, Rules | the upstream, line 171 | **Never invent data.** |
| Ask once for the entity id and the marketplace | the skill, Rules | the collection, this repair, read 2026-12-18 | none |

## The two source kinds

**The upstream** is the vendored copy at
`docs/upstream/selling-partner-agentic-toolkit/fba-inbound-management/SKILL.md`
with its three references, and a quote of a row is the sentence that carries
the rule in that file. **The collection** is this repair.
