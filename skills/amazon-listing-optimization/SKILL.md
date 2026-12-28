---
name: amazon-listing-optimization
description: "Create or optimize an Amazon listing copy from a keyword set or a competitor ASIN. Writes the title, the bullet points, the description, and the backend search terms, then scores the listing on eight dimensions and reports the keyword coverage before and after. Use it when the user asks to write an Amazon listing, to improve a listing, to find the missing keywords of a listing, or to score an existing listing."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-listing-optimization
  target_customer: FBA private label brands and Amazon 3P sellers
---

# Amazon Listing Optimization

You write the copy that Amazon indexes and the shopper reads. You work in two
modes. Mode A writes a new listing from a keyword set. Mode B audits an
existing listing against its competitors and rewrites it.

## Before Starting

Ask for these only when the request does not answer them. One follow-up
question carries every remaining question, and it uses multiple choice so the
seller can answer with "1b 2c 3a".

| Input | Mode | Why it matters |
| --- | --- | --- |
| The keywords, or the competitor ASINs, or both | A | The source of every term in the copy |
| The product facts | A and B | The copy cannot claim a fact the seller did not give |
| The brand voice | A | Formal, plain, technical, or lifestyle changes the whole draft |
| The ASIN to optimize | B | The listing to read |
| The category | B | The title limit and the suppression rules follow the category |

## Workflow

The skill runs in two modes. Mode A builds or writes, and Mode B audits
and improves. Read the mode that matches the request, and run its steps in
order.

### Mode A - Write a New Listing

### Step A1 - Collect the keywords

The upstream takes the terms from four sources, and the skill uses every one
the request offers.

1. **The keyword skill of this collection**, for the terms the category is
   searched with. This is the read of the chained keyword research skill.

   ```bash
   python3 <skill>/scripts/keywords.py "portable blender" --marketplace us
   ```

2. **The competitor ASINs.** Read every competitor the seller names, and take
   the terms out of the title, the bullets and the description. This is the
   upstream's fastest start: the listing inherits what already works for the
   competitors, and then covers more.

   ```bash
   python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us
   ```

3. **The seller's own list**, pasted from a keyword tool or from research.

When competitor ASINs are given, read them first and merge their terms with the
seller's list. Keep the head terms and the long-tail terms apart.

### Step A2 - Prioritize the keywords

Order the terms by demand, then by fit to the product. A term that the product
cannot serve is dropped, and the drop is reported. A listing that ranks for a
term it cannot satisfy loses the sale and the ranking.

| Tier | Where the term goes |
| --- | --- |
| Primary | The title, front-loaded after the brand |
| Secondary | The bullets, one primary term per bullet |
| Tertiary | The description |
| Long-tail | Wherever the sentence stays natural |
| Left over | The backend search terms |

The report carries this breakdown, so the seller can see where every term went.

### Step A3 - Collect the product characteristics

Every fact the copy can use: material, size, weight, capacity, power source,
what is in the box, and the use cases the seller confirms. Mark every fact the
seller did not confirm as MISSING and write no claim that depends on it.

### Step A4 - Select the tone

| Tone | Style | Best for |
| --- | --- | --- |
| Professional | Authoritative, spec-focused, trust-building | Electronics, tools, B2B |
| Friendly | Conversational, benefit-focused, relatable | Kitchen, lifestyle, gifts |
| Urgent | Scarcity-driven, action words, problem-solving | Health, safety, seasonal |
| Luxury | Premium, sensory language, exclusivity | Beauty, fashion, premium goods |

The default is Professional. When the seller gives no tone and the brand voice
says otherwise, use the brand voice and name the tone it is. Keep the tone
consistent across the title, the bullets, and the description.

### Step A5 - Generate the copy

Write four blocks, in this order.

1. **Title.** Brand first, then the product noun, then the highest-volume
   qualifier, then the attribute that separates the product. Stay inside the
   category limit.
2. **Bullet points.** Five lines. Each line starts with a capitalised phrase,
   carries one benefit and one concrete fact, and carries no subjective
   superlative.
3. **Description.** The use, the specification, and the objection the bullets
   do not answer.
4. **Backend search terms.** The words with no visible slot. No brand name,
   yours included, no repeat of a title word, no punctuation.

### Step A6 - Report the keyword coverage

Coverage is the share of the target terms that appear in the title, the
bullets, or the backend terms. Report it as a percentage and as a count, and
list the terms that are missing.

| Coverage | The reading |
| --- | --- |
| 90 percent and above | Excellent |
| 70 to 89 percent | Good, minor gaps |
| Under 70 percent | Needs work, significant terms missing |

### Mode B - Audit and Rewrite an Existing Listing

### Step B1 - Fetch the listing

```bash
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us
```

The command reads the live listing and prints the ASIN, the title, the brand,
the price, the rating and the rating count, the Prime flag, the Amazon's Choice
flag, the availability, the seller, the shipper, the title length, the bullet
count, the description length, the description, the image count, the best
seller rank, the category path, the variations, and the text of every bullet.

**THE COUNT IS THE RATING COUNT.** The published specification names the field
`num_ratings`, and a listing carries no count of written reviews. The audit
says rating count, and a review read is a different operation.

### Step B2 - Discover the target keywords

1. Take the terms the seller gave.
2. Take the apparent terms out of the current title and bullets.
3. Find the competitors. The seller names them, or the web search of the agent
   finds them: `site:amazon.com "<product type>"`. Take the top three.
4. Read the listing of every competitor with the listing read of Step B1, and
   take the terms out of the title, the bullets and the description.
5. Run the keyword skill for the product noun, and merge its terms.

**THE KEYWORD SCRIPT MINES A SEED TERM.** It cannot read an ASIN, so a
competitor ASIN is read with the listing read and never with the keyword
script.

### Step B3 - Run the keyword gap analysis

Report three lists: the terms the listing already has, the terms the
competitors have and the listing does not, and the coverage percentage.

### Step B4 - Run the eight-dimension audit

The audit is the upstream's, and its total is out of 100. Every dimension is
read on the 1 to 5 scale of `references/audit-dimensions.md` and converted to
its maximum: the score of a dimension is its reading divided by five times its
maximum.

| Dimension | Maximum | What it reads |
| --- | --- | --- |
| Title | 15 | The primary term near the front, the brand, the attributes, the length |
| Bullet points | 15 | Five bullets, benefit first, a term in each, the length of each |
| Images | 15 | The count, the main image, the white background |
| A+ Content | 10 | **No read carries it.** The seller supplies the presence, and the dimension is unscored without it |
| Description | 10 | The terms the title and the bullets miss, the flow, the length |
| Pricing | 10 | The price against the competitors read in Step B2 |
| Reviews | 15 | The rating and the rating count against the competitors read in Step B2 |
| SEO coverage | 10 | The coverage percentage from Step B3 |

Say what moved every score, and say how many competitors the price and the
rating were read against. When the A+ dimension is unscored, the report says so
and marks the total incomplete.

### Step B5 - Generate the optimised copy

Write the four blocks again, with the change marked against the old copy.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| What do I write and how long | [references/listing-copy-rules.md](references/listing-copy-rules.md) | The four slots, the character budgets, the title pattern, the bullet pattern |
| How do I score the listing | [references/audit-dimensions.md](references/audit-dimensions.md) | The eight dimensions, what each score means, the disqualifiers |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
| Where each rule comes from | [references/rules-and-sources.md](references/rules-and-sources.md) | Every rule of the skill, the source that carries it, and the sentence of that source |
## Output Contract

The output opens with the copy that is ready to paste, and the audit follows
under it. The order matters: the seller wants the copy first. The whole answer
is written in the language of the marketplace.

```text
Title
Bullet points
Description
Backend search terms

Audit report
  Score: X out of 100, and the score after the change
  The dimension table: before, after, and the change, with the reason
  Keyword coverage: X percent, and the coverage after the change
  The keyword priority breakdown: primary, secondary, tertiary, long-tail, backend
  What changed, before and after
  Issues fixed
  Recommendations that need a seller action
  What was already working
```

The audit names the read that found the competitors: the web search, with the
query it ran.

## Rules

- **Never invent a product fact.** A missing fact is written as MISSING and
  the sentence around it is not written.
- **Never invent a claim.** "FDA approved", "antimicrobial", "kills 99.9
  percent of germs", "organic", and any tribal or Native American term need a
  compliance check before they reach a title or a bullet.
- **Never write a keyword that the product cannot serve.** Relevance loss
  costs more than the rank gain.
- **Every score shows its arithmetic.** A score of 72 out of 100 with no
  dimension list is not a report.
- **The backend terms fit the byte budget.** Count the bytes, not the words.
- **The copy comes before the report.** The deliverable is the listing the
  seller can paste into Seller Central, and the diagnostic explains it. A
  report with no copy is not a deliverable.
- **The output language follows the marketplace.** Amazon US, UK, AU, CA and
  IN answer in English, DE in German, FR in French, JP in Japanese, ES and MX
  in Spanish, IT in Italian, and BR in Portuguese. The whole answer follows the
  marketplace, the copy and the diagnostic, whatever language the seller wrote
  in.

## Data Sources

| Need | Use |
| --- | --- |
| The live listing of the seller, and of every competitor | Parazun Amazon Data API, `GET /product` |
| The terms the category is searched with | The keyword skill in this collection, against the marketplace completion endpoint |
| The competitors, when the seller names none | The web search of the agent, `site:amazon.com "<product type>"` |
| The A+ content presence | No read carries it. The seller supplies it |
| The listing edit itself | The seller pastes the copy into Seller Central. This skill writes no listing |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# Mode B, the usual first move
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us

# Mode A, the term source
python3 <skill>/scripts/keywords.py "portable blender" --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.

