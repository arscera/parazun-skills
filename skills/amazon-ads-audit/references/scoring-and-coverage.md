# Scoring and Coverage

The score is optional. The coverage is not.

## The rule of this skill

**No scoring profile is bound to this skill, so it produces no health score.**
The findings, the evidence coverage, the regulatory exposure and the
opportunities are the deliverable. A number on the health of the account would
be an invented number.

The upstream ships an initial Amazon reference profile and disables it in its
own words: a disabled profile yields no account health and no approved evidence
coverage, and the reference weights must not be copied into a run. That profile
is not copied here, because it is disabled and because it names a category the
Amazon control set does not have.

## The four outputs

Keep them separate. Never let one stand in for another.

1. **The health score.** Observed performance and implementation health, 0 to
   100. Absent in this skill.
2. **The evidence coverage.** The proportion of the applicable control weight
   that has a known result.
3. **The regulatory exposure.** An independent risk summary, never score
   padding.
4. **The opportunities.** The unscored optional, beta, premium, immutable,
   unavailable and ineligible capabilities.

**Do not publish a letter grade.** Pair every score with its coverage status and
its data window.

## The control states and the denominators

| The state | The meaning |
| --- | --- |
| pass | The evidence satisfies the control |
| fail | The evidence does not satisfy the control |
| unknown | Applicable, and the evidence is missing or inconclusive |
| not_applicable | The control does not apply to this account or campaign |

`not_applicable` is removed from the health denominator and from the coverage
denominator. `unknown` is removed from the health calculation and **stays in
the coverage denominator**.

## The severity weights

The severity is owned by the bound registry. These are the weights of the
contract, and they are not to be assigned in a prompt and not to be copied into
a run.

| The severity | The weight | The meaning |
| --- | ---: | --- |
| critical | 5 | Immediate material revenue, data, account, privacy, or policy risk |
| high | 3 | Material performance or operational risk |
| medium | 1 | Meaningful improvement with lower urgency |
| informational | 0 | Context or an unscored opportunity |

Severity is the impact if the control fails. It is never inflated because a
feature is new or strategically interesting.

## The category calculation

For each category, over the known applicable controls only:

```text
category_health   = 100 * sum(pass_weight) / sum(known_control_weight)
category_coverage = 100 * sum(known_control_weight) / sum(applicable_control_weight)
```

A failed control earns zero, and a category never multiplies its declared
weight into every control.

```text
platform_health = sum(category_health * category_weight)
```

The caller supplies a versioned profile whose category weights total exactly
100. A category with no applicable control is removed for that run and the
remaining weights are renormalized.

## The coverage status bands

| The coverage | The status | The reporting rule |
| ---: | --- | --- |
| 80 to 100 percent | graded | Publish the health with the coverage |
| 60 to 79.99 percent | provisional | Publish the health, labelled provisional |
| below 60 percent | insufficient_evidence | Do not present the health as an account grade |

An unknown critical control appears in the priority output even when the total
coverage stays above 80 percent.

## What this skill reports instead of a coverage percentage

The coverage of the contract is a proportion of WEIGHT, and the weight needs a
bound profile. This skill binds none, so it reports the counts and says what
they are:

```text
the controls read        the count of pass and fail
the controls unknown     the count of unknown
the controls not applicable   the count that left both denominators
```

A count is not the coverage percentage of the contract, and the report says so.
An unknown control is never counted as a pass.

## The finding format

Every finding carries:

| The field | The content |
| --- | --- |
| The control | The id and the category |
| The state | pass, fail, unknown, or not_applicable |
| The evidence | The number and its source |
| The diagnosis | Why the evidence shows that |
| The recommendation | What to change |
| The confidence | High, medium, low, or none, with the reason |

**A finding with no evidence is an opinion.** It is reported in the
contradictions or the missing inputs, not as a finding.

## The recommendations

Scores prioritise investigation. They do not authorise a change. Every
recommendation cites the finding it answers, declares its confidence, considers
the sample size and the conversion lag, and passes the mutation gate before any
account write.

## The deduplication

- Model one canonical risk as one scored control with several observations.
- Do not score a root failure and every symptom of it as separate penalties.
- Record the feature availability, the account eligibility, the geography, the
  campaign type and the maturity before a control is declared applicable.
- Keep a watch-list item unscored until it affects the account, and never score
  the adoption of a newly announced feature as health.

## The unscored opportunities

An opportunity is a surface that could be used and is not. It is reported with
the class it belongs to: optional, beta, premium, immutable, unavailable, or
ineligible. It never carries a score, and it never appears as a finding.
