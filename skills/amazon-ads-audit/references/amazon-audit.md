# The Amazon Ads Control Reference

The sixteen controls this skill tests, with the evidence question of each one.
The four states are pass, fail, unknown, and not_applicable.

**Catalog reviewed: 2026-10-07.** The date does not verify every control. The
registered source below carries its own review date, and a claim that needs a
newer source stays `unknown` until it has one.

## The category model

**This reference does not define an executable scoring profile.** Bind a
versioned profile whose categories cover the applicable controls and whose
weights total 100. Without that binding, produce the findings with no health
score.

A category weight is applied after the applicable controls of that category are
scored. It is never multiplied into a control.

## The runtime evaluation contract

- Treat each row as an applicability-first evidence question. Missing evidence
  is `unknown`. An unavailable or an ineligible surface is `not_applicable`.
- Verify the marketplace, the region, the seller and vendor relationship, the ad
  product, the API access, the attribution, the reporting grain and the retail
  ownership before a control is evaluated.
- The registered source below grounds the API availability only. The current
  product, the policy, the metric, the attribution, the catalogue and the format
  claims need additional dated official source ids, or account evidence.
- This reference is advisory and export read only. It provides no live Amazon
  API reader and no mutation adapter.

## The controls

| The ID | The category | The evidence question |
| --- | --- | --- |
| AMZ-M01 | Measurement | The profile, the marketplace, the region, the currency, the timezone, and the attribution window are explicit |
| AMZ-M02 | Measurement | The orders, the sales, the ACoS, the ROAS, the TACOS, the new-to-brand, and the retail metrics are not conflated |
| AMZ-M03 | Measurement | The asynchronous report lifecycle, the status, the download, the pagination, and the missing rows are validated |
| AMZ-M04 | Measurement | The Amazon Ads attribution is reconciled with the Seller and the business level outcomes |
| AMZ-S01 | Structure | The portfolios, the campaign types, the targeting, and the naming reflect the product and the objective |
| AMZ-S02 | Structure | Sponsored Products, Sponsored Brands, Sponsored Display, DSP, and video are evaluated separately |
| AMZ-T01 | Targeting | The automatic, the keyword, the product, the audience, and the defensive targeting have explicit purposes |
| AMZ-T02 | Targeting | The search term harvesting and the negatives are based on enough query and conversion evidence |
| AMZ-R01 | Retail | The Buy Box, the inventory, the price, the reviews, the detail page quality, and the suppression risks are checked |
| AMZ-R02 | Retail | The catalogue and the variation relationships support the advertised ASINs and the landing experience |
| AMZ-C01 | Creative | The Sponsored Brands, the video, the display, and the Store assets match the format and the product promise |
| AMZ-C02 | Creative | Materially different value propositions and formats are available for the testing |
| AMZ-B01 | Budget | The budget, the bid, the placement adjustments, and the pacing reflect the margin, the stock, the objective, and the evidence |
| AMZ-B02 | Budget | The automation changes respect the profile and the region scope, the learning impact, and the account ceilings |
| AMZ-P01 | Policy | The product eligibility, the claims, the creative, the audience, and the marketplace policy constraints are checked |
| AMZ-E01 | Experiment | The tests isolate one lever and account for the retail, the organic, the price, and the inventory changes |

## The four states

| The state | When it applies |
| --- | --- |
| pass | The evidence supports the control |
| fail | The evidence contradicts the control |
| unknown | The evidence was not reachable |
| not_applicable | The surface does not exist for this account |

**An unknown control is not a pass.** It reduces the evidence coverage, and
the coverage percentage is part of the report.

## The unscored classes

These stay unscored, and they are reported as opportunities rather than
findings:

- The optional features.
- The beta features.
- The premium features.
- The immutable features.
- The unavailable surfaces.
- The ineligible features.

## The registered official evidence

The October 7, 2026 review verified the API overview and the MCP open-beta
announcement. The exact creative-acceptance page exposed no reviewable policy
text, so its prior verification date was retained. Obtain directly readable,
placement-specific official policy before enforcing a creative limit. Amazon
native report normalization remains disabled pending an exact report contract.

- `amazon-ads-api-official`: [Amazon Ads API overview](https://advertising.amazon.com/about-api/)

Official sources override this summary when they change. Unsupported controls
stay `unknown`, and a vendor case study stays labelled and contextual.
