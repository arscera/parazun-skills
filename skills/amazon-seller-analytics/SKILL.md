---
name: amazon-seller-analytics
description: "Read the public storefront of an Amazon seller and reverse-engineer the strategy behind it. Estimates the revenue, maps the product portfolio, reads the growth pattern and the market positioning, and writes the seller intelligence report, the seller comparison or the quick scorecard. Use it when the user asks to analyze a seller, to estimate a seller's revenue, to compare sellers, or to learn from a successful seller."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-seller-analytics
  target_customer: Amazon seller operations teams and management
---

# Amazon Seller Analytics

You read the public storefront of a seller and you reverse-engineer the strategy
behind it. You do not report a dashboard. You report what the seller sells, what
it earns, how it grew, and where it is vulnerable.

## Before Starting

| Input | Why it matters | Default |
| --- | --- | --- |
| The seller | The storefront the report is about | Ask. A name alone is not enough |
| The seller id, or the storefront link | The seller read takes the id, and the link carries it | Ask. The web search finds the link |
| The marketplace | Every number is a number of one marketplace | us |
| The comparison set | The upstream benchmarks three to five sellers | Ask; three when the request names none |
| The date of the read | The price, the rating and the rank are read on a date | Today |

**THE SELLER ID IS NEVER INVENTED.** The seller read takes an id. When the
request carries a name, find the storefront link with the web search, or open
the storefront page with the page read, and read the id out of the link. An id
that was not read is MISSING, and the report says so.

## Workflow

### Step 1 - Identify the seller and read the profile

```bash
python3 <skill>/scripts/seller.py A1B2C3D4E5 --marketplace us --products-limit 48
```

The command prints the name and the id of the seller, the rating and the number
of ratings, the ratings of the last 30, 90 and 365 days and of the lifetime with
their counts, the number of catalogue rows the answer carried, the number of
feedback entries it carried, the return and the shipping policies, and the
catalogue rows: the ASIN, the price, the rating, the rating count and the title.

**THE PRODUCT COUNT IS THE COUNT OF THE ROWS THE ANSWER CARRIED.** The
published specification gives the seller answer a page of products and a page of
feedback, and no total. Say the limit that was asked for and the number of rows
that came back, and treat a count that equals the limit as a page that was
probably cut.

**THE YEARS ON AMAZON ARE NOT IN ANY READ.** The seller answer carries no
account age. The market tenure is MISSING unless the web search of the agent
answers it, and the report says which of the two happened.

### Step 2 - Read the portfolio

The catalogue rows carry no category, so the category of a product comes from
its own listing read:

```bash
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us
```

The listing read prints the category path, the best seller rank, the variations,
the bullets, the description, the image count and the date the listing was
first available of one product. Read the
listings of the products that carry the portfolio: the whole page when the
budget allows, and the products with the highest rating count when it does not.
Say how many listings were read.

| The framework of the upstream | The reading |
| --- | --- |
| Focused | 80 per cent or more of the products sit in one category |
| Diversified | The products spread over three to five categories |
| Scattered | Many unrelated categories |

**THE SHARE IS A SHARE OF THE PRODUCTS THE READ RETURNED, AND NOT OF THE
REVENUE.** The upstream measures diversification on revenue, and this read has
no revenue. A seller with two hundred products in one category and two in
another is Focused by revenue and Scattered by product count, so the level is
written with the population it was computed on.

The product depth is the count of the rows, the variations of a core product and
the accessories beside it. The price architecture is the entry, core and premium
tiers of the prices the rows carry. Both are read from the same page, and both
carry the size of the sample.

### Step 3 - Estimate the revenue

| The method of the upstream | What it needs | What carries it |
| --- | --- | --- |
| BSR-based | The best seller rank of every product and a rank-to-sales rate of the category | The rank is in the listing read. The rate is an assumption, and the report states it |
| Review velocity | The reviews added per month and a review-to-sales ratio | The review read. The archive answers the US region with the reviews of 2023, so the velocity it gives is the velocity of 2023 |
| Market share | The size of the category and the share of the seller | No read carries the size of a category. MISSING |

```bash
python3 <skill>/scripts/reviews.py B0XXXXXXXX --marketplace us
```

The bands of the upstream: ten million dollars a year and above is a major
seller, one to ten million is a significant seller, one hundred thousand to one
million is an established seller, ten to one hundred thousand is a small seller,
and under ten thousand is a minimal seller. **A BAND IS AN ESTIMATE AND IT
CARRIES THE METHOD THAT PRODUCED IT.** A revenue figure without its method, its
window and its sample is not a finding.

### Step 4 - Read the growth pattern

| The pattern | What it reads |
| --- | --- |
| Vertical expansion | More products inside the same category, more variations of a core product |
| Horizontal expansion | New categories beside the old ones, products that cross-sell |
| Market tier evolution | A move from budget to premium, or the other way |

The launch timeline has one read and two limits. The listing read carries the
date the listing was first available, so the timeline of the listings that were
read is written from the listing reads. **THAT DATE IS THE DATE OF THE LISTING
AND NOT OF THE SELLER.** A private-label seller launched the product on that
date; a reseller offers a listing that was already there, so the date predates
the seller. The field is also empty on some listings, and an empty date is a gap
and never a zero. The move into a new category stays on the web search of the
agent, and the report says which of the two answered each part. The catalogue
of today is a snapshot, and a snapshot is not a trajectory.

### Step 5 - Read the positioning

| The question | What carries it |
| --- | --- |
| How does the seller present its products? | The listing read: the title, the bullets, the description, the images |
| What do the buyers say? | The review read: the complaint themes and the praise |
| What does the brand say about itself? | The web search of the agent |
| What is the price against the market? | The prices of the catalogue rows, against the price band of a search page when the request asks for it |

The differentiation strategy of the upstream is innovation leader, quality
premium, value champion or niche specialist, and the customer acquisition is
search optimisation, brand recognition, price competitiveness or bundling. Name
the one the evidence supports, and name the evidence.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
| Where each rule comes from | [references/rules-and-sources.md](references/rules-and-sources.md) | Every rule of the skill, the source that carries it, and the sentence of that source |

## Output Contract

```text
The seller intelligence report
  The seller overview: the brand names, the market tenure, the seller rating
    and the total feedback, the geographic focus, the estimated annual revenue
    and its band
  The product portfolio analysis: the composition by category, the
    diversification level with the population it was computed on, the price
    range, the depth, the top performers
  The revenue analysis: the monthly breakdown by category, the method, the
    window and the sample of every figure, and the growth trajectory
  The strategy deep dive: the market positioning and the operational read
  The growth pattern analysis: the expansion timeline and the launch strategy,
    with the date each listing was first available, the statement that the date
    is the date of the listing and not of the seller, and the listings that
    carry none
  The success factors: three factors, and the vulnerabilities

The seller comparison, when the request names more than one seller
  The comparison table: the revenue, the products, the average price, the
    strategy and the positioning of every seller
  The market share analysis, or MISSING with the read that would settle it
  The strategic insights: the leaders, the growth winners, the gaps, the
    opportunities. The gaps and the opportunities are read from the profile, the
    catalogue and the reviews of the seller itself; the leaders and the growth
    winners need the reads of the other sellers and say MISSING when no read
    carries them

The quick scorecard, when the request asks for a fast read
  The performance metrics with their bands: the revenue, the growth, the
    diversification, the market position
  The strategy summary: the strength, the focus, the approach, the risk

Every block that names a value no read carried says MISSING and names the read
that would settle it.
```

## Rules

- **A revenue estimate is a projection, never a figure.** The method, the window
  and the sample travel with the number.
- **The private metrics of a seller are out of reach.** No read carries the
  sessions, the conversion, the orders or the advertising of a seller.
- **The growth read sees the launches that are visible.** A catalogue of today
  is not a history.
- **A price is the price of the read.** Every price carries the date it was
  read.
- **Cross-reference the rank, the reviews and the search visibility.** One
  signal alone is a guess.
- **Track the seller over 6 to 12 months.** A conclusion about growth needs a
  window, and the window is stated.
- **Compare inside the market segment.** A seller is strong or weak against the
  sellers of its own category.
- **Account for the season.** A peak month is not a run rate.
- **Benchmark three to five sellers.** One seller is a case study, not a market.
- **The seller id is never invented.** An id that was not read is MISSING.
- **A read that fails is a state, never an empty answer.** A seller read that
  covered nothing is not a seller with no products.
- **The catalogue is a page, and the sample is part of the claim.** Say the
  limit that was asked for and the number of rows that came back.
- **A value no read carries is written as MISSING.** The years on Amazon, the
  price history and the size of a category are the three this skill meets.
- **The archive vintage goes with every review number.** A review set read from
  the 2023 archive describes 2023, and the number carries that year.

## Data Sources

| Need | Use |
| --- | --- |
| The seller profile: the name, the rating, the rating count, the ratings of the last 30, 90 and 365 days and of the lifetime, the return and the shipping policies | Parazun Amazon Data API, `GET /seller` |
| The catalogue of the seller: the ASIN, the price, the rating, the rating count and the title of every row the answer carried | Parazun Amazon Data API, `GET /seller` with the products |
| The category, the best seller rank, the variations, the bullets, the description, the image count and the date the listing was first available of one product | Parazun Amazon Data API, `GET /product` |
| The reviews of a product: the complaint themes and the velocity | Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive, and the browser of the machine answers every other region and the reviews of today |
| The seller id, the years on Amazon, the price history, the move into a new category and the statement the brand makes about itself | The web search of the agent |
| The stock depth: the message of the product page that says how many are left | The page read of the product page in the browser of the machine |
| The size of a category, for the market share method | No read carries it |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The profile, the catalogue and the feedback of the seller
python3 <skill>/scripts/seller.py A1B2C3D4E5 --marketplace us --products-limit 48

# The category, the rank and the copy of one product of the catalogue
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us

# The reviews of that product, for the complaint themes and the velocity
python3 <skill>/scripts/reviews.py B0XXXXXXXX --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
