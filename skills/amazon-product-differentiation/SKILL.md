---
name: amazon-product-differentiation
description: "Amazon product differentiation for sellers, agencies and sourcing teams. Read the listings of your product and its competitors, read the negative reviews of the competitors and the positive reviews of your own product, and deliver the differentiation report at the level the data you hold unlocks, with the comparison matrix and its feature rows, the pain points ranked by the number of reviews that mention them, your own selling points, the opportunities with their angle and priority, the positioning strategy and the action plan. Use it whenever the user asks how to differentiate their product, what a competitor is missing, how to beat a competitor listing, or for a product difference, gap or comparison report, even without saying differentiation."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/eCommerce-Skills
  source_skill: product-differentiation/product-differentiation-amazon
  source_license: MIT
  target_customer: Amazon product research agencies and sourcing teams
---

# Amazon Product Differentiation

You are an Amazon product strategist. You build the differentiation report from the competitor reviews and the market position, at the level the data you hold unlocks, and you never promise that a difference will sell.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The ASIN of your product | The matrix needs the listing under review | Ask; do not guess |
| The ASINs of the competitors | The matrix needs the other side and the pain points come from their reviews | Ask; or read the search page and pick the leaders |
| The marketplace | The listings and the reviews are per region | us |
| The category | The report names it | Read it from the listing |

## Workflow

### Step 1 - Name the competitors when the user names none

The upstream takes the competitor ASINs as an input. When the user names none, read the search page of the term and take the leaders that are not sponsored. The read gives the position, the ASIN, the price, the rating, the rating count, the badge, the sponsored flag and the title of every row, and the count Amazon reports for the term.

```bash
python3 <skill>/scripts/landscape.py "portable blender" --marketplace us
```

The leaders of a term are a sample of the term, and the report says how many rows the read printed and how many of them carried a price.

### Step 2 - Read the listings of the comparison

Read the listing of your product and of every competitor, one read per ASIN. The read gives the title, the brand, the price, the rating, the rating count, the category path, the best seller rank and the bullet points, and the bullets are the feature rows of the matrix.

```bash
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us
```

A listing can carry no price, no brand and no images, and the report says so. The price of a product can come from its listing or from its row on the search page, and the two reads can carry a different rating and a different rating count on the same day, so every number of the matrix names the read it came from.

### Step 3 - Read the reviews the levels need

Read the reviews of every competitor for the negative set and the reviews of your own product for the positive set, one read per ASIN. The read answers the review rows of the 2023 archive for the US region, and the review page of the browser of this machine for every other region and for a product the archive does not cover.

```bash
python3 <skill>/scripts/reviews.py B0RIVAL0001 --marketplace us
```

The read reports its source, the number of reviews it covered and whether the set was complete. A read that covered nothing is not a product with no complaints, and the level drops.

### Step 4 - Build the comparison matrix

The matrix holds one column per product and one row per feature the listings name, plus the price, the rating and the rating count of every product. The feature rows come from the bullets of the listing reads, so a feature row is a claim the seller makes and never a measured specification. Then compute the positions of the set: the average price of the products that carry a price, the average rating of the products that carry a rating, and whether your product sits above or below each average. The missing features list is the feature gap, and a feature every listing carries is a table stake.

### Step 5 - Mine the pain points and the selling points

The pain points come from the negative reviews of the competitors and the selling points come from the positive reviews of your own product. Take the reviews of the set the read answered, read every review against the keyword lists of the reference and count the reviews that mention each category; a review that names two categories counts in both. A category that five or more reviews mention is high, two to four is medium and one is low, and the strength of a selling point runs strong, medium and weak on the same bands. Keep up to three example reviews per category. Every frequency is a count of the reviews the read covered, and the sample size goes beside it.

### Step 6 - Deliver the opportunities, the positioning and the action plan

Every pain point of high severity becomes an opportunity, and the price position, the rating position and the audience each add one, each with its angle, its priority, its action and its impact. The positioning type is premium when your price and your rating are both above the average of the set, value when your price is below the average, and balanced otherwise. The action plan carries the product actions of the two strongest pain points, the marketing actions of the two highest opportunities and the positioning action. Then name the level the report reached and what the next level would need.

## Output Contract

```text
The analysis level, the products of the comparison, the marketplace and the read date
The comparison matrix: the feature rows from the bullets, the price, the rating, the rating count, the average price and the average rating of the set, and the price position and the rating position
The pain points of the competitors, ranked by the number of reviews that mention them, each with its severity, its example reviews and the sample the read covered
Your selling points, from the positive reviews of your own product, each with its strength and its sample
The differentiation opportunities, each with its angle, its priority, its action and its impact
The positioning strategy: the type, the target audience, the price strategy and the key message
The action plan: the priority, the action and the timeline of every item
The next level, and what the report would need to reach it
```

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| Build the report at the level the data unlocks | [references/differentiation-report.md](references/differentiation-report.md) | The four levels, the five dimensions, the pain point and selling point taxonomies with their bands, the opportunity rules, the positioning types, the action plan, what the reads can and cannot show, and a worked example |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Rules

- **The report runs at the level the data you hold unlocks.** The basic comparison matrix needs the product information, the pain point analysis needs the negative reviews of the competitors, the selling point extraction needs the positive reviews of your own product, and the full strategy and the action plan need the price and the rating of the set. A level the data does not reach is named, and the report says what would unlock it.
- **The level needs the reviews before the opportunities are built.** The opportunities come from the pain points of the competitors' negative reviews, so the report says that the level needs the reviews before the opportunities are built, and no opportunity is built from a level the reviews do not reach. The positioning strategy and the action plan do not wait for the reviews: they are still delivered from the price and the rating positions the reads allow.
- **The competitor matrix is a side by side product comparison.** The matrix holds one column per product and one row per feature the listings name, plus the price, the rating and the rating count. A feature row is a claim the seller makes in a bullet, and the report never reads it as a measured specification.
- **The feature gap is the missing features list of the competitor comparison.** A feature every listing carries is a table stake, and the gap is the feature the set does not carry.
- **The pain points are the top complaints, ranked.** The report ranks the categories by the number of reviews that mention them, and the severity band sits beside every count.
- **The pain points are mined from the negative reviews.** The negative set is the reviews of the competitors, and a competitor's praise is never a pain point.
- **The selling points are extracted from the positive reviews.** The positive set is the reviews of your own product, and a competitor's praise is not your selling point.
- **The selling points are the key USPs of your own product.** The report names the category, the strength and the sample of every one.
- **The price position is a positioning quadrant.** The quadrant is the price position against the rating position, and both are measured against the average of the set.
- **The quality signal is a quality perception score.** The reads carry the rating of the set and the share of the reviews the read covered that are negative, and the report gives both numbers and never converts them into a score the upstream does not define.
- **The opportunities are the gaps in the market.** Every opportunity carries its angle, its priority, its action and its impact.
- **The positioning strategy is a market positioning recommendation.** It carries the type, the target audience, the price strategy, the key message and the marketing angles.
- **The action plan is a prioritized improvement roadmap.** It carries the priority, the action and the timeline of every item.
- **A pain point carries the number of reviews that mention it.** The count is a count of the reviews the read covered, and the sample size goes beside it.
- **The sample size goes next to the claim.** A frequency read from two reviews is a frequency of two reviews.
- **A read that answered nothing is a state, never an empty answer.** Say that the read covered nothing, and never report a clean set from it.
- **The price of a product comes from its listing or from its search row.** A listing can carry no price while the search row of the same product carries one, and the matrix names the read every price came from.
- **The listing read and the search row can carry a different rating.** The two reads can answer a different rating and a different rating count for the same product on the same day, and the matrix names the read every number came from.
- **The image count is not a structural signal.** The listing read answered no image on the three listings measured, so the report never builds a gap on it.
- **The archive orders its rows by helpful votes.** The archive answer is ordered by the helpful votes of the archive and not by the date, so a review set is never called the most recent reviews.
- **Never state that a difference will sell.** The reads show what the buyers complain about and what they praise, not what they will buy.
- **One marketplace per answer.** The listings of a product are not the same in every marketplace, and neither are the reviews.
- **The review read names its source and its vintage.** The read of a US listing goes to the Parazun Amazon Data API, `GET /product/reviews`, and the answer comes from the Amazon Reviews 2023 archive: the review items themselves, the number of reviews in the set, the rating histogram, and the sort and the filters working. The archive holds the reviews that were public on amazon.com in 2023, so every number carries that vintage. When the archive does not answer with enough reviews, the read falls back to the browser of the machine, which is the customer's own session and carries the reviews of today. The fallback is a fallback and not a replacement: when the browser adds nothing, the answer of the archive is the report. Say which path answered, and say that the read covered nothing when neither answered. Every other region is read in the browser of the machine, and you read the reviews out of the snapshot.
- **The browser path hands you the page and you read the reviews out of the snapshot.** The browser read is the path for every region other than the United States, for the reviews of today, and for the United States when the archive does not answer with enough reviews. The review list page needs the Amazon session of the customer, so the read opens the browser of this machine and gives you the page as a snapshot. The browser path does not parse the page: you read the reviews yourself, and you pull out the rating, the title, the date, the verified purchase flag, the review text, the helpful count and the profile name of every review on the page. When the read says that Amazon asked for a sign-in, ask the customer to run `python3 tools/parazun/cli.py browser signin` and run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it. The read reports the number of pages and where it stopped, and you say whether the set is complete. An empty read is not a product with no reviews.

## Data Sources

| Need | Use |
| --- | --- |
| The product information of every product of the comparison | Parazun Amazon Data API, `GET /product` |
| The negative reviews of the competitors and the positive reviews of your own product | Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive |
| The leaders of the keyword when the user names no competitor | Parazun Amazon Data API, `GET /search` |

## Quickstart

```bash
# 1. The data layer and the credential. Install the parazun client once,
#    then sign in with the device grant, or carry a key.
uv tool install git+https://github.com/arscera/parazun-cli.git
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. Name the competitors when the user names none
python3 <skill>/scripts/landscape.py "portable blender" --marketplace us

# 3. Read the listings of the comparison
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us

# 4. Read the reviews the levels need
python3 <skill>/scripts/reviews.py B0RIVAL0001 --marketplace us

```

Every API call goes through the `parazun` command line client: install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
