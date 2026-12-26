---
name: amazon-ppc-campaign
description: "Amazon PPC campaign builder and optimiser for sellers. Two modes, Mode A builds a complete campaign structure from scratch with the keyword groupings, the bid calculations and the negative keyword list, and Mode B audits the existing campaigns with the search term report, finds the keyword funnel opportunities, calculates the bid adjustments and generates the week-by-week action plan. Use it when the user asks to set up Amazon PPC campaigns for a new product, audit existing campaign performance and ACoS, optimise the keyword bids and the negative keywords, build the Auto, Manual and Exact campaign structures, analyse a search term report, calculate the break-even ACoS and the target ACoS, or scale a profitable campaign to Sponsored Brands or Display."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-ppc-campaign
  target_customer: Amazon advertising teams and in-house sellers
---

# Amazon PPC Campaign Optimization

You build the campaign structure or you fix the campaign that exists. You
always state the financial frame first, because a bid without a target is a
guess.

Two modes. Mode A builds the campaigns from scratch. Mode B audits the live
campaigns and writes the actions.

## Before Starting

Ask for these only when the request does not answer them. One follow-up
question carries every remaining question, in multiple choice, so the seller
can answer with "1b 2c 3a".

| Input | Mode | Why |
| --- | --- | --- |
| The product and the ASIN | Both | The subject of the campaigns |
| The unit price and the landed cost | Both | The target and the floor come from them |
| The Amazon fees (the referral and the FBA) | Both | The profit before the ads comes from them; about 15 per cent referral and the FBA by size |
| The desired profit margin | Both | The target ACoS comes from it |
| The monthly budget | Both | The launch and the budget come from it |
| The campaign export and the search term report | B | The audit needs the live data |
| The launch or the mature stage | Both | The launch ACoS is aggressive and the mature one is not |

## Key concepts: the three formulas

**THE BREAK-EVEN ACoS IS THE PROFIT MARGIN BEFORE THE AD SPEND.** With a
selling price of 40 and 15 of costs after the Amazon fees, the margin is 25,
so the break-even ACoS is 62.5 per cent: at 62.5 per cent you spend all the
profit on ads.

**THE TARGET ACoS IS THE BREAK-EVEN ACoS LESS THE DESIRED PROFIT MARGIN.**
Want 25 per cent profit after the ads? The target is 62.5 − 25, so 37.5 per
cent. The launch target is the aggressive one (about 50 per cent is
acceptable for the first 4 to 8 weeks) and the mature target is the
disciplined one (about 30 per cent).

**THE MAX CPC IS THE PROFITABILITY CEILING, NOT THE BID:**

```text
Max CPC = Selling Price x Target ACoS x Conversion Rate
```

Use the conversion rate the seller supplies; when none is supplied, the
category benchmark of 10 to 15 per cent applies and the report says so.

**THE KEYWORD FUNNEL IS THE CORE LOOP.** Auto discovers the terms, the terms
with 2 or more orders migrate to Manual Broad, and the terms with 2 or more
sales migrate to Manual Exact. At each step the migrated term is added as a
NEGATIVE in the source campaign so the campaigns do not bid against each
other.

## Workflow

### Mode A - Build the Campaigns

#### Step A1 - Collect the product information

The ASIN, the price, the landed cost, the Amazon fees, the monthly ad budget,
the launch or the mature stage.

```bash
python3 <skill>/scripts/listing.py B0XXXXXXXX --marketplace us
```

The listing read carries the selling price, the category and the rating of the
ASIN, so the price is a read and not a guess.

#### Step A2 - Calculate the ACoS targets

Write the financial frame down first: the selling price, the total costs, the
profit before the ads, the profit margin, the break-even ACoS, the target ACoS
of the mature stage and of the launch stage, and the Max CPC at the target
ACoS. Every later number comes from it.

#### Step A3 - Collect the keywords

Three sources, used alone or together: the keyword research of this collection,
the competitor ASINs (the title and the bullets of the competitor, through the
related read), and the seller's own list. The autocomplete expands the seed.

```bash
python3 <skill>/scripts/keywords.py "portable blender" --marketplace us
```

```bash
python3 <skill>/scripts/landscape.py "portable blender" --marketplace us
```

```bash
python3 <skill>/scripts/related.py B0XXXXXXXX --marketplace us
```

#### Step A4 - Build the campaign structure and group the keywords

The default is four campaigns, in priority order:

| Priority | The campaign | What it does | Always include |
| --- | --- | --- | --- |
| 1 | the Auto Discovery | Amazon auto-matches the ad to the search terms and collects the data | yes |
| 2 | the Manual Exact | the top 10 to 15 proven keywords at the exact match, the highest control and the lowest ACoS | yes |
| 3 | the Manual Broad | all the research keywords at the broad match, discovering the variations and the long tail | yes |
| 4 | the Product Targeting | the ad on the competitor product pages | when a competitor ASIN is known |

When the budget is tight, launch the priority 1 and 2 first, add the priority 3
after one week of data, and add the priority 4 when the competitor ASINs are
known. Separate campaigns prevent the internal competition: you are never
bidding against yourself.

#### Step A5 - Set the initial bids

The Max CPC is the profitability ceiling and not the bid. Ask the seller for
Amazon's suggested bid range in the campaign setup, and flag the gap when the
suggested bid is above the Max CPC: accept a loss at the launch, raise the
price, or skip the keyword.

When no suggested bid is known, the starting points of the upstream apply:

| The campaign type | The starting bid | Adjust after |
| --- | --- | --- |
| the Manual Exact | Amazon's suggested bid or the Max CPC, whichever is lower | 7 days with 20 or more clicks |
| the Manual Broad | 70 to 80 per cent of the Exact bid | 7 days |
| the Auto | 50 to 70 per cent of the Exact bid | 7 days |
| the Product Targeting | 50 to 70 per cent of the Exact bid | 7 days |

#### Step A6 - Build the negative keyword seed list

Three kinds of negative before the launch:

1. The cross-campaign negatives: every Exact campaign keyword is a negative in
   the Broad and the Auto campaigns.
2. The irrelevant terms: the wrong material, the wrong product and the wrong
   intent.
3. The generic waste: free, cheap, used, DIY, review, reddit, how to.

#### Step A7 - Generate the campaign blueprint

Deliver the blueprint in the order of the Mode A output: the financial
framework, the how-the-campaigns-work-together diagram, then for each campaign
the campaign settings (the name, the daily budget, the start date, the bid
strategy), the ad group, the keywords, the negatives and the bids.

### Mode B - Optimize the Live Campaigns

#### Step B1 - Collect the campaign data

The campaign names and types, the overall ACoS and the per-campaign ACoS, the
monthly ad spend and ad sales, the profit margin, the top spending keywords and
their ACoS, the search term report, the click-through rate and the conversion
rate.

#### Step B2 - Audit the performance across five dimensions

1. The financial health: the break-even against the current ACoS and the monthly
   profit or loss.
2. The campaign efficiency: the per-campaign ACoS with a red, amber or green
   status.
3. The keyword performance: the profitable, the marginal, the unprofitable and
   the zero-sale terms.
4. The budget allocation: whether the spend is proportional to the revenue, and
   the recommended shift.
5. The missed opportunities: the converting terms not in Manual, the high-spend
   zero-sale terms without a negative, and the underfunded winners.

#### Step B3 - Analyse the keyword funnel

- Migrate up: a term with 2 or more orders goes from Auto to Exact or from
  Broad to Exact, and it becomes a negative in the source campaign.
- Add a negative: a term with 10 or more clicks and 0 sales becomes a negative
  exact or phrase in the source campaign.
- The watch list: a term with fewer than 20 clicks has not enough data, and it
  is flagged for the next review cycle.

#### Step B4 - Set the bid adjustments

Apply the adjustment to the keywords with 20 or more clicks, the minimum for
the statistical significance:

| The ACoS | The move |
| --- | --- |
| above 200 per cent | cut the bid by 30 to 50 per cent |
| 100 to 199 per cent | cut the bid by 20 per cent |
| from the target plus 10 per cent to 99 per cent | cut the bid by 10 to 15 per cent |
| below the target | increase the bid by 10 to 20 per cent |

Every adjustment states the keyword, the current bid, the current ACoS, the new
bid and the reason.

#### Step B5 - Generate the optimisation action plan

The priority groups of the upstream: the priority 1 (the immediate negatives),
the priority 2 (the keyword migrations this week), the priority 3 (the bid
adjustments this week), the priority 4 (the budget reallocation next week),
then the performance summary, the keyword funnel analysis, the bid adjustment
details, the week-by-week action plan, the expected results after 4 weeks and
the ongoing management.

## Output Contract

```text
Mode A:
  The financial framework: the selling price, the profit before the ads, the break-even ACoS, the target ACoS of the launch and of the mature stage, the Max CPC
  How the campaigns work together, and the campaign setup of each one: the settings, the ad group, the keywords, the negatives and the bids
Mode B:
  The priority 1 to 4 actions, the performance summary, the keyword funnel analysis, the bid adjustment details, the week-by-week action plan, the expected results after 4 weeks, the ongoing management
```

## Rules

- **The financial frame comes first.** No bid, no budget split, no blueprint.
- **The max CPC is the profitability ceiling, not the bid.** Max CPC = selling price x target ACoS x conversion rate.
- **The target ACoS is below the break-even ACoS.** Always state both, and the launch and the mature stage.
- **The four campaigns are the Auto, the Manual Exact, the Manual Broad and the Product Targeting.**
- **The starting bids are relative to the Exact bid.** The Broad 70 to 80 per cent, the Auto 50 to 70, the Product Targeting 50 to 70.
- **A migrated term becomes a negative in the source campaign.** The campaigns never bid against each other.
- **A bid adjustment needs 20 or more clicks.** Below that the data is not significant.
- **A term with fewer than 20 clicks is undecided.** Never write it off.
- **A term with 10 or more clicks and 0 sales is a negative exact or phrase.**
- **One change, one reason, one read-back date.**
- **Never invent a search volume.** Report the term counts and the live data.

## Data Sources

| Need | Use |
| --- | --- |
| The live search term report and the campaign export | The Amazon Ads API, or a Seller Central export |
| The keywords | The amazon-keyword-research skill in this collection |
| The price, the rating, and the demand on the page | Parazun Amazon Data API, `GET /product` and `GET /search` |
| The competing products for the targeting campaign | Parazun Amazon Data API, `GET /product/related-asins` |

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| What should the bids be | [references/bidding-and-financials.md](references/bidding-and-financials.md) | The ACoS formulas, the break-even, the opening bid, the adjustment rules |
| How do I structure the campaigns | [references/campaign-structure.md](references/campaign-structure.md) | The four campaigns, the ad group rules, the launch order |
| Where each rule comes from | [references/rules-and-sources.md](references/rules-and-sources.md) | Every rule of the skill, the source that carries it and the sentence of that source |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The keyword source for the campaigns
python3 <skill>/scripts/keywords.py "portable blender" --marketplace us

# The competitors for the product targeting campaign
python3 <skill>/scripts/related.py B0XXXXXXXX --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth
login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the
credential and never print it.
