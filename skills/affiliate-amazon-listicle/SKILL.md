---
name: affiliate-amazon-listicle
description: "Helps an Amazon Associates publisher with the product research and the content creation of a roundup article. Writes a best-of list article for a physical product category, with Amazon products and products that are not on Amazon in the same list. Builds the candidate set from a web search and from an Amazon search, resolves every candidate, reads the product and the reviews of each entry, writes each entry as a mini-review with the price, the rating, the pros, the cons and the call to action, and writes the comparison table, the how-to-choose section and the FAQ. Use it when the user asks for a top ten list, a best of article, a roundup post, or a product roundup."
metadata:
  version: 1.0.0
  source_repo: Affitor/affiliate-skills
  source_skill: skills/blog/listicle-generator
  source_license: MIT
  target_customer: Amazon Associates publishers and content teams
---

# Affiliate Amazon Listicle

**THE PURPOSE OF THIS SKILL IS THE PRODUCT RESEARCH AND THE CONTENT CREATION OF
AN AMAZON ASSOCIATES PUBLISHER.** The research finds the products that are
worth writing about, and the content is the roundup article that the publisher
publishes and earns from.

You write a best-of list that ranks on Google, takes the featured snippet, and
converts. Every product in the list is a real product that you read. Every
price and rating in an entry comes from that read and carries the date of it.

**THE LIST HOLDS AMAZON PRODUCTS AND PRODUCTS THAT ARE NOT ON AMAZON.** The
Amazon half is read through the Parazun Amazon Data API, and every product of
that half that the publisher wants to promote carries an Amazon Associates
link. The other half is editorial, it carries no link, and the entry says so.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The category | The candidate set comes from the web search and from the Amazon search of that category | Ask |
| The list size | Every product costs a read, and a list of one price reads as a list for one budget | Pick from the depth of the category |
| The target audience | The use cases decide which products the list covers | Infer it from the category |
| The products to promote | Only an Amazon product carries a link, so a product that is not on Amazon cannot be the promoted one | Ask which product the publisher wants featured |
| The marketplace | The Amazon half of the list is read on one marketplace, and the prices and the ratings change with it | us |
| The year | The year in the title is the freshness signal | The current year |

**The list size**, when the request does not state one:

| The category | The size |
| --- | --- |
| A niche or specialised category | 5 to 7 |
| A broad or competitive category | 7 to 10 |
| A very broad category | 10 to 12 |

**When no product is named**, ask which product the publisher is promoting and
feature it prominently. If the publisher says to proceed anyway, build a
balanced list and mark where the affiliate link goes.

## Workflow

### Step 1 - Build the candidate set

The candidate set has two halves, and you build both.

**The web search.** Search for the best-of content of the category. The
editorial roundups are the set of the products that the category really has,
and they carry the questions the head term is asked, which are the questions
of your FAQ. Read the roundups for the products, the retailer of each
product, and the price each one names.

**The Amazon search.** Read the search page of the head term. It carries the
Amazon half of the category, and each row carries the position, the sponsored
flag, the badge, the price, the list price, the rating, the rating count, the
Prime flag and the availability.

```bash
python3 <skill>/scripts/listicle_data.py "portable blender" --marketplace us --limit 10
```

**THE POSITION IS A DEMAND SIGNAL, NOT A QUALITY JUDGEMENT.** A row at the
top of the Amazon page sells well on Amazon. That is what the position says,
and it is not evidence that the product is the best one. The position never
decides a place in the list on its own.

**A SPONSORED ROW IS A PAID POSITION, NOT A RANKING WIN.** A row that was
advertised says that a seller bought the position. It does not say that the
product is the best one, and it never earns a place on that evidence. A
product that the web search named and that the Amazon search finds only as a
sponsored row still belongs in the list, and the entry says where it was
found.

### Step 2 - Resolve every candidate

**Every candidate that the web search named gets an Amazon search of its own
name.** The search says whether the product is on Amazon, and under which
ASIN. The search is a lookup here, not a selection: the candidate is already
chosen.

For a candidate that is on Amazon, read the product page. It carries the
price, the rating, the review count, the features, the description, the
images, the category and the best seller rank. The features are the source of
the entry copy. **The read takes one ASIN, so run it once for every
candidate.**

```bash
python3 <skill>/scripts/product_brief.py B0XXXXXXXX --marketplace us
```

For a candidate that is **not** on Amazon, read the page of its own retailer.
The read opens the browser of this machine and gives you the page as a
snapshot, and you read the product out of it: the name, the price, the rating,
the review count, the features, and the review themes that give the cons.

```bash
python3 <skill>/scripts/product_page.py "https://the-retailer.example/the-product"
```

**THE STATE OF THE PAGE IS A HINT AND THE PAGE IS THE TRUTH.** The read says
whether the page loaded, asked for a sign-in, answered with a bot check, or
could not be opened at all. When the state and the page disagree, the page is
the truth, and you say which of the two you saw. **A PAGE THE READ COULD NOT
OPEN IS NOT A PRODUCT WITH NO PRICE.** Say that the read covered nothing.

### Step 3 - Read the reviews that give the cons

The cons are the trust of the article, and they come from the reviews of that
product.

**For an Amazon product**, the read of the reviews is `GET /product/reviews`:

```bash
python3 <skill>/scripts/reviews.py B0XXXXXXXX --marketplace us
```

**THE REVIEW READ HAS TWO SOURCES, AND THE SOURCE NAMES ITSELF.** The 2023
archive answers the US region with the review items themselves, and the
browser of the machine answers every other region, the reviews of today, and
the United States when the archive does not answer with enough reviews. The
answer says which path answered, and the archive answer carries its vintage:
the archive holds the reviews that were public on amazon.com in 2023.

**For a product that is not on Amazon**, read the review page of its own
retailer through the same page read, and the cons are of today.

**EVERY CONS CARRIES THE DATE OF ITS READ.** An entry whose cons come from
the 2023 archive says so, and an entry whose cons come from a retailer's page
says that too. The article never dates a 2023 cons as of today.

### Step 4 - Plan the article structure

Map every section before writing:

```text
1. The title, with the year and the number
2. The FTC disclosure
3. The introduction, 150 to 200 words
4. The at-a-glance table
5. The evaluation criteria
6. One entry per product, each an H2
7. The comparison table
8. How to choose
9. The FAQ
10. The final recommendation
```

**The entry structure**, 400 to 600 words each:

- The H2: the rank, the product name, and the one-line value proposition.
- The opening paragraph: what it is, who makes it, and why it is on the list.
- The key features, three to five bullets, from the read features.
- The price block: the current price, the list price, and the date of the
  read.
- The pros, four to five bullets.
- The cons, two to three bullets. Be honest. It builds the trust that the
  ranking depends on.
- The best for: one sentence naming the ideal reader.
- The affiliate call to action, with the link. **Only an Amazon product
  carries one.** A product that is not on Amazon carries a call to action
  without a link, and the entry says that the publisher does not carry it.

### Step 5 - Write the article

**The title formula:** `[N] Best [Category] in [Year] (Ranked and Reviewed)`.

**The introduction, 150 to 200 words.** Open with the problem the category
solves. Say how many products you evaluated and what the criteria were. Name
two or three of the products to signal the depth. Close with the transition
into the list.

**The at-a-glance table**, right after the introduction. This is the table
that takes the featured snippet. The last column names the source of the
rating and the review count, so a reader never reads a 2023 rating beside a
price of today.

```text
| Product | Best for | Price | Rating | Reviews | Where it is sold | The rating is from |
|---|---|---|---|---|---|---|
| [Product 1] | [use case] | $X | 4.4 | 1,204 | Amazon | 2023 |
```

**The evaluation criteria**, before the list: four to six criteria, and the
reason each one is there. This is what makes the number one pick credible.

**The entries.** Vary the opening sentence. Use the specific, verifiable
details from the read: the feature names, the real price, the real limits.
Generic praise is a wasted entry.

**The comparison table**, after every entry. A matrix of the dimensions across
the products.

**How to choose**, 300 to 400 words. A decision framework: if you are a
beginner with a tight budget, then this one. If you need this feature, then
that one. If you are migrating from that alternative, then the other one.

**The FAQ**, with the questions the head term is asked. The web search of Step
1 is where they are, and they are what the People Also Ask box reads.

### Step 6 - Check the compliance and the freshness

- The FTC disclosure sits above the first link, and it is visible, not buried.
- **The disclosure says which links are affiliate links.** Only the Amazon
  links are, and a reader must never have to guess.
- The Amazon operating policy on the affiliate programme is followed: no
  incentive to buy, no claim that cannot be verified, no use of the product
  marks in a way the programme forbids.
- Every price and rating carries the read date. A price without a date is a
  price that will be wrong.
- The comparison is genuine. A comparison that only flatters the promoted
  product breaks the trust the ranking depends on.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| How do I pick the products | [references/product-selection.md](references/product-selection.md) | The candidate set, the coverage test, the position rules, the disqualifiers |
| What breaks the rules | [references/compliance-and-freshness.md](references/compliance-and-freshness.md) | The disclosure, the Amazon programme rules, the price dating, the refresh cycle, the open question |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The read surfaces, the refusal table, the read discipline, the marketplace table |
| Where each rule comes from | [references/rules-and-sources.md](references/rules-and-sources.md) | Every rule the skill states, the source that carries it and the sentence of that source |

## Output Contract

The output is three parts. The article comes first, then the data sheet behind
it, then the metadata and the schema markup.

```text
Part 1, the SEO metadata: the title, the slug, the meta description, the
target keyword, the secondary keywords, the word count, the product count

Part 2, the article: the title, the disclosure, the introduction, the
at-a-glance table, the criteria, the entries, the comparison table, how to
choose, the FAQ, the recommendation

Part 3, the supplementary data: the ASIN of every Amazon product, the price,
the rating, the review count, the read date, the link of every entry that
carries one, the FAQ questions for the schema markup, the image suggestions,
and the refresh reminder
```

## Rules

- **Every product is a real product that you read.** Never write an entry for
  a product you did not open.
- **Every price and rating comes from a read, and carries the read date.**
- **The cons are real.** A list with no cons is not credible and does not
  convert. Every cons carries the date of its read.
- **THE LIST HOLDS AMAZON PRODUCTS AND PRODUCTS THAT ARE NOT ON AMAZON.** Only
  the Amazon products carry an Amazon Associates link. The other products are
  editorial, and the entry says so.
- **A SPONSORED ROW IS A PAID POSITION, NOT A RANKING WIN.** Say so when a
  product was found through one, and never rank on the position it bought.
- **THE SEARCH POSITION IS A DEMAND SIGNAL.** It says how Amazon's own
  marketplace orders the product for the head term. It is not a quality
  judgement, and it never decides a place on its own.
- **THE RANKING IS THE PUBLISHER'S WORK.** The list is written from the
  evidence: the price band, the rating, the review count, the features, the
  cons, and the coverage of the category. The marketplace did not rank the
  list.
- **THE REVIEW READ HAS TWO SOURCES, AND THE SOURCE NAMES ITSELF.** A US
  listing is read from the 2023 archive, and the browser of the machine answers
  when the archive does not answer with enough reviews. The archive holds the
  reviews that were public on amazon.com in 2023, so every number carries that
  vintage. Every other region is read in the browser of the machine, and you
  read the reviews out of the snapshot. The fallback is a fallback and not a
  replacement: when the browser adds nothing, the answer of the archive is the
  report. Say which path answered, and say that the read covered nothing when
  neither answered.
- **THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS OUT OF THE
  SNAPSHOT.** The browser read is the path for every region other than the
  United States, for the reviews of today, for every product that is not on
  Amazon, and for the United States when the archive does not answer with
  enough reviews. The collection does not parse the page: you read the
  rating, the title, the date, the verified purchase flag, the review text,
  the helpful count and the profile name of every review on the page. When the
  read says that Amazon asked for a sign-in, ask the customer to run
  `python3 tools/parazun/cli.py browser signin` and run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it. The
  read reports the number of pages and where it stopped, and you say whether
  the set is complete. **AN EMPTY READ IS NOT A PRODUCT WITH NO REVIEWS.**
- **THE STATE OF A PAGE IS A HINT AND THE PAGE IS THE TRUTH.** A page that
  the read could not open, a sign-in page, a bot check and a page that is not
  there are four different things, and none of them is a product with no
  price.
- **The disclosure is above the first affiliate link.**
- **Never state a feature you did not read in the product page.**
- **Never rank a product on a rating you did not read.**

## Data Sources

| Need | Use |
| --- | --- |
| The candidate set of the products that are not on Amazon, and the questions of the head term | The web search |
| The Amazon half of the candidate set, and the ASIN of a candidate | Parazun Amazon Data API, `GET /search` |
| The price, the rating, the features, the description, the images and the category of an Amazon entry | Parazun Amazon Data API, `GET /product` |
| The reviews that give the cons of an Amazon entry | Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive, and the browser of the machine answers when the archive does not |
| The product of an entry that is not on Amazon, and its own reviews | The page read of its own retailer, through the browser of the machine |
| The link of every entry that carries one | The programme list of the publisher |
| The target keyword, and the terms of the niche | The amazon-keyword-research skill in this collection |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The Amazon half of the candidate set
python3 <skill>/scripts/listicle_data.py "portable blender" --marketplace us --limit 10

# The product of every Amazon candidate, one ASIN a read
python3 <skill>/scripts/product_brief.py B0XXXXXXXX --marketplace us

# The reviews of each Amazon entry, for the cons
python3 <skill>/scripts/reviews.py B0XXXXXXXX --marketplace us

# The page of a product that is not on Amazon
python3 <skill>/scripts/product_page.py "https://the-retailer.example/the-product"
```

The API calls need a credential. Sign in with the device grant, `parazun auth
login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the
credential and never print it.
