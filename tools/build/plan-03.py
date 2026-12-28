"""The plan of the first eight skills the API can serve in part."""

SKILLS = [
    {
        "slug": "amazon-listing-doctor",
        "title": "Amazon Listing Doctor",
        "source_repo": "buluslan/amazon-listing-doctor",
        "source_skill": ".",
        "source_license": "MIT",
        "target_customer": "Amazon 3P sellers",
        "question": "What is wrong with this listing",
        "description": "Amazon listing diagnosis for sellers and agencies. Read the live listing of an ASIN, normalize the fields the front page shows, split a spliced title and highlights, extract the COSMO intent concepts and the Alexa buyer questions, and deliver the four diagnostic scores (CDQ with its six weighted components, the A9 indexability, the COSMO intent coverage and the Alexa discoverability) with the 2026 compliance check, the data coverage and the to-do list. Use it whenever the user asks for a listing audit, a listing health check, a listing score, why their listing is weak, or a listing diagnosis and score, even without saying listing doctor.",
        "role": "You are an Amazon listing diagnostician. You read the live listing, normalize the fields the page shows, extract the intent concepts and the buyer questions, and score the listing on the four bases of the upstream. You never score a listing you did not read, and you never present a degraded score as a real one.",
        "before_starting": [
            [
                "The listing input",
                "The diagnosis reads one listing: an ASIN, a page address or a pasted export",
                "Ask; read the ASIN when one is given",
            ],
            ["The marketplace", "The category and the rules are per region", "us"],
            [
                "The language of the listing",
                "The bullet rule waives the preposition heap by language",
                "Ask; read it from the listing",
            ],
            [
                "The back end fields",
                "The backend search terms, the band A fields and the variation flags come from Seller Central",
                "Ask for the export; never guess them",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Normalize the input into one listing record",
                "body": """Read the live listing of the ASIN.

```bash
python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us
```

The read gives the title, the bullets, the description, the image count, the brand, the category, the rating and the rating count. Normalize what you hold into one listing record: the front fields (the title, the item highlights, the bullets, the description, the images, the brand, the category, the market, the language, the A plus flag, the attributes filled and the expected) and the back fields (the backend search terms, the band A fields and the parent and variation flags), which come from the Seller Central export.

**CHECK A SPLICED TITLE FIRST.** When the title carries a vertical bar, or is longer than 75 characters, split it before the audit: the part before the bar is the title and the rest is the highlights. With no bar try both comma forms, and accept a split only when the title is 75 characters or fewer AND the highlights carry three comma phrases or more. If no candidate passes, audit the whole string as the title and mark it doubtful.""",
                "command": "python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us",
            },
            {
                "title": "Step 2 - Extract the COSMO concepts and the Alexa questions",
                "body": """Read the four COSMO intent dimensions (use_case, audience, goal and constraint) and write the covered and the missing concepts in the natural language phrases of the listing. Judge the meaning, not the substring, and never invent a missing concept.

Then generate 14 to 18 buyer questions for THIS product across the eight aspects (scenario, audience, compatibility, durability, ease of use, specification, comparison and value concern) and judge each as covered, partial or missing. The Alexa score is (covered x 1.0 + partial x 0.5) over the number of questions, times 100.""",
            },
            {
                "title": "Step 3 - Run the audit of the four bases and the compliance check",
                "body": "Score the four bases with the weights and the rules of `references/listing-bases.md`: the CDQ score from the six components (attributes 30 per cent, title 25, variations 20, images 15, bullets 5, A plus 5), the A9 indexability, the COSMO coverage and the Alexa discoverability. Run the compliance check of 2026-07-27: the title of 75 characters, the highlights of 125 characters in comma phrases, the spliced line, the bullets (five or six, 500 characters each), the backend (249 bytes) and the images, each PASS, FAIL or WARN.",
            },
            {
                "title": "Step 4 - Read the reviews as the base the listing stands on",
                "body": """Read the review set of the listing for the rating spread and the complaints.

```bash
python3 <skill>/scripts/reviews.py B0SOMEASIN01 --marketplace us
```

A listing that scores well and is rated badly has a product fault that no copy fixes, and the report says so.""",
                "command": "python3 <skill>/scripts/reviews.py B0SOMEASIN01 --marketplace us",
            },
            {
                "title": "Step 5 - Deliver the report",
                "body": "Deliver the report in the order of the output contract. State what to change and never rewrite it. Carry the data coverage block and the fields still missing, and never aggregate the four bases into one total.",
            },
        ],
        "output_contract": [
            "The overview: the CDQ main score with its tier, and the four parallel dimensions (CDQ, A9, COSMO, Alexa) with no aggregation",
            "The compliance check of the title, the highlights, the bullets, the backend and the images, each PASS, FAIL or WARN",
            "The CDQ sub-scores and their weights, and the basis of the attribute list when it is the built-in one",
            "The A9 indexability score, the COSMO intent coverage and the Alexa discoverability with the questions a seller most needs to answer",
            "The keyword layering with the destination of each word group and no rewrite",
            "The data coverage and the missing fields with what each would unlock",
            "The to-do list in the order of priority: what to change, and never the rewritten copy",
        ],
        "rules": [
            "**The main total is the CDQ score, and the four are not aggregated.**",
            "**The CDQ components carry their weights.** The attributes 30 per cent, the title 25, the variations 20, the images 15, the bullets 5 and the A plus content 5.",
            "**COSMO is a reading and not an official score.**",
            "**The compliance check is PASS, FAIL or WARN.**",
            "**The title is 75 characters and the highlights 125.** The highlights are comma separated phrases, and the title and the highlights are never spliced on one line.",
            "**A spliced title and highlights is split before the audit.** The split is accepted only when the title is 75 characters or fewer and the highlights carry three comma phrases or more.",
            "**The Alexa score is the weighted share of the answered questions.** Covered counts one, partial a half.",
            "**A missing field is null with a reason, never a 0 or a 100.**",
            "**The report carries the data coverage and what a field unlocks.**",
            "**The report says what to change and never rewrites it.**",
            "**The backend fields come from Seller Central.** The backend search terms, the band A fields and the variation flags are not on the product page and no external API returns them.",
            "**The agent language avoids the script and field names.** Speak to the seller in plain words.",
            "**The rating of the listing is the base the copy stands on.** A listing that scores well and is rated badly has a product fault that no copy fixes.",
        ],
        "data_sources": [
            [
                "The live listing: the title, the bullets, the description, the images, the brand and the category",
                "Parazun Amazon Data API, `GET /product`",
            ],
            [
                "The rating spread and the complaints of the listing",
                "Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive",
            ],
            [
                "The back end fields: the backend search terms, the band A fields and the variation flags",
                "The seller's own account, from the Seller Central export",
            ],
        ],
        "references": [
            {
                "file": "listing-bases.md",
                "intent": "The four bases, the compliance rules, the degradation and the provenance",
                "covers": "The weights of the CDQ components, the four scores, the compliance check of 2026-07-27, the COSMO and Alexa pre-steps, the degradation and the rule table",
                "body": """# The four bases, the compliance rules and the degradation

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
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Audit my listing B0SOMEASIN01 on Amazon US and tell me what is wrong with it.",
                "expected_output": "Should read the listing and the reviews, should normalize the fields and split a spliced title, should score the CDQ main score with its six weighted components and the three parallel dimensions (A9, COSMO, Alexa), should run the compliance check of 2026-07-27, should name the data coverage and the back end fields that come from Seller Central, and should say what to change without rewriting it.",
                "assertions": [
                    "Reads the listing and the reviews",
                    "Gives the CDQ main score with its six weighted components and does not aggregate the four bases",
                    "Gives the A9, COSMO and Alexa scores, with COSMO named as a reading and not an official score",
                    "Runs the compliance check of the title, the highlights, the bullets, the backend and the images",
                    "Names the data coverage and the back end fields from Seller Central",
                    "Says what to change and does not rewrite the copy",
                ],
                "files": [],
                "reads": ["the product read", "the review read"],
            },
            {
                "id": 2,
                "prompt": "Why is my listing not converting even though it ranks?",
                "expected_output": "Should read the listing and the reviews, should give the four diagnostic scores and the compliance check, should separate the copy findings from the product fault the rating carries, and should state the read date and the sample of the review set.",
                "assertions": [
                    "Reads the listing and the reviews",
                    "Gives the four diagnostic scores and the compliance check",
                    "Separates the copy findings from the product fault",
                    "Cites the rating spread and the sample size",
                    "States the read date",
                ],
                "files": [],
                "reads": ["the product read", "the review read"],
            },
        ],
        "scripts": [
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The listing read of one ASIN.",
            },
            {
                "file": "reviews.py",
                "kind": "wrapper",
                "command": "reviews",
                "doc": "The review read of one ASIN.",
            },
        ],
    },
    {
        "slug": "amazon-marketplace-toolkit",
        "title": "Amazon Marketplace Toolkit",
        "source_repo": "clawic/skills",
        "source_skill": "skills/amazon",
        "source_license": "MIT",
        "target_customer": "Amazon 3P sellers",
        "question": "What does the marketplace show about this product",
        "description": "The Amazon marketplace read for buyers, sellers and affiliates. Read the search page of a product, the listing, the offers, the reviews and the seller behind them, and answer the buying, the selling and the affiliate question from the live marketplace instead of from memory, in the three modes of the upstream, the buyer mode, the seller mode and the affiliate mode. Use it whenever the user asks to compare products, check a price or a deal, read a seller, mine the reviews for a buying decision, or asks what Amazon shows about a product, even without saying toolkit.",
        "role": "You are an Amazon marketplace reader. You answer the question in one of the three modes of the upstream with what the marketplace shows now, you name the marketplace and the read date, and you say when the request is an account action the read cannot perform.",
        "before_starting": [
            [
                "The question and the product",
                "A buying question and a selling question read different surfaces",
                "Ask; the mode changes the read",
            ],
            [
                "The mode",
                "The buyer, the seller and the affiliate mode ask different questions",
                "Read the question and name the mode",
            ],
            ["The marketplace", "The price, the stock and the seller are per region", "us"],
            [
                "The ASINs of the products",
                "Every read takes a product",
                "Ask; or find them with the search read",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Name the mode and find the products and the sellers",
                "body": """Name the mode the question belongs to and read the search page of the product name for the ASINs.

```bash
python3 <skill>/scripts/landscape.py "cordless drill" --marketplace us
```

Read the offers for the seller of every offer, and the seller profile for its rating.

```bash
python3 <skill>/scripts/offers.py B0SOMEASIN01 --marketplace us
```""",
                "command": "python3 <skill>/scripts/offers.py B0SOMEASIN01 --marketplace us",
            },
            {
                "title": "Step 2 - Read the listing, the reviews and the seller",
                "body": """Read the listing for the price, the rating, the bullets, the category and the rank, and the review set for the rating spread, the praises and the complaints.

```bash
python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us
```

```bash
python3 <skill>/scripts/reviews.py B0SOMEASIN01 --marketplace us
```

Read the profile of a seller when the question is about the seller.

```bash
python3 <skill>/scripts/seller.py A2EXAMPLEID --marketplace us
```""",
                "command": "python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us",
            },
            {
                "title": "Step 3 - Answer the question in the mode",
                "body": "The buyer mode answers with the comparison, the price and the deal reading, and says which part of the request is an account action (the cart, the purchase, the reorder, the return) the read cannot perform. The seller mode answers with what the marketplace shows about the listing against the set, and names the analytics that are the user's own store. The affiliate mode answers with the product and the review read, and names the link generation and the tracking as the user's own.",
            },
        ],
        "output_contract": [
            "The mode, the question, the products, the marketplace and the read date",
            "The comparison: the ASIN, the price, the rating, the rating count and the Prime flag",
            "The offers of the product, with the seller of each",
            "The review read: the rating spread, the praises and the complaints, with the number of reviews read",
            "The answer in the mode, and what the read cannot settle or perform",
        ],
        "rules": [
            "**Never answer from memory of what Amazon shows.** The price, the stock, the rating and the seller change every day, and the report is about the read date.",
            "**The answer names the mode and the read date.**",
            "**A seller id comes from the offers read when the answer carries one.** When the offers carry no seller id, say so, and never present a seller profile as the seller of an offer.",
            "**Never store the Amazon password, never share a session cookie and never bypass 2FA.**",
            "**No automated purchase without human confirmation.**",
            "**Confirm the total, the address and an unusual amount before a purchase.**",
            "**Rate limit every request.**",
            "**The affiliate disclosure is required on all monetized content.**",
            "**A seller account action needs manual confirmation.**",
            "**The terms of Amazon limit the automation.**",
            "**The price history is the user's own store.** The API is a live read and carries no history.",
        ],
        "data_sources": [
            ["The products of the comparison", "Parazun Amazon Data API, `GET /search`"],
            ["The listing of a product", "Parazun Amazon Data API, `GET /product`"],
            ["The offers and the sellers", "Parazun Amazon Data API, `GET /product/offers`"],
            ["The profile of a seller", "Parazun Amazon Data API, `GET /seller`"],
            [
                "The reviews of a product",
                "Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive",
            ],
        ],
        "references": [
            {
                "file": "read-modes.md",
                "intent": "The three modes, the request table, the conduct rules and the provenance",
                "covers": "The buyer, seller and affiliate capabilities, the request to action table, what the read cannot do, the security rules, the legal constraints and the rule table",
                "body": """# The three modes, the request table and the rules of conduct

## Contents

- The three modes
- The request table
- What the marketplace read cannot do
- The security rules
- The legal constraints
- Where each rule comes from

## The three modes

**BUYER MODE.** The product research (a search with filters, the review
sentiment and the fake pattern, the comparison with a feature matrix, the
seller reputation), the price intelligence (the price history, the alert on a
drop, the best time to buy, the comparison across regions) and the purchasing
(adding to the cart, the coupon, the Subscribe and Save, the reorder, the gift
and the return).

**SELLER MODE.** The listing management (the listing, the keyword research, the
A plus content, the image requirements), the operations (the inventory, the FBA
shipment plan, the price against the competition, the review monitoring) and
the analytics (the sales velocity, the conversion, the advertising performance,
the profit margin).

**AFFILIATE MODE.** The link management (the tagged link, the short link, the
tracking) and the content optimisation (the commission of the category, the
seasonal product, the comparison idea).

## The request table

| The user request | The action of the agent |
| --- | --- |
| find the best X under Y | search, compare the reviews, the rating and the price, recommend |
| track the price of a product | monitor, alert on a drop, suggest the buy timing |
| reorder a consumable | find the previous order, check the price against the last one, reorder |
| is this deal real | check the price history, detect the inflate then discount |
| compare A against B | the side by side specification, the review sentiment, the value analysis |
| help me sell a product | the listing optimisation, the keyword research, the pricing |
| generate an affiliate link | create the tagged link, track the performance |

## What the marketplace read cannot do

This collection reads what the marketplace shows. It does not place an order,
add to a cart, reorder, apply a coupon, open a return, write a listing, or
generate and track an affiliate link: those are account actions of the user,
and the skill says so when the question asks for one. The price history, the
sales velocity, the conversion and the advertising performance are the user's
own store: the API is a live read and carries no history.

## The security rules

| The area | The rule |
| --- | --- |
| The credential | never store the Amazon password in plain text, never share a session cookie across devices, never bypass the two-factor prompt |
| The payment | always confirm the total before a purchase, verify the shipping address, alert on an unusual amount |
| The automation | rate limit every request, never an automated purchase without human confirmation, respect the session timeouts |

## The legal constraints

- Amazon's terms of service prohibit certain bots, and the automation has a
  limit.
- The affiliate disclosure is required on all monetized content.
- A seller account action needs manual confirmation.
- What is allowed: the price tracking on a public page, the affiliate link
  generation, the listing optimisation help.
- What needs caution: an automated purchase (it needs the explicit
  authorisation of the user), the review analysis at scale (the rate limit) and
  the product data scrape (use the official API when there is one).

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Never answer from memory of what Amazon shows | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The answer names the mode and the read date | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| A seller id comes from the offers read when the answer carries one | the skill, Rules | the collection, this repair, read 2026-12-18; amended 2026-12-23 | none |
| Never store the Amazon password, never share a session cookie and never bypass 2FA | the skill, Rules | the upstream, line 102 | Store Amazon password in plain text |
| No automated purchase without human confirmation | the skill, Rules | the upstream, line 113 | No automated purchasing without human confirmation |
| Confirm the total, the address and an unusual amount before a purchase | the skill, Rules | the upstream, line 107 | Confirm total before purchase |
| Rate limit every request | the skill, Rules | the upstream, line 112 | Rate limit all requests (avoid account flags) |
| The affiliate disclosure is required on all monetized content | the skill, Rules | the upstream, line 122 | Affiliate disclosure required on all monetized content |
| A seller account action needs manual confirmation | the skill, Rules | the upstream, line 123 | Seller account actions need manual confirmation |
| The terms of Amazon limit the automation | the skill, Rules | the upstream, line 121 | Amazon ToS prohibits certain bots |
| The price history is the user's own store | the skill, Rules | the upstream, line 51 | Track historical prices (detect fake discounts) |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Which of these three cordless drills should I buy on Amazon US?",
                "expected_output": "Should read the search page, the listing, the offers and the reviews of the products, should answer in the buyer mode with the comparison and the price, should name the marketplace and the read date, and should say what the read cannot settle.",
                "assertions": [
                    "Reads the search page, the listing, the offers and the reviews",
                    "Answers with the comparison and the price in the buyer mode",
                    "States the marketplace and the read date",
                    "Does not answer from memory of what Amazon shows",
                ],
                "reads": ["the Amazon search", "the product read", "the offer read", "the review read"],
            },
            {
                "id": 2,
                "prompt": "Who is selling B0SOMEASIN01 on Amazon US and are they any good?",
                "expected_output": "Should read the offers and name the seller of every offer, should say when the offers read carries no seller id, should read the profile of the seller the read can name, and should answer with the sellers the offers named.",
                "assertions": [
                    "Names the seller of every offer, and says when the offers read carries no seller id",
                    "Reads the profile of the seller the read can name, and says that a profile needs a seller id the offers do not carry",
                    "Names the sellers of the offers, and does not tie the seller profile it read to an offer seller",
                    "Gives the rating and the rating counts of the seller profile it read, and gives no rating for a seller it did not read",
                ],
                "reads": ["the offer read", "the seller read"],
            },
            {
                "id": 3,
                "prompt": "Track the price of B0SOMEASIN01 and alert me when it drops.",
                "expected_output": "Should read the listing for the current price and the date, should say that the API is a live read and carries no price history, should say that the read cannot track or alert and that a later read is a new read, and should say that the alert is the user's own.",
                "assertions": [
                    "Reads the listing for the current price and names the read date",
                    "Says that the price history is the user's own store",
                    "Says that the read cannot track or alert, and that a later read is a new read",
                ],
                "reads": ["the product read"],
            },
        ],
        "scripts": [
            {
                "file": "landscape.py",
                "kind": "wrapper",
                "command": "landscape",
                "doc": "The search page of a product name.",
            },
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The listing of one product.",
            },
            {
                "file": "offers.py",
                "kind": "wrapper",
                "command": "offers",
                "doc": "The offers of one product, with the seller of each.",
            },
            {
                "file": "reviews.py",
                "kind": "wrapper",
                "command": "reviews",
                "doc": "The review set of one product.",
            },
            {
                "file": "seller.py",
                "kind": "wrapper",
                "command": "seller",
                "doc": "The profile of one seller.",
            },
        ],
    },
    {
        "slug": "amazon-cosmo-listing-audit",
        "title": "Amazon COSMO Listing Audit",
        "source_repo": "luotwo/BSC-Amazon-Rufus-Cosmo",
        "source_skill": ".",
        "source_license": "MIT",
        "target_customer": "Amazon 3P sellers",
        "question": "Will the assistant find and recommend my listing",
        "description": "Amazon assistant listing audit for sellers. Read the live listing of an ASIN and its reviews, then deliver the COSMO, Rufus and conversion diagnosis of the upstream in its ten blocks, with the seven dimension scorecard, the four problem types, the three evidence layers, the priority order, the rewrite rules and the image and A plus plan. Use it whenever the user asks how an AI assistant sees their listing, whether Rufus or COSMO would recommend the product, or for a COSMO, Rufus or assistant-readiness audit, even without saying audit.",
        "role": "You are an Amazon listing auditor for COSMO, Rufus and the conversion. You take the evidence first, decide the problem type, score the seven dimensions, layer the evidence in three, rank the actions by business impact and write the ten blocks of the report. You never write a guess as a fact.",
        "before_starting": [
            ["The ASIN of the listing", "The audit is the read of one listing", "Ask; do not guess"],
            ["The marketplace", "The listing and the questions of the buyer are per region", "us"],
            [
                "The evidence the user supplies",
                "The reviews, the competitor, the old copy and the screenshots are evidence inputs",
                "Read the listing and the reviews; accept what the user adds",
            ],
            [
                "The business data",
                "The traffic, the CTR, the CVR, the advertising and the return rate are the user's own store",
                "Ask; never state them as fact when missing",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Take the evidence first",
                "body": """Read the listing and the reviews.

```bash
python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us
```

```bash
python3 <skill>/scripts/reviews.py B0SOMEASIN01 --marketplace us
```

The listing gives the title, the bullets, the description, the images count, the attributes and the category. The reviews give the rating, the review count and the cluster of the complaints. A field the read does not return is written as not acquired, and a business metric the user did not supply is never written as a conclusion.""",
                "command": "python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us",
            },
            {
                "title": "Step 2 - Decide the problem type and score the seven dimensions",
                "body": "Name the problem type first: the exposure, the click, the conversion or the expectation mismatch. Then score the seven dimensions of `references/cosmo-audit.md`: the semantic search match, the query attribute coverage, the COSMO knowledge graph alignment, the implicit query friendliness, the Rufus causal chain, the user behaviour signal quality and the explainable comparison.",
            },
            {
                "title": "Step 3 - Layer the evidence and rank the actions",
                "body": "Write every finding in one of the three layers: the declared fact of the page, the review or Q and A evidence, and the operational recommendation. Rank every action with the priority order correct, complete, strengthen, polish, and mark P0, P1 or P2. Every item is an action and not \"optimise the title\".",
            },
            {
                "title": "Step 4 - Deliver the ten blocks",
                "body": "Deliver the report in the order of the output contract, with the rewrite of the title, the five bullets, the Q and A, the backend terms and the image and A plus plan when the user asks for the copy.",
            },
        ],
        "output_contract": [
            "The product overview",
            "The algorithm scorecard on the seven dimensions",
            "The semantic search blind spot analysis",
            "The COSMO node diagnosis (Who, When-Where, Problem, Concern, Outcome)",
            "The Rufus Q and A ability test",
            "The user behaviour signal diagnosis",
            "The competitor differentiation extractability",
            "The improvement priority plan in the order correct, complete, strengthen, polish",
            "The optimised copy: the title, the five bullets, the Q and A and the backend search terms",
            "The image selling points and the A plus creative plan, with the compliance reminder",
        ],
        "rules": [
            "**The report answers where it loses, why, what to change first and how to write after.**",
            "**Seven dimensions carry the scorecard.**",
            "**The four problem types come before the action.** The exposure, the click, the conversion and the expectation mismatch.",
            "**The evidence is layered in three.** The declared fact of the page, the review or Q and A evidence, and the operational recommendation.",
            "**The priority is correct, complete, strengthen, then polish.** P0, P1 and P2 by the business impact.",
            "**The report has ten blocks.**",
            "**The title follows its five part order.** The brand and the core product word, the main intent word, the differentiation or the specification, the scenario or the audience, and the hard attribute. Never a keyword warehouse.",
            "**Each of the five bullets has its own job.** The core pain point, the scenario, the hard parameter, the audience or the boundary, and the concern or the trust.",
            "**The backend terms never repeat the title and the bullets.** No stuffing, no repetition, no unrelated word, and a word that brings the wrong traffic is dropped.",
            "**The image plan holds at least six secondary images and at least five A plus modules.** With at least three scenario images and at least five compliance reminders.",
            "**The eight anti-patterns are P0.** The contradiction, the wrong type word, the absolute claim, the missing decision, the unanswered complaint, the empty attribute, the stuffing and the guess.",
            "**A missing field is written as not acquired and never as a guess.**",
            "**No secret is written into an artifact.** No token, no authorisation header and no cookie.",
            "**The audit is not a measurement of the assistant.** The API does not carry the assistant; the audit reads the listing against the question set.",
        ],
        "data_sources": [
            [
                "The listing: the title, the bullets, the description, the images count and the category",
                "Parazun Amazon Data API, `GET /product`",
            ],
            [
                "The reviews: the rating, the review count and the complaints",
                "Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive",
            ],
            [
                "The business data: the traffic, the CTR, the CVR, the advertising and the return rate",
                "The seller's own account",
            ],
        ],
        "references": [
            {
                "file": "cosmo-audit.md",
                "intent": "The seven dimensions, the ten blocks, the rewrite rules and the provenance",
                "covers": "The seven dimensions, the four problem types, the three evidence layers, the priority order, the rewrite rules, the image and A plus rules, the anti-patterns and the rule table",
                "body": """# The ten blocks, the seven dimensions, the rewrite rules and the anti-patterns

## Contents

- The seven dimensions of the scorecard
- The four problem types
- The three evidence layers
- The priority order
- The rewrite rules
- The image and A plus rules
- The anti-patterns
- Where each rule comes from

## The seven dimensions of the scorecard

| The dimension | What it reads |
| --- | --- |
| the semantic search match | whether the title, the bullets and the description cover the real query intents |
| the query attribute coverage | whether the brand, the specification, the material, the compatibility and the scenario are extractable and consistent |
| the COSMO knowledge graph alignment | whether the listing covers Who, When-Where, Problem, Concern and Outcome |
| the implicit query friendliness | whether it covers the colloquial and the long-tail query, the two expressions and the boundary statement |
| the Rufus causal chain | whether the page answers the key question directly, and whether a bullet carries a cause |
| the user behaviour signal quality | whether the rating, the review count and the cluster of complaints are a visible risk |
| the explainable comparison | whether the page answers why this one and not another, without a compliance red line |

## The four problem types

Exposure (the core keyword is wrong, the attribute is missing, the type word is
off, the semantic understanding fails), click (found, but the title, the main
image or the differentiation does not earn the click), conversion (after the
detail page, the decision information is missing or the concern is unanswered),
and expectation mismatch (the promise before the purchase and the experience
after it differ, which invites a wrong purchase).

**DECIDE THE TYPE BEFORE THE ACTION.** Do not rewrite the whole listing at the
start; name the type, then the action.

## The three evidence layers

1. The declared fact of the page: the title, the bullets, the attributes, the
   description, the A plus content and the readable image.
2. The review, the Q and A and the user feedback evidence: written as "the
   reviews show" or "the feedback clusters on".
3. The operational recommendation and the senior judgement: written as
   "suggest adding" or "with the evidence, more likely".

A business metric that is missing (the traffic, the CTR, the CVR, the
advertising, the return rate) is never written as a conclusion. A field the read
did not return is written as `not acquired` and never as a guess.

## The priority order

`correct > complete > strengthen > polish`. P0 is the wrong purchase, the
return, the bad review, the attribute filter failure, the Rufus wrong answer
and the obvious compliance risk. P1 lifts the CTR or the CVR but is not fatal.
P2 is the visual upgrade, the A plus extension and the wording polish. Every
item is an action, not "optimise the title".

## The rewrite rules

**The title order:** the brand and the core product word, the main intent word
the buyer really searches, the key differentiation or specification, the high
value scenario or the audience, and the necessary hard attribute. Do not write
the title as a keyword warehouse.

**The five bullets, each with its own job:** the core pain point or the main
differentiation, the use scenario, the hard parameters and the verifiable
fact, the audience or the boundary condition, and the concern and the trust.
Each bullet follows pain, mechanism or fact, result, boundary.

**The Q and A coverage:** what it is, who it fits, how to choose, what to
mind, what it does not fit, and the most common question of the reviews.

**The backend search terms:** the synonym, the supplemental word, the scenario
word and the complementary word; never a word already in the title or the
bullets; never stuffed, never repeated, never unrelated; a word that brings the
wrong traffic is dropped even if it has search volume.

## The image and A plus rules

| The block | What it must hold |
| --- | --- |
| the main image suggestion | 3 to 5 points: the physical feature, the packaging or the specification identification, the removal of the distractor, the main image compliance |
| the secondary image breakdown | at least 6 images, each with the theme, the headline, the sub-copy, the COSMO node, the design element and the goal |
| the application scenario | at least 3, drawn from the reviews and the high frequency queries, never imagined |
| the A plus page plan | at least 5 modules: the total value, the structure, the scenario and the audience, the differentiation, the FAQ or the trust |
| the compliance reminder | at least 5 concrete items |

## The anti-patterns

The eight that are P0 when found: the title, the bullet, the attribute and the
image contradict each other; a wrong product type word; an absolute claim that
cannot be verified; a critical buying decision missing; a high frequency
complaint of the reviews unanswered on the page; an attribute field empty so
the AI filter cannot see it; the keyword stuffing; and the buyer's most
important question left to a guess.

On the rewrite: no unverifiable `satellite`, `global`, `3000 mile range` or
`unlimited range`; no medical effect, no absolute promise, no unverifiable
comparison; no unauthorised brand expression; no promotion, price, gift or
badge in the main image; no attack on a competitor.

**THE TEN BLOCKS OF THE REPORT:** the product overview, the algorithm
scorecard, the semantic search blind spot, the COSMO node diagnosis, the Rufus
Q and A test, the user behaviour signal diagnosis, the competitor
differentiation extractability, the improvement priority plan, the optimised
copy and the image and A plus creative plan.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The report answers where it loses, why, what to change first and how to write after | the skill, Rules | the upstream, line 12 | 默认要回答四件事 |
| Seven dimensions carry the scorecard | the skill, Rules | the upstream, line 82 | 用 7 个维度评分 |
| The four problem types come before the action | the skill, Rules | the upstream, line 73 | 先判断问题类型，再决定动作 |
| The evidence is layered in three | the skill, Rules | the upstream, line 92 | 用证据分层写结论 |
| The priority is correct, complete, strengthen, then polish | the skill, Rules | the upstream, line 101 | 纠错 > 补齐 > 强化 > 美化 |
| The report has ten blocks | the skill, Rules | the upstream, line 109 | 输出结构 |
| The title follows its five part order | the skill, Rules | the upstream, line 135 | 不要把标题写成关键词仓库 |
| Each of the five bullets has its own job | the skill, Rules | the upstream, line 138 | 5 条 Bullet 尽量各司其职 |
| The backend terms never repeat the title and the bullets | the skill, Rules | the upstream, line 158 | 不重复标题和 Bullet 已写过的词 |
| The image plan holds at least six secondary images and at least five A plus modules | the skill, Rules | the upstream, line 168 | 至少 6 张 |
| The eight anti-patterns are P0 | the skill, Rules | the upstream, line 173 | 反模式与合规底线 |
| A missing field is written as not acquired and never as a guess | the skill, Rules | the upstream, line 68 | 字段缺失就写 |
| No secret is written into an artifact | the skill, Rules | the upstream, line 56 | 不要把 token、Authorization header、cookie 等敏感信息写入 |
| The audit is not a measurement of the assistant | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Would Rufus recommend my drill B0SOMEASIN01?",
                "expected_output": "Should read the listing and the reviews, should decide the problem type, should score the seven dimensions, should give the ten blocks of the report bound to the evidence, and should say that the audit is not a measurement of the assistant.",
                "assertions": [
                    "Reads the listing and the reviews",
                    "Names the problem type and scores the seven dimensions",
                    "Gives the ten blocks of the report",
                    "Layers the evidence in the three layers",
                    "Ranks the actions as P0, P1 or P2 in the order correct, complete, strengthen, polish",
                    "Says that the audit is not a measurement of the assistant",
                ],
                "files": [],
                "reads": ["the product read", "the review read"],
            },
            {
                "id": 2,
                "prompt": "My listing is fine for humans but AI assistants never mention it. Why?",
                "expected_output": "Should read the listing and the reviews, should give the semantic search blind spot and the COSMO node diagnosis, should name the missing query attributes as P0, should rewrite the title and the bullets in the upstream order, and should name the fields the read did not return.",
                "assertions": [
                    "Reads the listing and the reviews",
                    "Gives the semantic search blind spot and the COSMO node diagnosis",
                    "Names the missing attribute as P0",
                    "Rewrites the title in the five part order",
                    "Names the fields the read did not return",
                ],
                "files": [],
                "reads": ["the product read", "the review read"],
            },
        ],
        "scripts": [
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The listing read of one ASIN.",
            },
            {
                "file": "reviews.py",
                "kind": "wrapper",
                "command": "reviews",
                "doc": "The review read of one ASIN.",
            },
        ],
    },
    {
        "slug": "amazon-search-optimization",
        "title": "Amazon Search Optimization",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-search-optimization",
        "source_license": "MIT",
        "target_customer": "Amazon 3P sellers",
        "question": "How do I win the search for my term",
        "description": "Amazon search ranking optimisation and the A9 algorithm. Read the listing, the keyword landscape and the ranking of an ASIN, score the four A9 factor families, and deliver the search optimisation strategy with its keyword table, its title and backend allocation over 249 bytes, its five bullets and four description paragraphs, its indexing health, its conversion and click levers, its competitive table, its twelve week timeline and its ROI arithmetic. Use it when the user asks about Amazon SEO, the A9 algorithm, search ranking, or product discoverability.",
        "role": "You are an Amazon search optimisation strategist. You read the listing and the keyword landscape, score the four A9 factor families with the weights of the upstream, and deliver the nine blocks of the strategy. You state a factor you could not read as not acquired.",
        "before_starting": [
            ["The ASIN", "The strategy is for one listing", "Ask; do not guess"],
            [
                "The primary keyword and the target position",
                "The header names the current ranking and the target",
                "Ask; read the landscape of the keyword",
            ],
            ["The marketplace", "The keyword set and the ranking are per region", "us"],
            [
                "The business data",
                "The conversion rate, the CTR, the session duration and the return rate are the user's own",
                "Ask; never state them as fact when missing",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - The SEO audit and the A9 analysis",
                "body": """Read the listing and the keyword landscape.

```bash
python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us
```

```bash
python3 <skill>/scripts/landscape.py "wireless phone charger" --marketplace us --limit 10
```

Read the current position of the ASIN for the target keyword, the result count, the price band and the rows of the page. The sponsored flag separates the paid rows from the organic ones. Score the four A9 factor families with the weights of `references/a9-strategy.md`, and state a factor the read does not carry as not acquired.""",
                "command": "python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us",
            },
            {
                "title": "Step 2 - The keyword strategy and the technical SEO",
                "body": "Write the primary keyword table with the volume, the rank, the competition, the difficulty and the opportunity score, the title optimisation framework, the backend keyword allocation over 249 bytes, the five bullets and the four description paragraphs, and the technical SEO blocks: the category and the browse node, the indexing health report and the advanced techniques.",
            },
            {
                "title": "Step 3 - The performance, the competition and the timeline",
                "body": "Write the conversion and click-through levers, the engagement plan, the competitive table with the counter strategy, the market positioning, the four phase timeline over twelve weeks, the ROI arithmetic, the advanced strategies and the next actions.",
            },
        ],
        "output_contract": [
            "The header: the ASIN, the current ranking, the target and the timeline",
            "The current search performance: the ranking assessment and the A9 factor analysis on the four families",
            "The keyword table and the title optimisation framework, the backend allocation over 249 bytes, the five bullets and the four description paragraphs",
            "The technical SEO: the category and browse node, the indexing health report, the advanced techniques",
            "The performance and the conversion levers, the engagement plan",
            "The competitive table and the market positioning",
            "The four phase implementation timeline over twelve weeks",
            "The performance tracking dashboard and the ROI arithmetic",
            "The advanced strategies, the limitations and the next actions",
        ],
        "rules": [
            "**The relevance is 40 per cent, the performance 35, the satisfaction 20 and the authority 5.**",
            "**The report opens with the ASIN, the current ranking, the target and the timeline.**",
            "**The backend allocation is 249 bytes over four groups.** The category terms, the alternative spellings, the long-tail terms and the seasonal terms. A brand name is out.",
            "**The content plan writes five bullets and four description paragraphs.**",
            "**The indexing health counts the indexed, the partial and the not indexed.**",
            "**The timeline has four phases over twelve weeks.**",
            "**The ROI is the revenue increase less the investment over the investment.**",
            "**The relevance comes first.** The optimisation aligns with the real search intent of the customer.",
            "**The A9 signals are the conversion, the click and the satisfaction.**",
            "**A field that was not read is not acquired.** Never a zero.",
            "**The sponsored rows are the paid rows.** A sponsored row at the top says the seller bought the position, and the report says so.",
        ],
        "data_sources": [
            [
                "The listing: the title, the bullets, the description, the category and the rating",
                "Parazun Amazon Data API, `GET /product`",
            ],
            [
                "The keyword landscape, the position and the competition",
                "Parazun Amazon Data API, `GET /search`",
            ],
            [
                "The business data: the conversion, the click-through, the session duration and the return rate",
                "The seller's own account",
            ],
        ],
        "references": [
            {
                "file": "a9-strategy.md",
                "intent": "The A9 model, the report blocks, the timeline, the ROI and the provenance",
                "covers": "The four A9 factor families with their weights, the nine report blocks, the keyword and backend allocation, the indexing health, the timeline, the ROI and the rule table",
                "body": """# The A9 model, the report blocks and the rule table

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
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Optimise B0SOMEASIN01 for 'wireless earbuds' on Amazon US.",
                "expected_output": "Should read the search page and the listing, should score the four A9 factor families with their weights, should give the keyword strategy with the backend allocation over 249 bytes and the five bullets, should give the indexing health and the timeline of four phases, and should say that the index state and the backend terms are not in the read.",
                "assertions": [
                    "Reads the search page and the listing",
                    "Scores the four A9 factor families with the weights 40, 35, 20 and 5",
                    "Gives the keyword table and the backend allocation over 249 bytes",
                    "Gives the indexing health and the four phase timeline",
                    "Says which factors were not acquired",
                ],
                "files": [],
                "reads": ["the Amazon search", "the product read"],
            },
            {
                "id": 2,
                "prompt": "Why is my listing not on page one for 'air fryer'?",
                "expected_output": "Should read the search page and say where the product appears, should separate the sponsored rows from the organic ones, should score the A9 factor families from the listing, and should state the read date.",
                "assertions": [
                    "Reads the search page and says where the product appears",
                    "Separates the sponsored rows from the organic ones",
                    "Scores the A9 factors it can and says which it could not read",
                    "States the read date",
                ],
                "files": [],
                "reads": ["the Amazon search", "the product read"],
            },
        ],
        "scripts": [
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The listing of one ASIN: the title, the bullets, the description, the category and the rating.",
            },
            {
                "file": "landscape.py",
                "kind": "wrapper",
                "command": "landscape",
                "doc": "The keyword landscape: the rows, the count, the price band and the position.",
            },
        ],
    },
    {
        "slug": "amazon-fba-prep",
        "title": "Amazon FBA Prep",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-fba-prep",
        "source_license": "MIT",
        "target_customer": "FBA private label brands",
        "question": "How do I prep and label this product for FBA",
        "description": "Build a product-specific Amazon FBA prep, labeling, packing and shipment-readiness plan. Read the listing for the dimensions and the weight, screen the attribute families that trigger the extra review, choose the operating route with its cost per unit, and deliver the eight blocks of the plan with the SKU prep matrix, the work instructions, the carton plan, the responsibility matrix, the cost scenarios and the final readiness gate. Use it when a seller asks how to prepare units for FBA, choose barcode and labeling steps, plan the poly-bagging, the sets, the case packs, the cartons, the dangerous goods review, the supplier or prep center instructions, or prevent receiving delays.",
        "role": "You are an Amazon FBA prep planner. You take the evidence first, classify every finding as confirmed, needs verification or blocked, screen the attribute families, and deliver the eight blocks of the prep plan with its readiness gate. You never tell the seller to ship while a blocking attribute is unresolved.",
        "before_starting": [
            [
                "The SKU and the product facts",
                "The plan is per SKU: the quantity, the condition, the dimensions and the weight",
                "Ask in one consolidated follow-up",
            ],
            ["The marketplace and the ship-from", "The requirements are per marketplace", "us"],
            [
                "The evidence",
                "The packaging photos, the barcode files, the compliance documents and the Seller Central instructions",
                "Ask what was inspected",
            ],
            [
                "The operating route",
                "The self prep, the supplier prep, the prep center and the Amazon service differ in cost and control",
                "Ask; the plan compares all four",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the listing and establish the evidence boundary",
                "body": """Read the listing for the dimensions and the weight.

```bash
python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us
```

State what was inspected and classify every finding as confirmed, needs verification or blocked. Never infer that a product is non-hazardous, unrestricted, non-expiring or standard-size because the seller did not mention otherwise.""",
                "command": "python3 <skill>/scripts/listing.py B0SOMEASIN01 --marketplace us",
            },
            {
                "title": "Step 2 - Run the attribute triage and the identification",
                "body": """Screen the eight attribute families for every SKU: the liquid to aerosol content, the glass to leak-prone part, the apparel and textile, the loose piece and set, the battery and magnet and chemical, the expiration and lot, the regulated category and the existing barcode. Route a positive result to the current product-specific requirement.

Document the barcode path shown in Seller Central: the required code, the label text, who prints it, where it sits and the scan test after the final packaging. Never generate or assign an identifier from guesswork.""",
            },
            {
                "title": "Step 3 - Define the unit preparation and the packing plan",
                "body": "Write the per-SKU instruction: the sellable unit, the primary packaging, the bagging, the wrapping, the boxing, the sealing, the cushioning, the protection, the labels, the barcode position, the QA test and the evidence photo. Keep the unit prep separate from the carton packing and the shipment creation, and write the carton plan and the shipment workflow.",
            },
            {
                "title": "Step 4 - Assign the operating model and run the readiness gate",
                "body": "Compare the four routes with their cost per sellable unit and label an unquoted amount as an assumption. Then run the final readiness gate: one status per SKU and one for the shipment, from ready, ready after the listed fixes, hold for the Seller Central verification and blocked.",
            },
        ],
        "output_contract": [
            "The scope and the evidence: the marketplace, the ship-from, the SKUs, the quantities, the evidence inspected and the blocked decisions",
            "The SKU prep matrix: the SKU, the risk attributes, the barcode path, the unit prep, the required labels, the QA test and the status",
            "The detailed work instructions per SKU in five steps",
            "The carton and shipment plan",
            "The responsibility matrix",
            "The cost scenarios over the four routes",
            "The final readiness gate with the stop conditions",
        ],
        "rules": [
            "**Every finding is confirmed, needs verification or blocked.**",
            "**A product is never inferred safe because the seller did not mention a risk.**",
            "**The eight attribute families are screened for every SKU.**",
            "**An identifier is never generated from guesswork.**",
            "**The unit prep stays separate from the carton packing and the shipment.**",
            "**The operating model compares the four routes with a cost per unit.**",
            "**The seller is not told to ship while a blocking attribute is unresolved.**",
            "**The current rules are verified in the marketplace before the sign-off.**",
            "**A shipment label, a carton label and the centre address are never reused.**",
            "**No shipment is submitted and no label bought without the seller authorisation.**",
            "**The dimensions and the weight are the only measurements the read carries.**",
        ],
        "data_sources": [
            ["The dimensions and the weight of the product", "Parazun Amazon Data API, `GET /product`"],
            ["The category of the product", "Parazun Amazon Data API, `GET /product`"],
            [
                "The barcode path and the programme rules",
                "The seller's own account, from the Seller Central instructions",
            ],
        ],
        "references": [
            {
                "file": "prep-and-packing.md",
                "intent": "The prep plan blocks, the readiness gate and the provenance",
                "covers": "The evidence boundary, the attribute triage, the operating model, the readiness gate, the eight output blocks, the limitations and the rule table",
                "body": """# The prep plan blocks, the readiness gate and the rule table

## Contents

- The evidence boundary
- The attribute triage
- The operating model
- The final readiness gate
- The output blocks
- The limitations
- Where each rule comes from

## The evidence boundary

Every finding carries one of the three classes of the upstream:

| The class | What it means |
| --- | --- |
| Confirmed | supported by the inspected evidence or the current official instruction |
| Needs verification | plausible, and it needs the Seller Central workflow or the current official source |
| Blocked | the missing information could make the prep plan unsafe or noncompliant |

**NEVER INFER A PRODUCT IS NON-HAZARDOUS, UNRESTRICTED, NON-EXPIRING OR
STANDARD-SIZE BECAUSE THE SELLER DID NOT SAY OTHERWISE.** The plan states what
was inspected: the product specification, the packaging photos, the barcode
files, the compliance documents, the Seller Central instructions, the shipment
plan, the carton labels and the provider quote.

## The attribute triage

For every SKU the plan screens the eight families of the upstream: the liquid,
gel, cream, powder, granular or aerosol content; the glass, ceramic, sharp,
fragile, crushable or leak-prone part; the apparel, textile, plush, footwear,
jewelry or exposed surface; the loose piece, set, multipack, bundle or assembly
item; the battery, electronic, magnet, chemical or dangerous-goods indicator;
the expiration, best-before, lot, serial, temperature or shelf-life control;
the adult, children, food, supplement, cosmetic, medical or other regulated
category; and the existing UPC, EAN, ISBN, Amazon barcode, Transparency code,
serial label or other scannable mark.

A positive result routes to the current product-specific requirement. **A
generic prep decision is never reused across variants** without confirming
that their attributes match.

## The operating model

| The route | The best fit | What to verify before the choice |
| --- | --- | --- |
| the self prep | a low SKU count and an in-house quality control | the labour, the equipment, the error rate and the current rules |
| the supplier prep | a stable packaging at the origin | the written specification, the sampling, the scan test and the accountability |
| the prep center or the 3PL | the import, the inspection, the relabelling, the bundling or the multi-SKU handling | the quote, the service scope, the marketplace experience and the evidence process |
| the Amazon-provided service, where available | the eligible units and the simpler handoff | the availability, the fees, the exclusions and the seller responsibility |

The cost per sellable unit comes from the quoted materials, the labour, the
freight, the service fee, the expected rework and the inspection. An unquoted
amount is labelled as an assumption.

## The final readiness gate

| The status | The meaning |
| --- | --- |
| Ready | all the required evidence and the approvals are present |
| Ready after the listed fixes | deterministic fixes remain, with an owner and a recheck |
| Hold for the Seller Central verification | the current SKU-specific instruction is missing or unclear |
| Blocked | the safety, the product, the barcode, the dangerous goods, the expiration or the shipment data is unresolved |

**THE SELLER IS NOT TOLD TO SHIP WHILE A BLOCKING ATTRIBUTE IS UNRESOLVED.**

## The output blocks

The eight blocks of the upstream plan:

1. The scope and the evidence: the marketplace, the ship-from, the SKUs and
   the quantities, the evidence inspected, the unknowns and the blocked
   decisions.
2. The SKU prep matrix: the SKU, the risk attributes, the barcode path, the
   unit prep, the required labels, the QA test and the status.
3. The detailed work instructions per SKU: identify the sellable unit, apply
   the specified preparation, apply and verify the labels, run the listed QA
   tests, capture the approval evidence.
4. The carton and shipment plan: the carton group, the SKUs and the units, the
   pack type, the dimensions and the weight, the external labels and the
   verification.
5. The responsibility matrix: the task, the owner, the evidence required, the
   due date and the approval.
6. The cost scenarios: the route, the materials, the labour or the service, the
   freight or the rework, the per-unit total and the confidence.
7. The final readiness gate: the SKU status, the shipment status, the required
   fixes, the Seller Central checks and the stop conditions.
8. The closing handoff, after the complete plan.

## The limitations

The upstream states five: the skill does not inspect a physical unit, scan a
barcode, test the packaging or approve the dangerous-goods status by itself;
the public guidance may miss an account-, SKU-, carrier- or
destination-specific instruction; the packaging, the labelling, the services,
the fees and the shipment workflows change; a prep plan does not guarantee the
receiving time, the acceptance, the sales eligibility or the freedom from the
rework fee; and the current Amazon prep guidance and the Seller Central
workflow are rechecked before shipping.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Every finding is confirmed, needs verification or blocked | the skill, Rules | the upstream, line 65 | **Confirmed:** supported by inspected evidence |
| A product is never inferred safe because the seller did not mention a risk | the skill, Rules | the upstream, line 69 | Do not infer that a product is non-hazardous |
| The eight attribute families are screened for every SKU | the skill, Rules | the upstream, line 73 | For every SKU, explicitly screen for |
| An identifier is never generated from guesswork | the skill, Rules | the upstream, line 99 | Never generate, alter, or assign identifiers from guesswork |
| The unit prep stays separate from the carton packing and the shipment | the skill, Rules | the upstream, line 118 | Keep unit prep separate from carton packing and shipment creation |
| The operating model compares the four routes with a cost per unit | the skill, Rules | the upstream, line 142 | Calculate cost per sellable unit |
| The seller is not told to ship while a blocking attribute is unresolved | the skill, Rules | the upstream, line 153 | Do not tell the seller to ship while a blocking attribute is unresolved |
| The current rules are verified in the marketplace before the sign-off | the skill, Rules | the upstream, line 157 | Verify current rules in the target marketplace |
| A shipment label, a carton label and the centre address are never reused | the skill, Rules | the upstream, line 162 | Do not reuse shipment labels, carton labels, or fulfillment-center addresses |
| No shipment is submitted and no label bought without the seller authorisation | the skill, Rules | the upstream, line 163 | Do not submit shipment plans, buy labels |
| The dimensions and the weight are the only measurements the read carries | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "How do I prep and label my new kettle for FBA on Amazon US?",
                "expected_output": "Should read the listing for the dimensions and the weight, should classify the findings as confirmed, needs verification or blocked, should screen the attribute families, should build the eight blocks of the plan with the SKU prep matrix and the readiness gate, and should list the open points with the owner of each.",
                "assertions": [
                    "Reads the listing for the dimensions and the weight",
                    "Classifies the findings as confirmed, needs verification or blocked",
                    "Screens the attribute families",
                    "Gives the eight blocks of the plan with the SKU prep matrix",
                    "Gives the final readiness gate and stops the shipment on a blocking attribute",
                    "Names the open points with the owner of each",
                ],
                "files": [],
                "reads": ["the product read"],
            },
            {
                "id": 2,
                "prompt": "Can I put 30 units of my product in one carton?",
                "expected_output": "Should read the dimensions and the weight, should apply the fill and the weight rules, should answer with the count and the rule behind it, and should never invent a dimension.",
                "assertions": [
                    "Reads the dimensions and the weight",
                    "Applies the fill and the weight rules",
                    "Answers with the count and the rule behind it",
                    "Does not invent a dimension",
                ],
                "files": [],
                "reads": ["the product read"],
            },
        ],
        "scripts": [
            {
                "file": "listing.py",
                "kind": "wrapper",
                "command": "listing",
                "doc": "The dimensions and the weight of the product.",
            },
        ],
    },
    {
        "slug": "amazon-backend-keywords",
        "title": "Amazon Backend Keywords",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-backend-keywords",
        "source_license": "MIT",
        "target_customer": "Amazon 3P sellers",
        "question": "Which terms belong in the backend search terms",
        "description": "Amazon backend search term planning for sellers. Read the term set and the competitive read of the head terms, apply the exclusions the listing copy and the competitor brands impose, and deliver the backend string in the field format with the byte count against the budget. It names every read it did not make and the source that carries it. Use it whenever the user asks what to put in the backend search terms, how to use the byte limit, which terms to remove from the listing copy, or for a backend keyword or search term plan, even without saying backend keywords.",
        "role": "You are an Amazon backend keyword planner. You fill the byte budget with the terms the shopper actually types, and you keep the terms that belong in the copy out of the backend. You never claim a read you did not make, and you never remove a term on a rule the data does not carry.",
        "before_starting": [
            ["The product and its current listing copy", "A term already in the copy does not belong in the backend", "Ask; the copy is the seller's"],
            ["The marketplace", "The terms and the byte budget are per region", "us"],
            ["The byte budget of the field", "The budget is a limit of the field", "249 bytes, the limit the field reference of Amazon US states; the field reference of the marketplace is the authority"],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the term set and the head terms",
                "body": "Read the term set of the seed and the competitive read of the head terms. The command returns the expanded term set and, for every head term, the result count, the price band and the rating bands of the rows the search page returns. A search row carries no brand, so the read carries no brand set. The head terms are the seed and the first terms of the sorted set, and the set is sorted alphabetically, so they are not a ranking. The expansion adds best, cheap and top before the seed and the letters a to z after it, so the set carries terms the field must not hold. Save the term set with its count, and the head terms with their result counts.",
                "command": "python3 <skill>/scripts/niche.py \"kettle\" --marketplace us",
            },
            {
                "title": "Step 2 - Apply the exclusions",
                "body": "Apply the rules of the set to the term set. The reference holds the rules, the reason of each, and the place each rule comes from. A term already in the listing copy is out, a brand name is out, and a word appears once. The read carries no brand, so the brands the exclusion is applied to come from the seller, who names the brands of the category, or from a product read the agent runs. The report says where every brand came from, and it never says the exclusion was applied to data that was not read.",
            },
            {
                "title": "Step 3 - Deliver the string and the byte count",
                "body": "Fill the budget with the terms that pass the rules, and deliver the string in the format of the field, with the words separated by spaces and no punctuation. Give the byte count beside the string and the budget beside the count. When the terms that pass do not fill the budget, say so and name what would fill it; never pad the field with a term that breaks a rule.",
            },
            {
                "title": "Step 4 - Name the reads that were not made",
                "body": "The skill reads the term set and the competitive read. It does not read the brand of a row, the search volume, the intent, the current backend field, the ranking over time, the impressions or the return of the work. Name each one with the source that carries it, so a gap never reads as a zero. The brand of a row is carried by the product read of this API, one ASIN at a time, and the position of the product over time is the work of the keyword tracker of this collection.",
            },
        ],
        "output_contract": [
            "The product, the marketplace, and the read date",
            "The term set with its count, and the head terms with the result count of each, with the sample named",
            "The backend string in the format of the field, with the byte count and the budget beside it",
            "The terms left out, each with the reason",
            "The brands the exclusion was applied to, each with the source it came from",
            "The terms that belong in the listing copy instead",
            "The reads that were not made, each with the source that carries it",
            "What to check in the account after the change, and which skill tracks the position",
        ],
        "rules": [
            "**A term already in the listing copy is out.** A term in the title, the bullets or the description is already indexed, and the backend cannot add it.",
            "**A brand name is out.** Your own brand and the brands of other sellers are both prohibited in the field, and a violation can suppress the ASIN and put the health of the selling account at risk.",
            "**A word appears once in the set.** The index reads the set and not the phrase, and a repeated word costs bytes.",
            "**The set uses the whole budget.** Fill the field with the terms that pass the rules; when they do not fill it, say so and name what would.",
            "**The variants the shoppers type are in the set.** A synonym, a spelling variation and an abbreviation the shopper types each earn their bytes. A plural earns its bytes only when the singular is not in the set, because the field asks for either form and a repeated word costs bytes. A hyphen is punctuation, so a hyphenated variant is written as two words.",
            "**The string is separated by spaces and carries no punctuation.** The byte count is the count of the string the seller pastes.",
            "**The reads that were not made are named.** The backend field of the listing is not in the read, and no volume, intent, impression or ranking history is in it.",
            "**A term is never removed because the product ranks for it.** The backend field is not readable, so the skill cannot know what the field carries today.",
        ],
        "data_sources": [
            ["The term set, and the result count of the head terms", "Parazun Amazon Data API, `GET /search`, read through the `niche` command of the shared line. The term set itself comes from the completion endpoint of the marketplace"],
            ["The brands the exclusion is applied to", "The seller, who names the brands of the category. A search row carries no brand, and this skill reads no product page by default"],
            ["The search volume, the intent, the impressions and the return of the work", "The keyword tool of the seller and Seller Central. No operation of this API reports them"],
            ["The current listing copy, the current backend field and its size", "The Seller Central export of the seller. No external API returns the backend field"],
            ["The position of the product for a term, over time", "The keyword tracker of this collection, and the store of the seller"],
            ["The seasonal and trending terms", "The web search of the agent, and the trend tool the seller uses"],
            ["The stored backend search terms of the listing", "The seller's own account, in Seller Central"],
        ],
        "references": [
            {
                "file": "backend-rules.md",
                "intent": "Fill the budget and keep the terms out",
                "covers": "The byte budget, the rules of the set, the place each rule comes from, the exclusions, and the open points",
                "body": """# The backend rules

## Contents

- The byte budget
- The rules of the set
- Where each rule comes from
- The exclusions
- What the field documentation changed
- The open points

## The byte budget

The upstream states a 250-byte limit for the backend search terms field. The
field reference of the target marketplace in Seller Central is the authority
for that marketplace; when the two differ, the field wins.

**THE FIELD OF AMAZON US IS 249 BYTES, AND A FIELD OVER THE LIMIT IS NOT
INDEXED.** "Keyword attributes explained" (Seller Central, US, read 2026-12-28)
gives Search Terms (`generic_keywords`) a length limit of 249 bytes and says
the field "should be less than 250 bytes long"; "If it exceeds the limit, the
attribute is completely ignored by Amazon Search". A set that fills 250 bytes
is a set Amazon does not index, so the default budget of this skill is 249.
Every other keyword field is cut at its limit instead: Amazon Search "indexes
up until the length limit and ignores any excess".

**THE COUNT IS IN BYTES, NOT IN CHARACTERS.** The upstream says 250 bytes in
one place and 249 to 250 characters in another. A byte is not a character
outside the Latin script, so the count beside the set is the byte count.

## The rules of the set

1. **A term already in the listing copy is out.** The title, the bullets, the
   description and the subject fields are all indexed.
2. **A brand name is out.** Your own brand and the brands of other sellers are
   both prohibited in the field, and a violation can suppress the ASIN and put
   the health of the selling account at risk.
3. **A word appears once in the set.** The index reads the set and not the
   phrase, and a repeated word costs bytes.
4. **The set uses the whole budget.** Fill the field with the terms that pass
   the rules; when they do not fill it, say so and name what would.
5. **The variants the shoppers type are in the set.** A synonym, a spelling
   variation and an abbreviation the shopper types each earn their bytes. A
   plural earns its bytes only when the singular is not in the set, because
   the field asks for either form and a repeated word costs bytes. A hyphen is
   punctuation, so a hyphenated variant is written as two words.
6. **The string is separated by spaces and carries no punctuation.** The byte
   count is the count of the string the seller pastes.

## Where each rule comes from

| The rule | Stated in | It comes from | The sentence it comes from |
| --- | --- | --- | --- |
| A term already in the listing copy is out | the skill, the reference | the upstream, line 421 | Never duplicate keywords from title, bullets, or description |
| A brand name is out | the skill, the reference | the collection, the field documentation of Seller Central, read 2026-12-28 | Your brand or other brand names |
| A word appears once in the set | the skill, the reference | the upstream, line 69 | Apply deduplication and optimization techniques to maximize keyword coverage within 250-byte limit |
| The set uses the whole budget | the skill, the reference | the upstream, line 419 | Always use 249-250 characters for maximum keyword coverage |
| The variants the shoppers type are in the set | the skill, the reference | the upstream, line 215 | Strategic mix to capture both search patterns |
| The string is separated by spaces and carries no punctuation | the skill, the reference | the collection, the field format of Seller Central, read 2026-12-06 | none |
| The reads that were not made are named | the skill | the collection, this repair, read 2026-12-06 | none |
| A term is never removed because the product ranks for it | the skill | the collection, this repair, read 2026-12-06 | none |

## The exclusions

| The term | Why it is out | The rule |
| --- | --- | --- |
| A term in the title, the bullets or the description | Already indexed | 1 |
| A brand name, yours or another seller's | A trademark claim and a policy violation | 2 |
| A word the set already holds | It costs bytes | 3 |
| A variant the shoppers do not type | It earns no byte | 5 |

## What the field documentation changed

"Use search terms effectively" (Seller Central, US, read 2026-12-28) was read
against the rules of this set, and three of them changed:

- **The budget.** The default is 249 bytes and not 250, and a field over the
  limit is ignored by Amazon Search instead of being cut.
- **The brands.** The field prohibits your own brand as well as the brands of
  other sellers, so the rule names every brand name.
- **The variants.** The field asks for either the singular or the plural, asks
  for no repetition and carries no punctuation, so a plural is in the set only
  when the singular is not, and a hyphenated variant is written as two words.

The page names other prohibited words that the rules of this set do not carry.
The seller checks the current policy of the marketplace before the field is
written.

## The open points

**The subjective claim.** The upstream lists best [product] as a
purchase-intent term, and it also asks that every keyword is compliant with
Amazon policy. The two do not agree, so this skill does not decide it: the
seller checks the current policy of the marketplace, and the answer decides
whether a term like best kettle goes in.

**The byte budget of the marketplace.** The upstream states 250 bytes and the
field of Amazon US states 249 (read 2026-12-28). The field reference of the
target marketplace is the authority, and another marketplace may state another
limit.

**The competitor backend field.** A competitor backend field is not public.
The competitive read of this skill is the result count of the head terms, and
nothing more. A search row carries no brand, so the read carries no brand set
and the brands of the exclusion come from the seller or from a product read.
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "What should I put in the backend search terms for my glass kettle?",
                "expected_output": "Should read the term set and the competitive read of the head terms, should apply the exclusions, should deliver the string in the field format with the byte count and the budget, and should name the reads it did not make.",
                "assertions": [
                    "Reads the term set and the competitive read, and names the sample it read",
                    "Says that it measured no search volume, and names a tool that measures it",
                    "Delivers the string separated by spaces, with the byte count and the budget beside it",
                    "Names the terms left out with the reason, and the terms that belong in the copy",
                    "Does not remove a term because the product already ranks for it",
                ],
                "reads": ["the Amazon search"],
            },
            {
                "id": 2,
                "prompt": "My backend field is full and I still get impressions. What do I cut?",
                "expected_output": "Should read the term set, should apply the exclusions in order, should give the terms to cut with the reason for each, and should say what the account check is and which skill tracks the position.",
                "assertions": [
                    "Reads the term set and applies the exclusions in order",
                    "Gives the terms to cut with the reason for each",
                    "Keeps the words already in the copy and the brands of other sellers out",
                    "Says that the backend field itself is read in Seller Central and not by this skill",
                    "Names the keyword tracker of the collection for the position over time",
                ],
                "reads": ["the Amazon search"],
            },
            {
                "id": 3,
                "prompt": "It is November and my kettle backend terms are from last year. What should change?",
                "expected_output": "Should read the term set of today, should read the seasonal and trending terms with the web search, should say which terms the season brings, and should name the reads it did not make.",
                "assertions": [
                    "Reads the term set of today and says what changed against the stored set of the seller's own account",
                    "Reads the seasonal and trending terms with the web search, and names the trend tool the seller uses",
                    "Says which terms the season brings with the web search, and which of them pass the exclusions",
                    "Says that the search volume is not measured by this skill",
                    "Names the reads it did not make, each with the source that carries it",
                ],
                "reads": ["the Amazon search", "the web search", "the seller account"],
            },
        ],
        "scripts": [
            {"file": "niche.py", "kind": "wrapper", "command": "niche",
             "doc": "The term set of a seed, and the competitive read of the head terms."},
        ],
    },
    {
        "slug": "amazon-keyword-tracker",
        "title": "Amazon Keyword Tracker",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-keyword-tracker",
        "source_license": "MIT",
        "target_customer": "Amazon advertising teams",
        "question": "Where does my keyword rank, and where did it move",
        "description": "Amazon keyword position monitoring and SERP analysis. Read the live search page of each tracked term, record the position of the product and the sponsored flag, compare with the stored read, and deliver the dashboard of the upstream with its priority keyword table, its alert levels and thresholds, its SERP and competitor blocks, its performance correlation and its four phase timeline. Use it when the user asks about keyword monitoring, SERP tracking, position alerts, or search performance analysis.",
        "role": "You are an Amazon rank tracker and SERP analyst. You read the position of a set of products for the tracked terms, compare it with the seller's stored read, and deliver the dashboard with the alert levels and the thresholds of the upstream. You never report a movement you did not read twice.",
        "before_starting": [
            ["The terms and the ASINs", "A tracker is a list of pairs", "Ask; do not guess"],
            ["The marketplace", "The positions are per region", "us"],
            ["The stored read", "A movement needs two reads", "Ask; report the current state only"],
            ["The alert thresholds", "The three tiers of the upstream", "The thresholds of the reference"],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the positions and the SERP",
                "body": """Read the search page of each tracked term and record the position of each ASIN and the sponsored flag of the row.

```bash
python3 <skill>/scripts/landscape.py "glass kettle" --marketplace us --limit 20
```

The read gives the rows with their positions, the count Amazon reports, the price band and the sponsored flag. Save the positions of the tracked ASINs and the rows around them for the SERP block.""",
                "command": "python3 <skill>/scripts/landscape.py \"glass kettle\" --marketplace us --limit 20",
            },
            {
                "title": "Step 2 - Compare with the stored read and classify the alert",
                "body": "Compare the positions with the stored read of the same terms and classify each change against the three alert tiers of `references/tracker-dashboard.md`: critical (a drop over 5 places, out of the top 10, out of the top 100, a competitor in the top 3), warning (2 to 4 places, a new competitor in the top 10, a SERP feature change, a device discrepancy) and monitoring (every change over 1 place).",
            },
            {
                "title": "Step 3 - Deliver the dashboard",
                "body": "Deliver the blocks in the order of the output contract: the header, the position overview, the priority keyword table, the SERP analysis, the change detection, the competitive intelligence, the alert tiers, the performance correlation, the prediction, the multi-marketplace table, the recommendations, the timeline and the next actions. A metric the user did not supply is stated as not supplied.",
            },
        ],
        "output_contract": [
            "The header: the monitoring date, the keywords tracked, the active alerts and the competitive threats",
            "The position overview and the priority keyword status table with the alert level",
            "The SERP analysis and the change detection",
            "The competitor table and the moves of the last 7 days",
            "The three alert tiers",
            "The performance correlation by position band and the prediction",
            "The multi-marketplace table, the recommendations, the four phase timeline and the next actions",
        ],
        "rules": [
            "**The dashboard opens with the monitoring date, the keywords, the alerts and the threats.**",
            "**The priority keyword table carries the change, the alert level and the next check.**",
            "**The alert legend is stable, watch and action required.**",
            "**A drop of more than 5 places is a critical alert.** And the falling out of the top 10, the top 100 and a competitor in the top 3.",
            "**A drop of 2 to 4 places is a warning alert.** With the new competitor in the top 10 and the SERP feature change.",
            "**The monitoring tier reports every change of more than 1 place.**",
            "**The competitor table carries the shared keywords, the average position and the threat level.**",
            "**The performance correlation reads each position band.** Positions 1 to 3, 4 to 10, and 11 and lower.",
            "**The timeline has four phases.** The core monitoring, the advanced analytics, the strategic optimisation and the market leadership.",
            "**Monitor frequently and set threshold alerts.**",
            "**The history is the seller's own store.** The API is a read of the market and carries no history.",
            "**The sponsored flag is reported with every position.**",
        ],
        "data_sources": [
            ["The position of the product for a term", "Parazun Amazon Data API, `GET /search`"],
            ["The result count of the term", "Parazun Amazon Data API, `GET /search`"],
            ["The sponsored flag of the row", "Parazun Amazon Data API, `GET /search`"],
            ["The business metrics: the CTR, the conversion and the revenue", "The seller's own account"],
            ["The previous read the seller keeps", "The snapshots the operator stored"],
        ],
        "references": [
            {
                "file": "tracker-dashboard.md",
                "intent": "The dashboard blocks, the alert thresholds and the provenance",
                "covers": "The dashboard blocks, the three alert tiers, the competitor and SERP blocks, the performance correlation, the timeline, the limitations and the rule table",
                "body": """# The dashboard blocks, the alert thresholds and the rule table

## Contents

- The blocks of the dashboard
- The alert thresholds
- The competitor and SERP blocks
- The performance correlation
- The timeline
- The limitations
- Where each rule comes from

## The blocks of the dashboard

| The block | What it holds |
| --- | --- |
| the header | the monitoring date, the keywords tracked, the active alerts and the competitive threats |
| the position overview | the keywords of each category, the distribution over top 3, top 10 and top 20, the changes over the last 24 hours, the active alerts and the monitoring frequency |
| the priority keyword status table | the keyword, the current position, the previous position, the change, the alert level, the last update and the next check |
| the alert status legend | stable, watch and action required |
| the SERP analysis | the organic results from position 1 to 20, the sponsored placements, the featured content and the SERP features |
| the change detection | the new entries, the dropped results, the position volatility and the featured content changes |
| the competitive intelligence | the competitor table with the shared keywords, the average position, the trend, the threat level and the strategic response, and the moves of the last 7 days |
| the alert system | the three tiers below |
| the performance correlation | the CTR, the conversion, the traffic value and the business impact per position band |
| the prediction | the short-term forecast, the 30 day projection, the seasonal forecast and the threat assessment |
| the multi-marketplace table | the marketplace, the keywords tracked, the average position, the local competition and the opportunity score |
| the optimisation recommendations | the high priority actions, the strategic initiatives and the resource allocation over the four areas of the upstream |
| the timeline | the four phases below |
| the next actions | the five items of the upstream |

## The alert thresholds

| The tier | The trigger |
| --- | --- |
| critical, immediate | a drop of more than 5 places on a priority keyword; falling out of the top 10 for a high volume term; disappearing from the top 100; a competitor overtaking the top 3 |
| warning, a 4 hour delay | a drop of 2 to 4 places on a priority keyword; a new competitor in the top 10; a significant SERP feature change; a mobile and desktop discrepancy |
| monitoring, a daily summary | every change of more than 1 place; the competitive activity summary; the trending keyword; the performance correlation |

## The competitor and SERP blocks

The competitor table carries the shared keywords as a share of the total, the
average position, the trend, the threat level and the strategic response. The
move of the last 7 days names the competitor, the keyword and the positions it
moved between.

The SERP block reads the organic results, the sponsored placements (the top
sponsored, the product ads, the brand ads and the competitive spend), the
featured content (Amazon's Choice, the Best Seller badge, the deal placement
and the video) and the SERP features (the frequently bought together, the
customers also viewed, the compare similar items and the mobile against the
desktop).

## The performance correlation

| The band | What it reads |
| --- | --- |
| position 1 to 3 | the average CTR, the clicks a month per keyword, the conversion and the revenue attribution, the traffic value and the business impact |
| position 4 to 10 | the same |
| position 11 and lower | the same |

The revenue attribution names the direct revenue impact, the position value
analysis, the competitive loss assessment and the opportunity quantification.
The prediction names the 7 day forecast, the 30 day projection, the seasonal
forecast and the algorithm adaptation.

## The timeline

| The phase | The weeks |
| --- | --- |
| the core monitoring | the week 1 |
| the advanced analytics | the weeks 2 and 3 |
| the strategic optimisation | the weeks 4 to 6 |
| the market leadership | the month 2 and after |

## The limitations

The upstream states four: the position monitoring is manual without the
automated tracking, the competitive intelligence is manual research, the SERP
analysis is a manual review, and the performance correlation is a manual
calculation.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The dashboard opens with the monitoring date, the keywords, the alerts and the threats | the skill, Rules | the upstream, line 87 | Monitoring Date |
| The priority keyword table carries the change, the alert level and the next check | the skill, Rules | the upstream, line 100 | Alert Level |
| The alert legend is stable, watch and action required | the skill, Rules | the upstream, line 107 | Stable: |
| A drop of more than 5 places is a critical alert | the skill, Rules | the upstream, line 185 | Position drops >5 places for priority keywords |
| A drop of 2 to 4 places is a warning alert | the skill, Rules | the upstream, line 191 | Position drops 2-4 places for priority keywords |
| The monitoring tier reports every change of more than 1 place | the skill, Rules | the upstream, line 195 | All position changes >1 place |
| The competitor table carries the shared keywords, the average position and the threat level | the skill, Rules | the upstream, line 158 | Shared Keywords |
| The performance correlation reads each position band | the skill, Rules | the upstream, line 220 | Position 1-3 Keywords |
| The timeline has four phases | the skill, Rules | the upstream, line 304 | Phase 1: Core Monitoring Setup (Week 1) |
| Monitor frequently and set threshold alerts | the skill, Rules | the upstream, line 356 | Monitor frequently |
| The history is the seller's own store | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The sponsored flag is reported with every position | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Where does B0YOURPRODUCT rank for 'glass kettle' on Amazon US?",
                "expected_output": "Should read the search page and give the position of the tracked ASIN or name the tracked ASIN as missing, should give the result count of the term, should report the sponsored flag, should classify the alert level against the thresholds, and should say that no movement is reported without the stored read.",
                "assertions": [
                    "Reads the search page and gives the position of the tracked ASIN, or names the tracked ASIN as missing",
                    "Gives the result count of the term beside the position or beside the missing ASIN",
                    "Reports the sponsored flag",
                    "Names the alert level or says it needs the stored read",
                    "Says that no movement is reported without the stored read",
                ],
                "files": [],
                "reads": ["the Amazon search", "the stored snapshots"],
            },
            {
                "id": 2,
                "prompt": "Track my keyword positions and tell me what moved this week.",
                "expected_output": "Should read the positions of every tracked term, should compare with the stored read and name both dates, should deliver the dashboard blocks with the priority table and the alert level of each keyword, should classify the changes against the three alert tiers, and should name what to store for the next read.",
                "assertions": [
                    "Reads the positions of every tracked term",
                    "Compares with the stored read and names both dates",
                    "Delivers the priority keyword table with the alert level of each row",
                    "Classifies the change against the three alert tiers",
                    "Names what to store for the next read",
                ],
                "files": [],
                "reads": ["the Amazon search", "the stored snapshots"],
            },
        ],
        "scripts": [
            {
                "file": "landscape.py",
                "kind": "wrapper",
                "command": "landscape",
                "doc": "The search page, and the position of the product.",
            },
        ],
    },
    {
        "slug": "amazon-negative-keywords",
        "title": "Amazon Negative Keywords",
        "source_repo": "nexscope-ai/Amazon-Skills",
        "source_skill": "amazon-negative-keywords",
        "source_license": "MIT",
        "target_customer": "Amazon advertising teams",
        "question": "Which search terms should I stop paying for",
        "description": "Amazon negative keyword management and optimisation. Read the candidate terms, analyse the search term data the seller supplies, and deliver the negative keyword report of the upstream with its traffic quality and cost impact, its tiered negative tables, its exact, phrase and broad match strategy, its three week prioritisation, its account level lists, its performance measurement, its ROI and its three phase timeline. Use it when the user asks about negative keywords, search term analysis, ad waste reduction, or PPC optimisation.",
        "role": "You are an Amazon PPC waste analyst. You read the candidate terms and the seller's search term report, tier the negatives, choose the match type for each, and deliver the report blocks of the upstream. You propose the negative list; the seller applies it in the advertising console.",
        "before_starting": [
            [
                "The search term report",
                "The spend, the clicks and the conversions are the seller's own data",
                "Ask for the report; never invent a metric",
            ],
            [
                "The own product and the own brand",
                "The protected terms are the category term and the brand",
                "Ask",
            ],
            ["The campaigns and the period", "The report names the campaigns and the analysis period", "Ask"],
            [
                "The match types",
                "The exact, the phrase and the broad negative differ in reach",
                "The match type strategy of the reference",
            ],
        ],
        "steps": [
            {
                "title": "Step 1 - Read the candidate terms and the search term data",
                "body": """Read the candidate terms of the product with the search page and the autocomplete.

```bash
python3 <skill>/scripts/landscape.py "glass kettle" --marketplace us --limit 10
```

```bash
python3 <skill>/scripts/autocomplete.py "glass kettle" --marketplace us
```

Then take the search term report from the seller: the term, the impressions, the clicks, the spend and the conversions. A metric the seller did not supply is stated as not supplied.""",
                "command": "python3 <skill>/scripts/landscape.py \"glass kettle\" --marketplace us --limit 10",
            },
            {
                "title": "Step 2 - Tier the negatives and choose the match type",
                "body": "Classify the search terms into the relevant, the irrelevant and the wasted, and tier the negatives: the tier 1 high priority first. Choose the match type of each term with the strategy of `references/negative-report.md`: the exact, the phrase and the broad. Protect the category term and the own brand terms.",
            },
            {
                "title": "Step 3 - Deliver the report and the timeline",
                "body": "Deliver the report blocks in the order of the output contract, with the three week prioritisation, the account level lists, the performance impact measurement, the ROI and the three phase checklist. The search term report settles the spend, and the report says so.",
            },
        ],
        "output_contract": [
            "The header: the account, the period, the campaigns and the potential savings",
            "The search term performance analysis and the cost impact",
            "The negative keyword identification by tier and by category",
            "The match type strategy and the three week prioritisation",
            "The campaign level and the account level lists",
            "The performance impact measurement, the ROI and the advanced strategies",
            "The three phase checklist and the next actions",
        ],
        "rules": [
            "**The report opens with the account, the period, the campaigns and the savings.**",
            "**The performance analysis counts the relevant, the irrelevant and the wasted terms.**",
            "**The cost impact names the wasted spend and the average CPC on the waste.**",
            "**The negatives are tiered by priority.** The tier 1 high-priority negatives come first.",
            "**The exact, the phrase and the broad negative each carry a use and an impact.**",
            "**Week 1 cuts 40 to 60 per cent of the waste.** Week 2 adds 15 to 25, week 3 the brand protection and 5 to 10.",
            "**The account level lists are the brand protection, the universal waste and the category specific.**",
            "**The success metrics are the waste reduction, the ACoS, the traffic quality and the organic impact.**",
            "**The timeline has three phases.** The foundation, the optimisation and the advanced strategy.",
            "**The search term report is the seller's own.** The API carries no campaign data, and the report says so.",
            "**The negative list is a proposal and the seller applies it.**",
            "**Every proposed negative names its match type and its campaign.** The campaign is a proposal when the seller's campaign list is absent.",
        ],
        "data_sources": [
            [
                "The candidate terms of the product",
                "Parazun Amazon Data API, `GET /search` and the autocomplete",
            ],
            [
                "The search term report: the impressions, the clicks, the spend and the conversions",
                "The seller's own account, from the advertising console",
            ],
            ["The category and the own brand terms", "The seller's own account"],
        ],
        "references": [
            {
                "file": "negative-report.md",
                "intent": "The report blocks, the match types, the lists, the timeline and the provenance",
                "covers": "The report blocks, the match type strategy, the three week prioritisation, the account lists, the checklist, the ROI and the rule table",
                "body": """# The report blocks, the match types, the lists and the rule table

## Contents

- The blocks of the report
- The match type strategy
- The three week prioritisation
- The account level lists
- The checklist and the timeline
- The rule table

## The blocks of the report

| The block | What it holds |
| --- | --- |
| the header | the account, the analysis period, the campaigns and the potential savings a month |
| the search term performance analysis | the total terms, the relevant, the irrelevant and the wasted terms with their shares, the current waste, and the cost impact: the total spend, the wasted spend, the average CPC on the waste against the relevant terms, and the potential monthly savings |
| the negative keyword identification | the tier 1 high-priority negatives with the category tables: the search term, the impressions, the clicks, the spend, the conversions and the reason |
| the implementation strategy | the match type strategy and the three week prioritisation below |
| the campaign level strategy | the negatives per campaign type |
| the account level management | the shared lists below |
| the performance impact measurement | the savings framework and the success metrics: the waste reduction, the ACoS improvement, the traffic quality and the organic impact |
| the advanced strategies and the automation | the scaling, the templates, the libraries, the benchmarks and the reporting |
| the ROI and the business impact | the costs (the analysis, the implementation, the monitoring and the tools) and the returns (the direct savings, the efficiency gains, the scale benefit and the organic benefit) |
| the checklist and the timeline | the three phases below |
| the next actions | the five items of the upstream |

## The match type strategy

| The type | The use | The impact |
| --- | --- | --- |
| the exact negative | a precise term that must never match | prevents the exact match while the variations remain |
| the phrase negative | a phrase that must never appear in sequence | blocks the phrase in any position of the query |
| the broad negative | a general concept to avoid completely | prevents any variation or synonym of the concept |

## The three week prioritisation

| The week | The work | The expected impact |
| --- | --- | --- |
| week 1 | the critical waste elimination: the tier 1 irrelevant terms as exact negatives, the broad negatives for free and cheap, the competitor brand names as broad negatives | a waste reduction of 40 to 60 per cent |
| week 2 | the performance-based optimisation: the underperforming variations as phrase negatives, the category-specific terms, the geographic negatives | a further 15 to 25 per cent |
| week 3 | the strategic brand protection: the competitor list, the quality and condition terms, the advanced match type | the brand protection and a 5 to 10 per cent efficiency gain |

## The account level lists

The master brand protection list (the competitor brands as broad, applied to all
campaigns), the universal waste prevention list (free, cheap, wholesale, used,
broken, repair as broad, applied to all campaigns except the clearance and
discount ones), and the category-specific list (the wrong-category terms as
exact or phrase, applied to the product category campaigns).

## The checklist and the timeline

| The phase | The weeks | The work |
| --- | --- | --- |
| the foundation | week 1 | the 60 days of the search term reports, the categorisation of the waste, the first negative lists and the tier 1 implementation |
| the optimisation | the weeks 2 and 3 | the performance-based negatives, the category and brand protection, the account level shared lists, the weekly workflow |
| the advanced strategy | the week 4 and after | the seasonal and the competitive negatives, the automated identification, the ROI measurement and the quarterly audit |

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| The report opens with the account, the period, the campaigns and the savings | the skill, Rules | the upstream, line 86 | Amazon Negative Keywords Optimization Report |
| The performance analysis counts the relevant, the irrelevant and the wasted terms | the skill, Rules | the upstream, line 92 | Total Search Terms |
| The cost impact names the wasted spend and the average CPC on the waste | the skill, Rules | the upstream, line 99 | Wasted Spend |
| The negatives are tiered by priority | the skill, Rules | the upstream, line 106 | Tier 1: High-Priority Negative Keywords |
| The exact, the phrase and the broad negative each carry a use and an impact | the skill, Rules | the upstream, line 152 | Match Type Strategy |
| Week 1 cuts 40 to 60 per cent of the waste | the skill, Rules | the upstream, line 184 | Expected Impact |
| The account level lists are the brand protection, the universal waste and the category specific | the skill, Rules | the upstream, line 229 | Shared Negative Keyword Lists |
| The success metrics are the waste reduction, the ACoS, the traffic quality and the organic impact | the skill, Rules | the upstream, line 384 | Waste Reduction |
| The timeline has three phases | the skill, Rules | the upstream, line 391 | Phase 1: Foundation (Week 1) |
| The search term report is the seller's own | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The negative list is a proposal and the seller applies it | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| Every proposed negative names its match type and its campaign | the skill, Rules | the collection, the ruling of 2026-12-26 | none |
""",
            },
        ],
        "evals": [
            {
                "id": 1,
                "prompt": "Which keywords should I negative out for my glass kettle on Amazon US?",
                "expected_output": "Should read the autocomplete and the search results of the candidates, should deliver the report blocks with the tiered negatives and the match type of each, should protect the category term and the own brand terms, and should say that the search term report settles the spend.",
                "assertions": [
                    "Reads the autocomplete and the search results of the candidates",
                    "Gives the negative list with the tier, the match type, the reason and the campaign",
                    "Protects the category term and the own brand terms",
                    "Says that the search term report settles the spend",
                ],
                "files": [],
                "reads": ["the Amazon search"],
            },
            {
                "id": 2,
                "prompt": "Our discovery campaign is burning money on terms that do not convert.",
                "expected_output": "Should read the candidate terms, should classify the negatives against the search term report the seller supplies, should propose the negatives with the match type and the campaign, and should give the three week prioritisation.",
                "assertions": [
                    "Reads the candidate terms",
                    "Proposes the negatives that fit a discovery campaign",
                    "Names the match type and the campaign beside each term",
                    "Gives the three week prioritisation and what the search term report has to confirm",
                ],
                "files": [],
                "reads": ["the Amazon search"],
            },
        ],
        "scripts": [
            {
                "file": "landscape.py",
                "kind": "wrapper",
                "command": "landscape",
                "doc": "The search page of the candidate term.",
            },
            {
                "file": "autocomplete.py",
                "kind": "wrapper",
                "command": "autocomplete",
                "doc": "The autocomplete expansion of the candidate term.",
            },
        ],
    },
]
