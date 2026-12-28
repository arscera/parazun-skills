# The A9 model, the report blocks and the rule table

## Contents

- The A9 factor model and its weights
- The blocks of the report
- The keyword strategy blocks
- The technical and indexing blocks
- The timeline and the ROI
- The limitations
- What the field documentation changed
- Where each rule comes from

## The A9 factor model and its weights

| The factor family | The weight | The factors |
| --- | --- | --- |
| the relevance | 40 per cent | the title optimisation, the backend keywords, the category accuracy and the content relevance, each scored out of 10 |
| the performance | 35 per cent | the conversion rate, the click-through rate, the session duration and the cart add rate |
| the customer satisfaction | 20 per cent | the review score with its count, the return rate, the questions answered and the feedback quality |
| the authority | 5 per cent | the sales velocity, the inventory health and the account performance |

**THE WEIGHTS ARE THE UPSTREAM'S.** The report scores each factor out of 10
where the upstream says a score out of 10, and states a factor it could not
read as `not acquired` rather than as a zero.

## The blocks of the report

| The block | What it holds |
| --- | --- |
| the header | the ASIN, the current ranking for the primary keyword, the target and the timeline |
| the current search performance | the ranking assessment (the primary keywords with the page and the position, the search visibility score out of 100, the indexed keywords of the target count, the competitive position, the estimated monthly traffic) and the A9 factor analysis on the four families |
| the keyword strategy | the primary keyword table (the volume, the current rank, the competition, the difficulty out of 10 and the opportunity score out of 100), the title optimisation framework (the current title with its length, the optimised title, the key changes and the expected impact), the backend keyword allocation over 249 bytes (the category terms, the alternative spellings, the long-tail terms and the seasonal terms), the five bullets and the four description paragraphs |
| the technical SEO and the indexing | the category and the browse node optimisation, the indexing health report (the indexed, the partially indexed and the not indexed keywords, the crawlability of the title, the bullets and the backend, and the image ALT text, the A plus content and the brand store), the competitor gap, the long-tail, the voice search and the seasonal keywords |
| the performance and the conversion | the conversion rate against the category benchmark, the click-through rate, the image, the title test and the price position, and the engagement (the session duration, the review generation and the Q and A) |
| the competitive strategy | the competitor table (the primary keywords, the ranking strategy, the strengths, the vulnerabilities and the counter strategy) and the market positioning (the unique value proposition, the keyword differentiation and the authority building) |
| the implementation timeline | four phases: the foundation at weeks 1 to 2, the performance at weeks 3 to 4, the advanced optimisation at weeks 5 to 8, and the scaling at weeks 9 to 12 |
| the performance tracking and the ROI | the weekly tracking dashboard (the keyword rankings, the search visibility, the CTR and the conversion), the monthly review, and the ROI arithmetic |
| the advanced strategies and the next actions | the algorithm adaptation, the long-term strategy and the next actions |

## The keyword strategy blocks

**THE TITLE OPTIMISATION FRAMEWORK** names the current title with its
character count, the optimised title, the key changes and the expected impact.

**THE BACKEND KEYWORD ALLOCATION** splits 249 bytes across four groups:
the primary category terms, the alternative spellings, the long-tail
opportunities and the seasonal terms. The byte count of the allocation is the
limit the field of Amazon US carries (Seller Central, read 2026-12-28), and a
field over the limit is ignored by Amazon Search. A brand name is out, your
own brand included: the field prohibits your brand and the brand names of
other sellers.

**THE CONTENT PLAN** writes the five bullets (the primary keyword, the
secondary keyword, the long-tail, the search intent and the authority) and the
four description paragraphs (the brand story, the features, the benefits and
the trust signals).

## The technical and indexing blocks

**THE INDEXING HEALTH REPORT** counts the keywords as indexed, partially
indexed and not indexed, and reports the crawlability of the title, the bullets
and the backend, with the image ALT text, the A plus content and the brand
store as the technical factors.

**THE ADVANCED TECHNIQUES** name the competitor gap analysis, the long-tail
strategy (the niche opportunities, the voice search and the seasonal keywords)
and the market positioning.

## The timeline and the ROI

The four phases carry the tasks of the upstream: the foundation at weeks 1 and
2, the performance at weeks 3 and 4, the advanced optimisation at weeks 5 to 8
and the scaling at weeks 9 to 12.

The ROI arithmetic:

```text
Monthly Investment: the optimisation time plus the tools
Ranking Improvements: the position gains, then the traffic increase
Revenue Impact: the additional sales
ROI = (Revenue Increase - Investment) / Investment x 100 percent
```

## The limitations

The upstream states four limits: the ranking analysis is manual without
automated tracking, the competitive intelligence is manual research, the
performance optimisation is a manual factor assessment, and the keyword
research is limited to the basic tools.

## What the field documentation changed

"Keyword attributes explained" (Seller Central, US, read 2026-12-28) and "Use
search terms effectively" (Seller Central, US, read 2026-12-28) were read
against the rules of this skill, and the backend allocation changed:

- **The budget.** The default is 249 bytes and not 250, because the field of
  Amazon US has a length limit of 249 bytes and a field over the limit is
  ignored by Amazon Search.
- **The brands.** The field prohibits your own brand as well as the brand
  names of other sellers, so the competitor terms group is out and the four
  groups are the category terms, the alternative spellings, the long-tail
  terms and the seasonal terms.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The relevance is 40 per cent, the performance 35, the satisfaction 20 and the authority 5 | the skill, Rules | the upstream, line 101 | Relevance Factors (40% weight) |
| The report opens with the ASIN, the current ranking, the target and the timeline | the skill, Rules | the upstream, line 87 | Current Ranking |
| The backend allocation is 249 bytes over four groups | the skill, Rules | the collection, the field documentation of Seller Central, read 2026-12-28 | none |
| The content plan writes five bullets and four description paragraphs | the skill, Rules | the upstream, line 152 | Bullet Point Enhancement |
| The indexing health counts the indexed, the partial and the not indexed | the skill, Rules | the upstream, line 175 | Indexing Health Report |
| The timeline has four phases over twelve weeks | the skill, Rules | the upstream, line 251 | Phase 1: Foundation Optimization (Week 1-2) |
| The ROI is the revenue increase less the investment over the investment | the skill, Rules | the upstream, line 297 | ROI = ([Revenue Increase] - [Investment]) / [Investment] × 100% |
| The relevance comes first | the skill, Rules | the upstream, line 347 | Focus on relevance first |
| The A9 signals are the conversion, the click and the satisfaction | the skill, Rules | the upstream, line 349 | Monitor A9 signals |
| A field that was not read is not acquired | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The sponsored rows are the paid rows | the skill, Rules | the collection, the pre-fix copy of the skill, ruled 2026-12-23 | none |
