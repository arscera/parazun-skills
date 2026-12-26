# The dashboard blocks, the alert thresholds and the rule table

## Contents

- The blocks of the dashboard
- The alert thresholds
- The competitor and SERP blocks
- The performance correlation
- The timeline
- The limitations
- Where each rule comes from

## The blocks of the dashboard

| The block | What it holds |
| --- | --- |
| the header | the monitoring date, the keywords tracked, the active alerts and the competitive threats |
| the position overview | the keywords of each category, the distribution over top 3, top 10 and top 20, the changes over the last 24 hours, the active alerts and the monitoring frequency |
| the priority keyword status table | the keyword, the current position, the previous position, the change, the alert level, the last update and the next check |
| the alert status legend | stable, watch and action required |
| the SERP analysis | the organic results from position 1 to 20, the sponsored placements, the featured content and the SERP features |
| the change detection | the new entries, the dropped results, the position volatility and the featured content changes |
| the competitive intelligence | the competitor table with the shared keywords, the average position, the trend, the threat level and the strategic response, and the moves of the last 7 days |
| the alert system | the three tiers below |
| the performance correlation | the CTR, the conversion, the traffic value and the business impact per position band |
| the prediction | the short-term forecast, the 30 day projection, the seasonal forecast and the threat assessment |
| the multi-marketplace table | the marketplace, the keywords tracked, the average position, the local competition and the opportunity score |
| the optimisation recommendations | the high priority actions, the strategic initiatives and the resource allocation over the four areas of the upstream |
| the timeline | the four phases below |
| the next actions | the five items of the upstream |

## The alert thresholds

| The tier | The trigger |
| --- | --- |
| critical, immediate | a drop of more than 5 places on a priority keyword; falling out of the top 10 for a high volume term; disappearing from the top 100; a competitor overtaking the top 3 |
| warning, a 4 hour delay | a drop of 2 to 4 places on a priority keyword; a new competitor in the top 10; a significant SERP feature change; a mobile and desktop discrepancy |
| monitoring, a daily summary | every change of more than 1 place; the competitive activity summary; the trending keyword; the performance correlation |

## The competitor and SERP blocks

The competitor table carries the shared keywords as a share of the total, the
average position, the trend, the threat level and the strategic response. The
move of the last 7 days names the competitor, the keyword and the positions it
moved between.

The SERP block reads the organic results, the sponsored placements (the top
sponsored, the product ads, the brand ads and the competitive spend), the
featured content (Amazon's Choice, the Best Seller badge, the deal placement
and the video) and the SERP features (the frequently bought together, the
customers also viewed, the compare similar items and the mobile against the
desktop).

## The performance correlation

| The band | What it reads |
| --- | --- |
| position 1 to 3 | the average CTR, the clicks a month per keyword, the conversion and the revenue attribution, the traffic value and the business impact |
| position 4 to 10 | the same |
| position 11 and lower | the same |

The revenue attribution names the direct revenue impact, the position value
analysis, the competitive loss assessment and the opportunity quantification.
The prediction names the 7 day forecast, the 30 day projection, the seasonal
forecast and the algorithm adaptation.

## The timeline

| The phase | The weeks |
| --- | --- |
| the core monitoring | the week 1 |
| the advanced analytics | the weeks 2 and 3 |
| the strategic optimisation | the weeks 4 to 6 |
| the market leadership | the month 2 and after |

## The limitations

The upstream states four: the position monitoring is manual without the
automated tracking, the competitive intelligence is manual research, the SERP
analysis is a manual review, and the performance correlation is a manual
calculation.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The dashboard opens with the monitoring date, the keywords, the alerts and the threats | the skill, Rules | the upstream, line 87 | Monitoring Date |
| The priority keyword table carries the change, the alert level and the next check | the skill, Rules | the upstream, line 100 | Alert Level |
| The alert legend is stable, watch and action required | the skill, Rules | the upstream, line 107 | Stable: |
| A drop of more than 5 places is a critical alert | the skill, Rules | the upstream, line 185 | Position drops >5 places for priority keywords |
| A drop of 2 to 4 places is a warning alert | the skill, Rules | the upstream, line 191 | Position drops 2-4 places for priority keywords |
| The monitoring tier reports every change of more than 1 place | the skill, Rules | the upstream, line 195 | All position changes >1 place |
| The competitor table carries the shared keywords, the average position and the threat level | the skill, Rules | the upstream, line 158 | Shared Keywords |
| The performance correlation reads each position band | the skill, Rules | the upstream, line 220 | Position 1-3 Keywords |
| The timeline has four phases | the skill, Rules | the upstream, line 304 | Phase 1: Core Monitoring Setup (Week 1) |
| Monitor frequently and set threshold alerts | the skill, Rules | the upstream, line 356 | Monitor frequently |
| The history is the seller's own store | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The sponsored flag is reported with every position | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
