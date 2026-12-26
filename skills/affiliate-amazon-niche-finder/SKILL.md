---
name: affiliate-amazon-niche-finder
description: "Finds the niche an Amazon Associates publisher can be the only voice in. Crosses two domains the publisher knows, generates the intersection niches, reads the competition for each phrase and the demand behind it with a web search, validates the winner against the live Amazon data, scores the five factors on the reads that answer them, and maps the content roadmap. Use it when the user wants a blue ocean niche, says find my niche, wants a niche nobody covers, is stuck in a crowded niche, or wants the intersection niche to publish Amazon content in."
metadata:
  version: 1.1.0
  source_repo: Affitor/affiliate-skills
  source_license: MIT
  source_skill: skills/research/monopoly-niche-finder
  target_customer: Amazon Associates publishers and content teams
---

# Affiliate Amazon Niche Finder

**THE PURPOSE OF THIS SKILL IS THE NICHE AN AMAZON ASSOCIATES PUBLISHER CAN
OWN.** It finds the intersection niche where the publisher is the only voice,
and it finds it with the reads that answered the question upstream: the
competition for the phrase, the demand behind it, and the programmes that pay
for it.

You find the intersection niche where the publisher can be the only voice.
The lens is Thiel's: instead of fighting for share in a crowded category, cross
two domains and own the intersection.

**THE AMAZON READ IS THE VALIDATION OF THE WINNER, NOT THE MEASUREMENT OF THE
COMPETITION.** The marketplace carries the products, their price band and
their rating counts. The competition is the number of other people who
already cover the phrase, and that is a web read. A niche with six thousand
products and three articles about it is a blue ocean, and the skill has to be
able to say so.

## Before Starting

| Input | Required | Default |
| --- | --- | --- |
| Domain 1, the expertise or the interest | No | Ask about the work, the experience, and the hobbies |
| Domain 2, the second domain to cross with | No | Suggest three to five complementary domains |
| The existing audience | No | None |
| The programme list of the publisher | No | Ask for the programmes the publisher publishes from, and the rate of each. The Amazon Associates programme is the default |
| The marketplace | No | `us` |

When no domain is given, ask about the expertise, the work, and the hobbies.
When one domain is given, suggest three to five complementary domains to cross
with. When two are given, go straight to Step 2.

## Workflow

### Step 1 - Identify the domains

Ask for the expertise, the work experience, and the hobbies. Ask about the
audience if there is one. Suggest three to five domain pairs from the profile.

When the two domains are too similar, say so. "These are in the same space.
Try crossing with something unexpected. The magic is in unlikely
combinations."

### Step 2 - Generate the intersection niches

For each domain pair, generate three to five intersection niches, written as:

```text
[Domain 1] x [Domain 2] = [Intersection Niche]
```

Test each one against four gates:

| Gate | The question |
| --- | --- |
| Specificity | Is this specific enough that you could be the number one resource? |
| Size | Is the audience large enough to monetise? At least ten thousand potential monthly searches |
| Passion | Could the publisher make fifty pieces about this without burning out? |
| Monetisation | Do affiliate programmes exist in this space? |

**A GATE THAT FAILS IS NOT A GATE THAT IS WAITING.** A niche that passes
three is not a winner, and the report says which one it failed.

### Step 3 - Validate with data

This is the upstream's step, and its three reads are web reads. **They are the
agent's own web search.** The collection holds no search service and no
credential for one, and a skill is an instruction to an agent.

For each candidate niche:

1. A web search for `"[intersection niche]" site:reddit.com`. Are people
   asking about this? The demand behind the phrase, and the community that
   carries it. It answers the Size gate and the audience factor. **Report the
   number the search gave you, and say which search gave it.**
2. A web search for `"[intersection niche]" blog`. How many dedicated
   resources exist for the phrase? Fewer is better. It answers the monopoly
   factor. **This is the competition for the publisher's attention. It is not
   the number of products the marketplace stocks.**
3. A web search for `"[intersection niche]" affiliate program`. Do programmes
   pay for this niche? It answers the Monetisation gate and the monetisation
   factor.
4. Read the top ten results of that second search. If big brands own them,
   narrow further. If the content is thin, it is an opportunity.

**NARROW FURTHER AND WIDEN ARE TWO RULES.** Narrow further when the top ten
results are crowded. A niche that is too narrow gets widened, and the report
names the wider phrase and the second read of its competition.

**NEVER INVENT A SEARCH VOLUME.** The search volume is a number a named source
measured. If no source gave you one, the report says that the volume is
unknown, and it does not carry the audience factor on its own.

**WHEN THE WEB SEARCH IS NOT AVAILABLE**, the report says so, the score is
marked as incomplete, and the marketplace read of Step 4 is still reported.

**WHEN THE PROMPT NAMES NO NICHE PHRASE**, the demand is not skipped: the
phrase is MISSING, say so, and read the demand of the candidate phrase the
marketplace read of Step 4 uses. Name that phrase and the search that read
it, say that the read is not the demand of the niche the prompt named, and say
that the demand of the niche the prompt named is MISSING.

### Step 4 - Validate the winner against the marketplace

This step is the collection's addition to the upstream, and it answers one
question: **what would the publisher write about, and what does it cost the
reader?**

```bash
python3 <skill>/scripts/niche_scan.py "portable blender for small kitchens" --marketplace us --limit 10
```

The command prints the count Amazon reports, the number of products on the
page, the size of the sample it used, the price band, the median rating, the
median rating count, and the table of the sample.

Then read the reviews of the top result of the sample. The read gives you the
review items, and you read the complaints out of them: the rating, the title,
the date, the verified purchase flag, the review text, the helpful count and
the profile name. The complaints in the reviews are the article angles, and
the gap between the reviews and the listing is the gap the publisher fills.

```bash
python3 <skill>/scripts/review_scan.py B0XXXXXXXX --marketplace us --sort-by recent
```

**THE REVIEW READ HAS TWO SOURCES, AND THE SOURCE NAMES ITSELF.** A US
LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE ANSWERS
WHEN THE ARCHIVE DOES NOT. The read of a US listing goes to the Parazun
Amazon Data API, `GET /product/reviews`, and the answer comes from the Amazon
Reviews 2023 archive: the review items themselves, the number of reviews in
the set, the rating histogram, and the sort and the filters working. **The
archive holds the reviews that were public on amazon.com in 2023, so every
number carries that vintage.** **WHEN THE ARCHIVE DOES NOT ANSWER WITH ENOUGH
REVIEWS**, the archive does not hold the product, or it holds fewer than the
read asked for, **THE READ FALLS BACK TO THE BROWSER OF THE MACHINE**, which
is the customer's own session and carries the reviews of today. **THE FALLBACK
IS A FALLBACK AND NOT A REPLACEMENT:** when the browser adds nothing, the
answer of the archive is the report. Say which path answered, and say that
the read covered nothing when neither answered. Every other region is read in
the browser of the machine, and you read the reviews out of the snapshot.

**AN EMPTY READ IS NOT A PRODUCT WITH NO REVIEWS.** The read reports the
number of pages and where it stopped, and you say whether the set is
complete. A read that covered no review says that it covered nothing. Never
report no reviews, no complaints or a clean set from an empty read.

### Step 5 - Score and rank

Each factor names the read that answers it. **THE MARKETPLACE DOES NOT SCORE
ANY FACTOR.** It scores nothing, and the reason is in Step 3: a product count
is not a count of publishers.

| Factor | Weight | The score | The read |
| --- | --- | --- | --- |
| The monopoly potential | 30 percent | 1 to 10 | how few dedicated resources the web search of Step 3 found |
| The monetisation | 25 percent | 1 to 10 | the quality of the programmes that pay for the niche, from the web search and from the programme list of the publisher |
| The audience size | 20 percent | 1 to 10 | the demand and the community size the web search of Step 3 measured |
| The fit | 15 percent | 1 to 10 | the expertise and the passion |
| The content potential | 10 percent | 1 to 10 | whether fifty pieces can be made |

```text
the total = the five scores, each weighted, out of 100
```

**ONE NUMBER NEVER CARRIES TWO FACTORS.** The monopoly potential and the
audience size are two different reads, and a factor that has no read of its
own is not scored.

### Step 6 - Deep dive the winner

1. Map ten to fifteen topics the publisher can cover.
2. Name the programmes that fit, from the programme list of the publisher,
   with the rate of each.
3. Describe the ideal reader.
4. Suggest the first three pieces of content.

### Step 7 - Self validate

Check the boxes before the report:

- The top niche has genuinely low competition, and the web search shows it.
- Affiliate programmes exist for this niche.
- The content topics are specific, not generic.
- The niche is narrow enough to own and wide enough to sustain.
- The marketplace stocks the niche, and the report says what it stocks.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| How do you read the marketplace of a niche | [references/amazon-validation.md](references/amazon-validation.md) | The Amazon read of a niche: the count, the sample, the price band, the rating count band, the review themes |
| How do you score and map the roadmap | [references/scoring-and-roadmap.md](references/scoring-and-roadmap.md) | The five factors, the read of each, the weights, the roadmap format |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
| Where each rule comes from | [references/rules-and-sources.md](references/rules-and-sources.md) | Every rule the skill states, the source that carries it and the sentence of that source |

## Output Contract

```text
The domains
The intersection niches evaluated: a table with the five scores and the total
The winner, and why it is a monopoly niche
The competition check: the dedicated resources the web search found, why they are not enough, and the statement that the product count of the marketplace is not the competition for the publisher's voice
The widening, when a niche is too narrow: the named wider phrase and the second read of its competition
The audience size: the demand the web search measured, and which search measured it
The affiliate programmes that fit, with the rate and the source of the rate
The marketplace read of the winner: the products on the page, the sample, the price band, the median rating and the median rating count of the sample, and the count Amazon reports with its ceiling
The article angles, taken from the complaints of the top result, with the source and the date of that read
The ideal reader
The content roadmap: the first three pieces and the total
The chain: this skill, the stage, the time of the read, and the skills that consume the niche
```

## Rules

- **THE WEB READS ANSWER THE COMPETITION, THE DEMAND AND THE PROGRAMMES.** The
  Amazon read answers the products, the price and the rating counts. A factor
  that names the marketplace read is a defect.
- **NEVER SCORE THE MONOPOLY POTENTIAL FROM A PRODUCT COUNT.** The competition
  is the number of other people who already cover the phrase.
- **NEVER INVENT A SEARCH VOLUME.** Report the demand a named source
  measured, and name the source. The Amazon read gives the result count, the
  price band and the rating count. Report those.
- **THE SAMPLE IS PART OF THE CLAIM.** The price band and the rating count
  band cover the products the command prints, and the command prints the size
  of that sample. A band over a page the reader never sees is not a band of
  the niche.
- **THE COUNT AMAZON REPORTS IS CAPPED AT 1,000 ON THE PAGE.** A count of
  1,000 means 1,000 or more. The count is a direction, not a market size, and
  the skill does not put a band table on it.
- **A NICHE WITH NO PROGRAMME IS A CONTENT NICHE, NOT A MONEY NICHE.** Say
  which one it is, and name the source of every rate.
- **THE FOUR GATES ALL RUN.** A niche that passes three is not a winner.
- **A NICHE THAT IS TOO NARROW GETS WIDENED**, and the report says so.
- **A READ THAT FAILS IS A STATE, NOT AN EMPTY ANSWER.** Report the source,
  the number of items in the set, the number of pages and whether the set is
  complete. An empty read is not a product with no reviews.
- **THE READS COME BEFORE THE ANSWER.** The report prints the web reads of
  Step 3, the marketplace read of Step 4 and the review read, with the search
  or the command each one came from, before it prints the answer it gives.

## Data Sources

| Need | Use |
| --- | --- |
| The demand for the phrase, and the community that carries it | The web search of the agent |
| The competition for the publisher's attention, and the owner of the top ten results | The web search of the agent |
| The affiliate programmes of the niche | The web search of the agent |
| The programmes the publisher publishes from, and their rates | The programme list of the publisher, asked for in the inputs |
| The product inventory of the niche, the price band, the rating band and the median rating count | Parazun Amazon Data API, `GET /search` |
| The reviews that hold the article angles | Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive, and the browser of the machine answers when the archive does not |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The Amazon read of a candidate niche
python3 <skill>/scripts/niche_scan.py "portable blender for small kitchens" --marketplace us --limit 10

# The reviews of the top result of the niche
python3 <skill>/scripts/review_scan.py B0XXXXXXXX --marketplace us --sort-by recent
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
