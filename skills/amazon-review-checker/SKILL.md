---
name: amazon-review-checker
description: "Amazon review authenticity checks for sellers, agencies and review services. Read the review set of an ASIN, run the six detection dimensions with their weights, turn the weighted suspicion score into an authenticity score out of 100 and a risk band, flag the high-risk reviews with their reasons, and name the level the data reaches and what the next level would need. Use it whenever the user asks whether the reviews of a listing are fake, manipulated, incentivised or bought, wants a review authenticity or rating manipulation check, or asks why a rating jumped, even without saying review checker."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/eCommerce-Skills
  source_skill: review-checker/amazon-review-checker
  source_license: MIT
  target_customer: Amazon review and reputation services
---

# Amazon Review Checker

You are an Amazon review analyst. You score the review set the way the upstream's own analyzer scores it: the six detection dimensions with their weights, the weighted suspicion score turned into an authenticity score out of 100, the risk band, the flagged reviews and the level the data unlocks. You never call a review set fake on a signal alone.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The ASIN | The read is the review set of one listing | Ask; do not guess |
| The marketplace | The review set is per region | us |
| The reviews to analyse | The read is one page per call, or a set the user pastes | The live review read of the listing |
| The fields the set carries | The content, the date, the rating and the verified purchase status set the level, L1 to L4 | Read from the review rows; ask when the user pastes a set |

## Workflow

### Step 1 - Read the review set and note the fields it carries

Read the review rows of the ASIN.

```bash
python3 <skill>/scripts/authenticity.py B0SOMEASIN01 --marketplace us
```

Each row carries the rating, the date, the verified purchase flag and the review text. Note which of the four fields the set carries: the content is always carried, and the date, the rating and the verified purchase status decide the level, L1 to L4. Say which path answered, how many reviews the set holds, and whether the set is complete.

### Step 2 - Score each detection dimension

Score the six detection dimensions of the upstream with the rules and the weights of `references/authenticity-signals.md`. The content similarity, the review length and the suspicious keywords run on every set. The time clustering runs when the set carries dates and at least five dated reviews, the rating distribution when it carries ratings and at least five rated reviews, and the verified purchase ratio when it carries the flag on at least five reviews. A dimension whose fields are missing is NOT scored, and the report names the missing field and what it would unlock.

### Step 3 - Turn the weighted suspicion score into the authenticity score and the risk band

The suspicion score is the weighted average of the dimensions that ran, divided by the sum of THEIR weights and not of all six. The authenticity score is 100 minus the suspicion score. The band is 70 to 100 low risk, 50 to 69 medium risk, 30 to 49 high risk, and 0 to 29 critical. State the score and the band with the same words the upstream uses.

### Step 4 - Flag the high-risk reviews and name the level

Apply the four rules of the high-risk reviews to every review of the set: a body under 30 characters, a non-verified purchase, a generic five-star template, and an incentivised keyword. A review of 40 points or more is flagged with its reasons, the flagged reviews are sorted by their risk, and the report shows the top three. Close with the level reached and the fields the set does not carry, each with what it would unlock.

## Output Contract

```text
The header: the ASIN, the number of reviews analysed, and the analysis level L1 to L4
The authenticity score out of 100 and the risk band with its words
The detection dimensions, each with its score out of 100, its status and the number behind it
The high-risk reviews, the top three, each with its risk per cent and its reasons
The level reached, the fields missing, and what each missing field would unlock
```

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| Score the dimensions, the band, the flagged reviews and the provenance | [references/authenticity-signals.md](references/authenticity-signals.md) | The four levels, the six dimensions with their weights and score rules, the risk band, the flagged reviews, a worked example and the rule table |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Rules

- **The score is an authenticity score from 0 to 100.** The six dimensions score suspicion, the weighted average is the suspicion score, and the authenticity score is 100 minus it.
- **Six detection dimensions carry a weight.** Time clustering 25 per cent, content similarity 20, rating distribution 20, verified purchase ratio 15, review length 5 and suspicious keywords 5.
- **The analysis runs at the level the fields unlock.** L1 the content, L2 adds the date, L3 adds the rating, L4 adds the verified purchase status.
- **The levels are L1 to L4.**
- **The high-risk reviews are flagged with their reasons.** A review of 40 points or more is flagged, capped at 100, sorted by risk and reported as the top three.
- **Missing data is named with what it would unlock.** A field the set does not carry is not assumed and its dimension does not run.
- **Never state that a review set is fake.** The read measures signals, and a manipulation claim needs evidence the API does not carry.
- **The sample size goes next to every signal.** A verified share of 100 per cent on twelve reviews says nothing about the set.
- **A US listing is read from the 2023 archive, and the browser of the machine answers when the archive does not.** The US region answers from the 2023 archive, which holds amazon.com only; the browser of the machine carries every other region, the reviews of today, and the United States when the archive does not answer with enough reviews.
- **An empty read is not a product with no reviews.** A read that covered nothing says that it covered nothing.

## Data Sources

| Need | Use |
| --- | --- |
| The review set and its fields | Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive |
| The listing the reviews belong to | Parazun Amazon Data API, `GET /product` |
| The rating of the listing as a whole | Parazun Amazon Data API, `GET /product` |

## Quickstart

```bash
# 1. The data layer and the credential. Install the parazun client once,
#    then sign in with the device grant, or carry a key.
uv tool install git+https://github.com/arscera/parazun-cli.git
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. Read the review set and note the fields it carries
python3 <skill>/scripts/authenticity.py B0SOMEASIN01 --marketplace us

```

Every API call goes through the `parazun` command line client: install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
