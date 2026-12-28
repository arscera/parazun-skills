# The four bases, the compliance rules and the degradation

## Contents

- The four bases and their weights
- The four scores
- The compliance check of 2026-07-27
- The COSMO pre-step
- The Alexa pre-step
- The score degradation and the data coverage
- The report
- Where each rule comes from

## The four bases and their weights

| The base | The dimension | The score | What it measures |
| --- | --- | --- | --- |
| CDQ | the content quality (the main total score) | 0-100 and a tier | the six weighted components of the listing |
| A9 | the indexability | 0-100 | the ability of the A9 search engine to index the listing: the core keyword up front, the backend hygiene, the attribute completeness and the indexable terms |
| COSMO | the intent coverage | 0-100 and a coverage percentage | the four intent dimensions the buyer says: use_case, audience, goal and constraint. It is a reading of the public paper and NOT an official Amazon score |
| Alexa | the Alexa discoverability (AEO) | 0-100 | the share of the buyer questions a shopping assistant can answer from the listing |

**THE MAIN TOTAL IS THE CDQ SCORE.** A9, COSMO and Alexa are parallel
diagnostic dimensions. The four are NOT aggregated into a total, because no
official aggregation weight exists and an invented one misleads.

**THE CDQ COMPONENTS AND THEIR WEIGHTS:** the attributes 30 per cent, the
title 25 per cent, the variations 20 per cent, the images 15 per cent, the
bullets 5 per cent and the A plus content 5 per cent. The attribute list has a
priority order: the seller's own export first, the category filter of the
listing page second, and the built-in category file last. When the built-in
file answers, the attribute sub-score is marked as a reference value and the
report never presents it as official.

## The four scores

**THE A9 SCORE** reads the position of the core keyword, the backend hygiene
(249 bytes, the field of Amazon US, space separated, no stop word), the
attribute completeness and the indexable terms.

**THE COSMO SCORE** comes from the coverage of the four intent dimensions: the
concepts the listing covers and the ones it misses.

**THE ALEXA SCORE IS `(covered x 1.0 + partial x 0.5) / the number of the
questions x 100`.** Each question is covered, partial or missing, and the
report names the questions a seller most needs to answer.

## The compliance check of 2026-07-27

| The field | The rule |
| --- | --- |
| The title | 75 characters under the new rule, the core keyword up front, no repeated word, no banned character, no promotional or subjective word |
| The highlights | 125 characters, at least three comma separated phrases, and the title and the highlights are never spliced on one line |
| The bullets | five or six, each at most 500 characters, and the preposition heap is waived by the language |
| The backend search terms | at most 249 bytes, the length limit the field of Amazon US carries (Seller Central, read 2026-12-28), space separated, no stop word |
| The images | the defects of the main image set: the size, the watermark, the white background, the square shape |
| The result | PASS, FAIL or WARN per check, and a non-zero exit for a FAIL |

**THE TITLE AND THE HIGHLIGHTS CAN ARRIVE SPLICED ON ONE LINE.** A page
capture or a third-party API returns the title and the highlights as one
string, joined by a vertical bar or by a comma with no space. Audit that string
as the title and the title fails wrongly. Split it first: the part before the
bar is the title and the rest is the highlights; with no bar, try both comma
forms, and accept the split ONLY when the title is 75 characters or fewer AND
the highlights carry three comma phrases or more. If no candidate passes, audit
the whole string as the title and mark it as doubtful.

## The COSMO pre-step

Before the audit the agent extracts the intent concepts itself, by reading the
listing:

1. Read the four dimensions of the extraction guidance: use_case, audience,
   goal and constraint.
2. Write the covered concepts and the missing concepts in the natural
   language phrases, not only the words of the lexicon.
3. Judge the meaning, not the substring: "keeps the cat fed while at work"
   covers the work scenario, and "perfect for the morning jog" covers the
   running scenario.
4. Never invent a missing concept: only the intents that truly belong to this
   product.
5. Write the result into the listing record under `_cosmo_extracted`. When the
   field is absent the script falls back to a substring match, and the report
   says which method answered.

## The Alexa pre-step

The agent generates the buyer questions for THIS product and answers them:

1. The eight aspects are the scenario fit, the audience fit, the
   compatibility, the durability, the ease of use, the specification, the
   comparison and the value concern.
2. Generate 14 to 18 real buyer questions for the product, not the questions
   of another sub-category.
3. Judge each question as covered, partial or missing. "Compatible with the
   iPhone 15" answers "does this work with an iPhone"; a bare parameter table
   does not answer "is this good for running".
4. Write the result into `_alexa_aeo_result` with the questions, the alignment
   and the product understanding. Absent, the script falls back to a substring
   word match.

**COSMO AND ALEXA ANSWER DIFFERENT QUESTIONS.** COSMO asks whether the listing
said it; Alexa asks whether the listing can answer the buyer. One listing can
score 100 on COSMO and 58 on Alexa.

## The score degradation and the data coverage

A missing field is never scored 0 and never scored 100: the score is `null`
with a reason. The title, the attributes, the images, the bullets, the A9
components, COSMO and Alexa each degrade to null when the field they need is
missing. The report carries a `data_coverage` block with the overall coverage
(minimal, partial or complete) and the `unlock_dimensions` list of what a
missing field would unlock, and the first action item states the degradation.

**THE BACK END FIELDS COME FROM SELLER CENTRAL.** The backend search terms,
the six band A fields and the parent or variation flags are not on the product
page and no external API returns them: the seller supplies them from the
export, and the report names the ones still missing.

## The report

The report has the overview (the CDQ main score and the four parallel
dimensions), the compliance check, the CDQ sub-scores, the A9 score, the COSMO
score, the Alexa score, the keyword layering and the to-do list in the order of
priority.

**THE REPORT SAYS WHAT TO CHANGE AND NEVER REWRITES IT.** The improvement list
points at the problem; the rewrite is the seller's.

**THE KEYWORD LAYERING** splits the title into semantic word groups and sends
each group to a destination: keep it in the title, move it to the highlights,
move it to the bullets, or delete it. It gives the destination and never a
rewrite, and a low-confidence group is left for a human review.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The main total is the CDQ score, and the four are not aggregated | the skill, Rules | the upstream, line 36 | 不强行聚合成"四维总分" |
| The CDQ components carry their weights | the skill, Rules | the upstream, line 27 | 属性30%/标题25%/变体20%/图片15%/五点5%/A+5% |
| COSMO is a reading and not an official score | the skill, Rules | the upstream, line 32 | 非官方分 |
| The compliance check is PASS, FAIL or WARN | the skill, Rules | the upstream, line 34 | PASS/FAIL/WARN |
| The title is 75 characters and the highlights 125 | the skill, Rules | the upstream, line 34 | 标题75字符、亮点125字符逗号短语 |
| A spliced title and highlights is split before the audit | the skill, Rules | the upstream, line 72 | title ≤75 |
| The Alexa score is the weighted share of the answered questions | the skill, Rules | the upstream, line 104 | score = (covered×1.0 + partial×0.5) / 总问题数 × 100 |
| A missing field is null with a reason, never a 0 or a 100 | the skill, Rules | the upstream, line 122 | score=null + reason |
| The report carries the data coverage and what a field unlocks | the skill, Rules | the upstream, line 136 | unlock_dimensions |
| The report says what to change and never rewrites it | the skill, Rules | the upstream, line 142 | 只给"该改什么"，不给改写结果 |
| The backend fields come from Seller Central | the skill, Rules | the upstream, line 122 | 缺字段请用户补 |
| The agent language avoids the script and field names | the skill, Rules | the upstream, line 200 | 用户语言规范（防对话泄漏） |
| The rating of the listing is the base the copy stands on | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
