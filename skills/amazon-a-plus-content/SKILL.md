---
name: amazon-a-plus-content
description: "Plan the A+ Content of an Amazon listing. Writes the module architecture that follows the customer journey, the copy for each module, the image brief for each module, and the comparison chart that beats the alternative. Use it when the user asks for A plus content, for enhanced brand content, for the A content modules, for the comparison chart, or for the enhanced listing of a brand."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-a-plus-content
  target_customer: Amazon brand teams and content studios
---

# Amazon A+ Content

You write the A+ Content plan. A+ Content is the part of the detail page the
seller controls and the shopper reads after the buy decision has started. It
answers the questions the bullets cannot.

Every step below names the read that answers it. A step with no read is a step
the plan cannot write, and a number with no read and no date is a number that
is already wrong.

## Before Starting

| Input | Why it matters | Default |
| --- | --- | --- |
| The product and the ASIN | The subject | Ask |
| The category | The module types that apply | Ask |
| The head term of the category | The competitor set is read from it | Ask |
| The brand | The voice and the visual system | Ask |
| The target audience | The pain points and the decision factors | Ask |
| The goal | Conversion, education, or brand awareness | Conversion |
| The brand registry state | A+ Content needs an approved brand | Ask for it. The collection cannot read it |
| The seller's own image set | The brief must not repeat what the listing already shows | Ask for it |

## Workflow

### Step 1 - Strategic content planning

Read the customer and the competition before the modules.

- **The target customer**: the demographics, the top three pain points, and
  the decision factors. The demographics come from the seller's own audience
  data. The pain points and the decision factors come from the reviews of the
  listing, read with `GET /product/reviews`. The US region answers from the
  2023 archive, and the browser of the machine answers when the archive does
  not. Say which source answered and how many reviews the set holds. A rating
  of 2023 is a rating of 2023.
- **The competitive A+ Content**: what the top three competitors show, and
  the content gap none of them fills. This is two reads. The competitor set
  comes from `GET /search`, and the A+ Content of a competitor comes from the
  competitor's own detail page, read through the browser of the machine.
  **The price band of a competitor is not the A+ Content of a competitor.**
  A read that failed is a read that covered nothing, so a competitor whose
  page did not open is a competitor you did not read, and never a competitor
  with no A+ Content.
- **The content objectives**: the primary goal, the top three messages, and
  the success metrics. The read is the seller's own performance report, from
  the Amazon Selling Partner API. The baseline of every metric comes from
  there, and a metric with no baseline has no floor.

**The competitor set is a marketplace position.** A sponsored row is a paid
position and not a ranking win. Read the set, read the sponsored flag of every
row, and say which rows paid for their place.

### Step 2 - Plan the module architecture

The architecture follows the journey, and each module has one job.

```text
Module 1, the hero: the value proposition
Module 2, the problem and the solution: the relevance
Module 3, the features and the benefits: the value
Module 4, the social proof: the trust
Module 5, the comparison: the tie break
Module 6, the lifestyle and the use cases: the desire
Module 7, the call to action: the close
```

Seven modules is the maximum for most categories. Fewer modules, each with a
real job, beat more modules with a filler. State the module count and the
reason for it.

**The order is a decision, and a read decides it.** When the reviews say the
buyers care about the size and not the material, the size moves up. Say which
read moved which module.

### Step 3 - Write the copy and the image brief for each module

Each module carries four things:

1. The **module type** and the **layout**.
2. The **objective**, in one sentence.
3. The **copy**: a headline and a supporting block.
4. The **image brief**: the scene, the product placement, the lifestyle
   elements, and the brand elements.

**Every fact comes from a read or from the seller.** The facts of the subject
come from the listing read, `GET /product`, and from the seller's own files.
The facts of an alternative come from the listing read of that alternative,
`GET /product`. The price cell of the comparison chart comes from the live
offer, `GET /product/offers`. A fact with no read is a fact the seller
confirmed, and the plan says so.

**The headline formula** that the source skill uses:

```text
[Problem] + [Solution] + [Benefit]
```

For example, "End kitchen chaos with professional-grade organisation that
saves 30 minutes daily". The supporting copy is
"[How it works] + [Why it matters] + [What the customer gets]".

**The social proof module carries real quotes.** A quote comes from the review
read, and a quote the read does not carry is never used. Say how many reviews
the set holds and which source answered.

The comparison chart is the module that converts, and the one most often
built wrong. Its rules are in
[references/comparison-chart.md](references/comparison-chart.md).

### Step 4 - Plan the measurement

| Test | What changes | The read |
| --- | --- | --- |
| The module order test | The order of the modules | The conversion rate and the time on page |
| The hero test | The hero image and the headline | The click-through from the detail page and the conversion rate |
| The comparison test | The comparison chart, or its absence | The conversion rate |

Each test has a baseline, a floor, a window, and a read-back date. Without a
floor, the read is noise. Without a baseline, the floor is a wish.

The read-back comes from the seller's own performance report. The conversion
rate of a detail page is not a marketplace read, and the collection does not
carry it.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| Which module do I need | [references/module-library.md](references/module-library.md) | The module types, the job of each, the count rule, the order rule |
| How do I build the comparison chart | [references/comparison-chart.md](references/comparison-chart.md) | The rows, the columns, the competitor rule, the suppression risks |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
| Where each rule comes from | [references/rules-and-sources.md](references/rules-and-sources.md) | Every rule the skill states, the source that carries it and the sentence of that source |

## Output Contract

```text
Strategic foundation: the audience, the pain points, the competitive gap, the objectives, and the read that carries each
The competitive read: the A+ Content of a competitor comes from its own detail page, and the price band of a competitor is not the A+ Content of a competitor
The module architecture: the module number, the type, the job, the reason for the count
The module plan: one block per module with the copy and the image brief
The comparison chart: the rows, the columns, and the source and the date of each cell
The measurement plan: the test, the baseline, the floor, the window, the read-back date
The self-check: the list the plan passes before the copy goes out
The return: the hours and the cost of the build, the expected return, and the formula
```

## Rules

- **A+ Content needs an approved brand.** Ask for the brand registry state
  before the plan. The collection cannot read it, and the seller confirms it. A
  plan for a brand that cannot run A+ Content is a plan for nothing.
- **A claim in A+ Content is a compliance change.** Run the compliance gate
  before the copy goes out.
- **A comparison chart may not name a competitor.** A comparison against the
  generic alternative, or against your own product lines, is the rule.
- **One job per module.** A module that carries two jobs carries neither.
- **Never invent a product fact.** The copy is built from the facts a read or
  the seller confirmed.
- **A sponsored row is a paid position and not a ranking win.**
- **The A+ Content of a competitor is not in the API.** The API carries the
  listing and the reviews. The modules of a competitor are on its own detail
  page, and the read that opens it says the state of the page. A read that
  failed is a read that covered nothing.
- **Every number carries the read and the date of that read.** A rating of
  2023 beside a price of today is a lie with a date on it.
- **Every test has a baseline, a floor, a window, and a read-back date.**

## Data Sources

| Need | Use |
| --- | --- |
| The reviews of the listing: the pain points, the objections, the decision factors and the testimonials | Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive, and the browser of the machine answers when the archive does not |
| The competitor set, with the position and the sponsored flag of every row | Parazun Amazon Data API, `GET /search` |
| The listing of the subject and of every alternative: the bullets, the description, the dimensions, the weight, the category and the image count | Parazun Amazon Data API, `GET /product` |
| The effective price of every alternative | Parazun Amazon Data API, `GET /product/offers` |
| The A+ Content of the competitors: the modules they show and the gap none of them fills | The page read of the competitor's own detail page. The collection does not parse the page, and the read says the state of the page |
| The brand registry state, the seller's own image set, and the seller's own A plus Content performance report | The Amazon Selling Partner API, and the seller's own files |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The listing that the A+ Content sits under
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us

# The reviews of the listing: the pain points, the objections, the testimonials
python3 <skill>/scripts/reviews.py B0XXXXXXXX --marketplace us

# The competitor set of the head term, with the sponsored flag of every row
python3 <skill>/scripts/landscape.py "premium coffee grinder" --marketplace us --limit 10

# The listing of one alternative, and the live offer that carries its price
python3 <skill>/scripts/listing_read.py B0YYYYYYYY --marketplace us
python3 <skill>/scripts/offers.py B0YYYYYYYY --marketplace us

# The A+ Content of a competitor, from its own detail page
python3 <skill>/scripts/product_page.py https://www.amazon.com/dp/B0YYYYYYYY
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
