# The competitor analysis report

## Contents

- The four blocks of the report
- The alert thresholds
- The limitations
- Where each rule comes from

## The four blocks of the report

The upstream deliverable is one report with four blocks. Every block is
delivered, and a block whose read is missing says so.

```text
## Competitor Analysis Report: [Category]
**Marketplace:** Amazon [US/UK/DE/...] | **Analysis Date:** [the read date]
**Competitors Analyzed:** [count] | **Monitoring Period:** [the period the two reads cover]

### 1. Pricing Intelligence
| ASIN | Product | Current Price | Price Change | Alert Status |
The price range and the average price of the set.

### 2. Inventory & Availability
| ASIN | Stock Status | Restock Pattern | Opportunity Window |

### 3. Performance Metrics
| ASIN | BSR | Rating | Reviews | Review Velocity |

### 4. Market Opportunities
**Immediate Actions:** the price gap, the inventory opportunity, the feature gap
**Strategic Insights:** the weakness of the leader, the emerging segment, the seasonal demand
**Recommended Monitoring Alerts:** the alert rules below
```

**THE PRICE CHANGE IS THE DIFFERENCE BETWEEN TWO READS.** Without a stored
read the column says so, and the alert status is the status of the current
price and not a change.

**THE ALERT STATUS HAS THREE VALUES:** a major drop (a price fall of more than
10 per cent inside 7 days), a normal price (a move of 10 per cent or less), and
a minor rise. The three are the upstream's own labels.

**THE RESTOCK PATTERN IS THE SELLER'S OWN SERIES.** The API carries the
availability of the read and no history of it, so the pattern (weekly, monthly)
is what the seller recorded, and the cell says when the seller has no series.

**THE REVIEW VELOCITY IS THE COUNT OF THE REVIEWS PER WEEK** in the review
set the read returned, over the period the set covers. The US set is the 2023
archive, so the velocity carries that vintage.

**THE OPPORTUNITY WINDOW** is the reading of the stock status: an
out-of-stock competitor is a market gap, a low-stock competitor is a stock-out
risk, and an in-stock competitor leaves no window.

## The alert thresholds

The four alerts of the upstream:

| The alert | The trigger |
| --- | --- |
| A price drop | more than 10 per cent inside a 7-day period |
| A stock-out event | a top three competitor leaves the stock |
| A new product launch | a new ASIN in the category |
| A review velocity spike | more than twice the normal velocity |

## The limitations

The upstream states three: the skill cannot access real-time pricing APIs, it
carries no historical BSR data, and it sets no automated alert. This
collection adds the archive vintage of the US review read and the seller's own
store of the series.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The report has four blocks | the skill, Rules | the upstream, line 86 | Competitor Analysis Report |
| The price change is read against a stored read | the skill, Rules | the upstream, line 93 | Price Change |
| The alert status marks a major drop, a normal price and a minor rise | the skill, Rules | the upstream, line 95 | Major Drop |
| The inventory block names the restock pattern and the opportunity window | the skill, Rules | the upstream, line 103 | Opportunity Window |
| The performance block names the best seller rank, the rating, the review count and the review velocity | the skill, Rules | the upstream, line 111 | Review Velocity |
| The market opportunities name the price gap, the inventory opportunity and the feature gap | the skill, Rules | the upstream, line 122 | Feature gap |
| The alerts are a price drop over 10 per cent in 7 days, a stock-out, a launch and a review velocity spike over twice the normal | the skill, Rules | the upstream, line 130 | Price drops >10% in 7-day period |
| The series is the seller's own store | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
| Every price carries the read date | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
| The rank of a competitor comes from its listing read | the skill, step 2 | the collection, this repair, read 2026-12-18 | none |
