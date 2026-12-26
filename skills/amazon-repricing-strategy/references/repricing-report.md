# The report blocks, the three tiers, the rules and the rule table

## Contents

- The blocks of the report
- The three pricing tiers
- The four core rules and the seasonal rules
- The margin protection layers
- The tool evaluation and the timeline
- Where each rule comes from

## The blocks of the report

| The block | What it holds |
| --- | --- |
| the competitive landscape | one row per seller: the market share estimate, the average price position (premium, match or below), the Buy Box win rate and the key strengths |
| the dynamic pricing strategy | the three tiers below |
| the repricing rules configuration | the four core rules and the seasonal and the promotional rules below |
| the tool evaluation | the comparison matrix (the monthly cost, the features, the ease of use, the integration and the ROI) and the selection rationale |
| the margin protection | the layered protection below |
| the performance monitoring | the win rate, the price position and the margin |
| the advanced strategies | the optimisation beyond the core loop |
| the timeline | the four week implementation |
| the ROI analysis and the next actions | the projection and the next steps |

## The three pricing tiers

| The tier | The strategy | The frequency | The competitive response |
| --- | --- | --- | --- |
| the high volume and high competition | the aggressive Buy Box targeting with the margin protected | every few minutes at the peak | match within a set amount or a share of the lowest competitor |
| the medium volume and moderate competition | the strategic positioning for the profit | every few hours | stay in the top three offers |
| the low volume and low competition | the premium positioning | daily or weekly | lead the market, minimal matching |

Every tier carries its price range with the margin, and its safety control: the
minimum margin and the absolute minimum never crossed.

## The four core rules and the seasonal rules

1. **The Buy Box targeting:** if the competitor price is below yours and the
   competitor holds the Buy Box, reduce to the competitor price less one cent,
   but never below the minimum margin price and never more than the daily
   reduction limit.
2. **The margin protection:** if the computed price is below the cost plus the
   fixed costs times the margin, set the protection price and send the alert.
3. **The inventory based rule:** over the maximum days of supply the pricing is
   aggressive; under the minimum it is premium.
4. **The velocity based rule:** under the target velocity the price is more
   competitive; over it the price is optimised for the margin.

The seasonal rules name the fourth quarter, the back to school, the Prime Day
and the Black Friday, and the post holiday clearance. The promotional rules
coordinate the coupon, the lightning deal, the competitor promotion and the
bundle.

## The margin protection layers

The absolute minimum (the cost plus the fulfilment plus the minimum margin, and
the category floor), the percentage limits (the daily change, the weekly range
and the competitive gap limit), and the layer the seller sets on top.

## The tool evaluation and the timeline

The comparison matrix names the tool, the monthly cost, the features out of 10,
the ease of use out of 10, the integration and the ROI estimate; the rationale
names the cost efficiency, the features, the scalability, the integration and
the support. The implementation runs four weeks: the setup, the rule test on
the low-risk products, the rollout with the monitoring and the review.

**A REPRICING RULE NEVER CROSSES THE FLOOR.** The floor is the absolute
minimum of the seller and the category floor of the marketplace.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The report names the competitive landscape with the win rate | the skill, Rules | the upstream, line 92 | Buy Box Win Rate |
| The three tiers carry a strategy, a frequency and a safety control | the skill, Rules | the upstream, line 111 | High-Volume, High-Competition Products |
| The Buy Box targeting rule reduces to the competitor less one cent and never below the floor | the skill, Rules | the upstream, line 139 | reduce_price_to = (competitor_price - $0.01) |
| The margin protection rule sets the protection price and the alert | the skill, Rules | the upstream, line 148 | Margin protection activated |
| The inventory based rule is aggressive over the maximum days of supply | the skill, Rules | the upstream, line 154 | apply_aggressive_pricing |
| The velocity based rule optimises for the margin over the target velocity | the skill, Rules | the upstream, line 164 | optimize_for_margin |
| The margin protection has the absolute minimum and the percentage limits | the skill, Rules | the upstream, line 210 | Absolute Minimum Prices |
| The tool evaluation compares the cost, the features, the ease and the ROI | the skill, Rules | the upstream, line 183 | Tool Comparison Matrix |
| The implementation runs four weeks | the skill, Rules | the upstream, line 201 | Week 1 |
| A repricing rule never crosses the floor | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
