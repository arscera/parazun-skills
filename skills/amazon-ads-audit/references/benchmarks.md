# The Benchmarks of an Audit

**Written from the upstream contract** at
`docs/upstream/claude-ads/ads/references/benchmarks.md`, which the upstream
verified on 2026-07-11 and refreshes quarterly. No numeric benchmark ships with
this skill, and none is a universal account threshold.

Benchmarks are comparison evidence. They are not pass or fail controls. Use one
to form a question, then decide from the advertiser's own economics, its cohort
and its same-window account data. **Never score an account down because it
differs from a cross-industry median.**

## The evidence contract

Record every one of these before a benchmark is quoted.

| The field | What it carries |
| --- | --- |
| The source | The publisher, the direct URL and the source id |
| The provenance | Platform, independent researcher, agency or vendor, or account data |
| The publication | The publication date and the retrieval date |
| The population | Platform, objective, format, geography, industry and sample size |
| The statistic | Mean, median, percentile, modelled result, or case study |
| The measurement | Numerator, denominator, attribution window, currency, and taxes and fees |
| The time | The observation window and the seasonality |
| The fit | Why the cohort is comparable to this account |
| The limits | Sponsorship, exclusions, survivorship bias, or a missing methodology |

If a field that could change the conclusion is unknown, label the benchmark
`provisional`. A platform-published uplift figure is `vendor-supplied`, and a
case study is never a general baseline.

## The comparison order

Use the narrowest defensible comparison.

1. The same account, the same objective, the same attribution definition, in a
   prior comparable period.
2. A same-account experiment or holdout with an agreed success metric.
3. First-party CRM or revenue cohort joined to the spend.
4. A comparable peer cohort with a disclosed methodology.
5. A broad industry or platform benchmark, labelled directional only.

Never blend sources that carry different attribution windows, currencies,
conversion definitions or funnel stages without normalising them and disclosing
the conversion.

## The account baseline

Build the baseline from complete periods only.

```text
baseline_window   = the periods before the evaluated change, excluding known outages
comparison_window = the same duration and the same conversion-lag maturity
delta             = (comparison - baseline) / baseline
```

Segment by platform, objective, campaign type, geography, new or returning
customer, and device **only when the segment holds enough observations to be
decision-useful**. Report a low-volume segment as uncertain. Never replace it
with an industry average.

For the cost and the value metrics, reconcile:

```text
CPA  = spend / accepted conversions
ROAS = accepted conversion value / spend
MER  = business revenue / total advertising spend
```

State whether the revenue is gross or net, and whether the spend includes fees,
credits and taxes. **Platform ROAS and business MER answer different questions
and are not interchangeable.**

## The questions to ask before a metric is read

| The metric | Ask before interpreting it |
| --- | --- |
| CTR | Which impression and click definitions, which placement mix, and which objective? |
| CPC and CPM | Which auction, geography, season, currency, and billing basis? |
| CVR | Which conversion, which denominator, which lag, and which consent population? |
| CPA and CPL | Was lead quality or downstream acceptance included? |
| ROAS | Which value source, which returns and cancellations, which attribution, and which customer cohort? |
| Frequency | Which reach window and which audience overlap, and is the measured performance deteriorating? |
| Creative fatigue | Is there a sustained change against a comparable baseline after the mix and the spend shifted? |

## The output contract

Every benchmark comparison carries the observed account value, the benchmark
value, the cohort fit, the source id, the confidence, and the decision it
informs.

**A gap is an observation, not a diagnosis.** The language of a recommendation
connects the gap to account evidence: the marginal efficiency, the query
quality, the creative-level decay, the conversion quality, or the incrementality.

## The prohibited uses

- A fixed minimum monthly budget presented as a platform requirement.
- A fixed conversion count, frequency, creative life or budget-to-CPA threshold
  presented as a universal truth.
- A vendor uplift percentage presented as an expected account outcome.
- A cross-platform cost comparison that does not normalise the objective and the
  outcome quality.
- A "top performer" or percentile claim with no population and no statistic
  definition.

For a platform-specific observed fact, use the control reference and its dated
source. **If no current source fits the account, omit the number and turn it
into a measurement question.**
