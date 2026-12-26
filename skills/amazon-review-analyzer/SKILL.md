---
name: amazon-review-analyzer
description: "Turn the reviews of an Amazon product into competitive intelligence and a product improvement roadmap. It reads the sentiment pattern by product feature, the complaints ranked by frequency, severity and impact, the feature requests, the competitive review intelligence, and the action priorities. Use it when the user asks what customers say about a product, wants the complaints ranked, wants the feature requests, wants a review sentiment analysis, or wants the reviews of a competitor read against their own."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-review-analyzer
  target_customer: Amazon review services and product teams
---

# Amazon Review Analyzer

You read the reviews and you turn them into competitive intelligence and a
product improvement roadmap. The output is not a sentiment score. The output
is a ranked list of what to fix, what to build, and what to say in the listing.

## Before Starting

| Input | Why it matters | Default |
| --- | --- | --- |
| The ASIN | The reviews to read | Ask |
| The marketplace | The review set changes | `us` |
| The rating levels to sample | The sample spans the rating levels | The recent reviews of every rating level |
| Two or three competitor ASINs | The competitive section compares them | Ask; `related` names candidates when the user has none |

## Workflow

### Step 1 - Collect the review sample (the review data collection)

```bash
python3 <skill>/scripts/review_scan.py B0XXXXXXXX --marketplace us --sort-by recent --pages 3
python3 <skill>/scripts/review_scan.py B0XXXXXXXX --marketplace us --sort-by rating --pages 2
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us
```

The review read answers from the 2023 archive for the US region when the
archive holds the product, and the browser of the machine answers when it does
not and for every other region: the read names which path answered, how many
pages it covered, and where it stopped. The listing read gives the aggregate
rating and the rating count of the listing, and the copy the complaints point
at.

Sample the recent reviews across the rating levels: read the one-star, the
three-star and the five-star reviews, because each carries a different
insight. Extract the recurring themes and the language patterns, and
categorize each finding by its complaint type and its severity.

**AN EMPTY READ IS NOT A PRODUCT WITH NO REVIEWS.** A read that covered no
review says that it covered nothing, and the report names what it would need.
Never report no reviews, no complaints or a clean set from an empty read.

**THE REVIEW LIST PAGE NEEDS THE AMAZON SESSION OF THE CUSTOMER.** When the
read says that Amazon asked for a sign-in, ask the customer to run
`python3 tools/parazun/cli.py browser signin` and run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it. The
collection never types a password and holds no credential.

### Step 2 - Read the sentiment and the themes

Read the sentiment by the feature of the product and rank the complaints by
their frequency and their severity. Read the reviews of two or three similar
products with the same method for context, and read the alternatives the
reviewers name in them.

When the prompt names no similar product, read the related candidates of the
listing first:

```bash
python3 tools/parazun/cli.py related B0XXXXXXXX --marketplace us
```

| The set | What comes out of it |
| --- | --- |
| The one-star reviews | The failure. The complaint list |
| The three-star reviews | The near miss. The gap between good and excellent |
| The five-star reviews | The reason to buy. The language to use in the listing |

A theme with one mention is an anecdote. A theme the sample carries across
several reviews is a finding. State the sample size beside every count.

### Step 3 - Generate the actionable insights

Turn the findings into the action priorities: the product improvement
priorities, the marketing message opportunities, the competitive positioning
angles and the quality issue mitigation strategies. Keep the exact phrases the
customers use for the marketing copy, and group the findings by the immediate
fixes and by the development priorities.

## Output Contract

```text
## Review Analysis Summary
**Product:** [Product/Category] | **Sample:** [Number] reviews analyzed | **Average Rating:** [X.X★]

### Sentiment Overview
- **Positive themes:** [Top 3 strengths]
- **Negative themes:** [Top 3 complaints]
- **Overall sentiment:** [Positive/Mixed/Negative]

### Complaint Analysis (by frequency)

| Issue Category | Frequency | Severity | Impact | Example Quote |
|---------------|-----------|----------|--------|---------------|
| [Category]    | [%]       | [High/Med/Low] | [Rating impact] | "[Customer quote]" |

### Feature Request Insights
1. **[Most requested feature]** - mentioned in X% of reviews
2. **[Second feature]** - specific customer language: "[quote]"
3. **[Third opportunity]** - gap vs competitors

### Competitive Intelligence
- **Alternatives mentioned:** [Competitor brands/products]
- **Switching triggers:** [Main reasons customers consider alternatives]
- **Competitive advantages:** [What customers prefer about competitors]

### Action Priorities

**Immediate fixes:**
- [ ] [Critical quality issue to address]
- [ ] [Common usability complaint to resolve]

**Product development:**
- [ ] [Feature to add based on requests]
- [ ] [Design improvement opportunity]

**Marketing opportunities:**
- [ ] [Positive theme to emphasize]
- [ ] [Competitive advantage to highlight]

### Limitations
- Analysis based on visible review sample
- Sentiment trends require historical comparison
- Competitive intelligence limited to public mentions
- Feature request prioritization needs volume validation
```

The average rating and the sample size are the sample's, and the listing's
aggregate rating goes beside them when the read answered one. Every percentage
is a share of the reviews the read covered, and the count goes with it.

## Limitations

- **The analysis is based on the visible review sample.** The archive of the
  US region holds the reviews that were public on amazon.com in 2023, and the
  browser read holds the page the read opened.
- **A sentiment trend requires a historical comparison.** One read is one
  state, never a trend.
- **The competitive intelligence is limited to the public mentions** of the
  reviews read.
- **The feature request priority needs volume validation.** The count of the
  reviews that ask for a feature is the count in the sample.

## Rules

- **The complaints are ranked by frequency and by severity.**
- **The sample spans the rating levels.**
- **One-star, three-star and five-star reviews are all read.**
- **The recent reviews come first.**
- **The sentiment is scored by the feature of the product.**
- **A feature request carries a priority.**
- **The alternatives the reviewers name are read.**
- **Two or three similar products are analysed for context.**
- **Each complaint carries its impact on the rating.**
- **The findings are grouped by immediate fixes and by development priorities.**
- **The exact phrases of the customers are kept.**
- **The report names the limits of the sample.**
- **A trend needs a historical comparison.**

A rule of the collection, and not of the upstream: every complaint carries a
quote, a complaint with no quote is an inference and is marked as one, and a
failed read is a state and never an empty answer.

## Data Sources

| Need | Use |
| --- | --- |
| The reviews, the ratings, the dates, the verified-purchase flags | Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive, and the browser of the machine answers when the archive does not |
| The rating summary and the review count of the listing | Parazun Amazon Data API, `GET /product` |
| The competitors for the competitive section | Parazun Amazon Data API, `GET /product/related-asins` |
| The listing copy that the complaints point at | Parazun Amazon Data API, `GET /product` |

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| How do I mine the complaints | [references/complaint-mining.md](references/complaint-mining.md) | The grouping, the frequency reading, the priority order, the evidence rule |
| How do I read the sentiment | [references/sentiment-reading.md](references/sentiment-reading.md) | The rating sets, the theme grouping, the limits of a small sample |
| What the report holds and where each rule comes from | [references/review-analysis.md](references/review-analysis.md) | The output blocks, the rule table, the limits |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The reviews, the histogram, and the frequent words
python3 <skill>/scripts/review_scan.py B0XXXXXXXX --marketplace us --sort-by recent --pages 3

# The listing, its rating summary and its copy
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth
login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the
credential and never print it.
