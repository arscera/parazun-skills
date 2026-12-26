# The review analysis report

## Contents

- The output blocks
- The rule table
- Where each rule comes from

## The output blocks

The report of the upstream has six blocks, and every one of them is delivered.
The template is in the skill, and this page says what each block holds.

| The block | What it holds | The read behind it |
| --- | --- | --- |
| The summary header | the product, the number of reviews analysed and the average rating of the sample | the review read, and the listing read for the aggregate rating |
| The sentiment overview | the top three positive themes, the top three negative themes and the overall sentiment | the review read |
| The complaint analysis | one row per complaint: the issue category, the frequency, the severity, the impact and an example quote | the review read |
| The feature request insights | the three most requested features, with the share of the reviews that asked for each, the exact customer language and the gap against the competitors | the review read, and the reviews of the similar products |
| The competitive intelligence | the alternatives mentioned, the switching triggers and the competitive advantages | the reviews of two or three similar products |
| The action priorities | the immediate fixes, the product development and the marketing opportunities | the blocks above |

**THE SEVERITY IS A JUDGEMENT AND THE FREQUENCY IS A COUNT.** The upstream
asks for High, Medium or Low beside the frequency and the impact on the
rating. The count is the number of reviews that carry the complaint. The
severity is the reader's judgement of what the complaint does to the product,
and the report says which one it is stating. The sample size goes beside both.

**THE IMPACT IS THE RATING IMPACT.** It is the rating the reviews of that
complaint carry against the rating of the sample. When the sample is too small
to say, the cell says so and never states a number.

**THE OVERALL SENTIMENT IS POSITIVE, MIXED OR NEGATIVE.** It is read from the
theme balance and the rating spread of the sample, and the sample size is
stated with it.

## The rule table

Every rule the skill states, the source that carries it, and the sentence of
that source. A rule the upstream does not hold is a rule of the collection and
carries the date of the repair that wrote it.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The complaints are ranked by frequency and by severity | the skill, Rules | the upstream, line 44 | Issue severity ranking by frequency |
| The sample spans the rating levels | the skill, Rules | the upstream, line 66 | Sample recent reviews across rating levels |
| One-star, three-star and five-star reviews are all read | the skill, Rules | the upstream, line 151 | Examine 1-star, 3-star, and 5-star reviews for different insights |
| The recent reviews come first | the skill, Rules | the upstream, line 153 | Prioritize recent reviews for current product sentiment |
| The sentiment is scored by the feature of the product | the skill, Rules | the upstream, line 75 | Sentiment scoring by product features |
| A feature request carries a priority | the skill, Rules | the upstream, line 51 | Feature demand prioritization |
| The alternatives the reviewers name are read | the skill, Rules | the upstream, line 56 | Alternative product mentions |
| Two or three similar products are analysed for context | the skill, Rules | the upstream, line 155 | Always analyze 2-3 similar products for context |
| Each complaint carries its impact on the rating | the skill, Rules | the upstream, line 104 | Rating impact |
| The findings are grouped by immediate fixes and by development priorities | the skill, Rules | the upstream, line 157 | Group findings by immediate fixes vs development priorities |
| The exact phrases of the customers are kept | the skill, Rules | the upstream, line 159 | Capture exact phrases customers use for marketing copy |
| The report names the limits of the sample | the skill, Rules | the upstream, line 144 | Analysis based on visible review sample |
| A trend needs a historical comparison | the skill, Rules | the upstream, line 145 | Sentiment trends require historical comparison |

**THE TWO SOURCE KINDS.** The upstream is the vendored copy at
`docs/upstream/Amazon-Skills/amazon-review-analyzer/SKILL.md`, and a quote of
a row is the sentence that carries the rule in that file. The collection is
this repair; a rule of the collection exists because a read of this collection
forces it, and it never replaces a rule the upstream wrote.

## The rules of the collection

The rules this repair added, each with its date.

| The rule | Why it exists | The date |
| --- | --- | --- |
| A failed read is a state | the API answers a state when the archive does not cover the product, and an empty answer would read as a product with no reviews | 2026-12-17 |
| Every percentage names its sample | a share of the reviews the read covered is not a share of the reviews of the product | 2026-12-17 |
| The listing's aggregate rating and the sample's average rating are named apart | they are two different numbers | 2026-12-17 |
