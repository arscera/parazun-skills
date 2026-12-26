# The authenticity signals

## Contents

- The four levels
- The six dimensions and their weights
- The score and the risk band
- The high-risk reviews
- A worked example
- Where each rule comes from

## The four levels

The analysis runs at the level the fields of the review set unlock, and the
report names the level it reached.

| Level | The data it needs | What it unlocks |
| --- | --- | --- |
| L1 Basic | the review content | content similarity, review length, suspicious keywords |
| L2 Advanced | the review content and the review date | time clustering |
| L3 Deep | the content, the date and the star rating | rating distribution |
| L4 Complete | the content, the date, the rating and the verified purchase status | verified purchase ratio |

A field the set does not carry is named, with what it would unlock: the
rating unlocks the rating distribution analysis, the date unlocks the time
clustering detection, the verified purchase status unlocks the verified
purchase analysis, and the reviewer information unlocks the account profile
analysis. The live review read carries the content, the date, the rating and
the verified purchase flag, so a live read reaches L4 whenever the archive
holds enough rows.

## The six dimensions and their weights

The six detection dimensions of the upstream, with the weight of each and the
score rule the upstream's own analyzer applies. A dimension whose fields are
missing is NOT scored, and its weight is not counted in the average.

| The dimension | The weight | The score rule |
| --- | --- | --- |
| Time Clustering | 25% | needs the date and at least 5 dated reviews. 40 points when more than half of the intervals between consecutive dates are 1 day or less, and 20 more when more than 70% are; 30 more when the busiest 2-day window holds more than 30% of the dated reviews |
| Content Similarity | 20% | needs at least 2 reviews. The share of the 3-word n-grams of the set that repeat, multiplied by 500, capped at 100; and when any pair of reviews over 20 characters shares more than half of its words (Jaccard), the score is at least 50 plus 10 for each similar pair |
| Rating Distribution | 20% | needs the rating and at least 5 rated reviews. 50 points when the five-star share is over 85%, and 30 when it is over 75%; 30 more when the five-star and one-star share is over 90% with the one-star share over 10%; 20 more when the two-, three- and four-star share is under 10% on a set of more than 10 |
| Verified Purchase Ratio | 15% | needs the flag and at least 5 reviews that carry it. 70 when the verified share is under 40%, 50 under 50%, 30 under 60%, and 10 otherwise |
| Review Length | 5% | every set. 40 points when more than 70% of the reviews are under 50 characters; 40 more when the coefficient of variation of the lengths is under 0.3 on a set of more than 10 |
| Suspicious Keywords | 5% | every set. The share of the reviews that carry one of the keywords, multiplied by 200, capped at 100. The keywords are received free, free product, in exchange, honest review, discount code, promotional, gifted, complimentary, five stars, 5 stars, best ever, amazing product, highly recommend, must buy and perfect product |

**EVERY DIMENSION IS A SCORE OUT OF 100 AND A STATUS.** Under 30 is a green
tick, 30 to 59 is a warning, and 60 or more is a red flag. The dimension line
carries the number behind the score: the busiest 48-hour window and the share
within one day, the number of similar pairs, the rating distribution, the
verified share with its count, the average length and the share of short
reviews, and the number of reviews that carry a keyword.

## The score and the risk band

The suspicion score is the weighted average of the dimensions that ran:

```text
suspicion = the sum of (dimension score x weight) / the sum of the weights of the dimensions that ran
authenticity = 100 - suspicion
```

A dimension that did not run is not in the average. The risk band is set by
the authenticity score:

| The score | The band | The reading |
| --- | --- | --- |
| 70-100 | Low risk | Reviews appear authentic |
| 50-69 | Medium risk | Some concerns found |
| 30-49 | High risk | Multiple red flags |
| 0-29 | Critical | Likely mass fake reviews |

## The high-risk reviews

Each review is scored on four rules, and the reasons travel with it:

| The rule | The points |
| --- | --- |
| The body is under 30 characters | 20 |
| The review carries the verified purchase field and is not verified | 25 |
| The review is five star, under 100 characters, and carries one of great, amazing, perfect, love it, best or excellent | 30 |
| The body carries an incentivised keyword: received free, in exchange, honest review or discount | 35 |

A review of 40 points or more is flagged, its score is capped at 100 and the
flagged reviews are sorted by their risk. The report shows the top three.

## A worked example

The upstream's own example reads ten reviews at L4 and delivers:

```text
ASIN: B08XXXXX | Reviews: 10 | Analysis Level: L4
Authenticity Score: 66/100
Medium Risk - Some concerns found.
Time Clustering: 70/100 - Max 6 reviews within 48h
Content Similarity: 24/100 - Found 0 highly similar review groups
High-Risk Reviews (Top 3)
1. Risk 75% - "Perfect!" - Reason: Too short, non-VP, templated 5-star
Missing: Reviewer info - Unlock "Account Profile Analysis"
```

**THE LIVE READ OF 2026-12-18.** The read of B0C2FF4JD1 on Amazon US answered
the 2023 archive with two reviews, one at one star and one at four stars. Two
rows are below the five-review floor of the time, rating and verified purchase
dimensions, so only the three L1 dimensions run, and the report says so: the
level is L1 and the value of the score is a statement about two reviews.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The score is an authenticity score from 0 to 100 | the skill, Rules | the upstream, line 20 | 0-100 comprehensive rating |
| Six detection dimensions carry a weight | the skill, Rules | the upstream, line 34 | Detection Dimensions |
| The analysis runs at the level the fields unlock | the skill, Rules | the upstream, line 23 | More data = deeper insights |
| The levels are L1 to L4 | the skill, Rules | the upstream, line 25 | Progressive Analysis Levels |
| The high-risk reviews are flagged with their reasons | the skill, Rules | the upstream, line 22 | Mark high-risk reviews with explanations |
| Missing data is named with what it would unlock | the skill, Rules | the upstream, line 116 | Account Profile Analysis |
| The risk band is set by the score | this reference, the risk band | the upstream, line 49 | Reviews appear authentic |
| The rating distribution is compared against a natural distribution | this reference, the dimensions | the upstream, line 40 | Chi-square test vs natural distribution |
| The review set can be read from a paste, a JSON input or the live read | this reference, the levels | the upstream, line 56 | Paste Reviews |
| Never state that a review set is fake | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
| The sample size goes next to every signal | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
| A US listing is read from the 2023 archive, and the browser of the machine answers when the archive does not | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
| An empty read is not a product with no reviews | the skill, Rules | the collection, this repair, read 2026-12-17 | none |
