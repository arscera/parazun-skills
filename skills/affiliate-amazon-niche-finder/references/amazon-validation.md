# The Amazon Validation of a Niche

The step that says what the publisher would write about, and what it costs the
reader. A niche that the marketplace does not stock is not a niche.

**THIS READ DOES NOT MEASURE THE COMPETITION.** It measures the products. The
competition for the publisher's voice is the number of other people who
already cover the phrase, and that is a web read of Step 3.

## What the command prints

```bash
python3 <skill>/scripts/niche_scan.py "portable blender for small kitchens" --marketplace us --limit 10
```

| The line | What it is |
| --- | --- |
| Total results | The count Amazon reports. It is the real total when the page carries it, and the count Amazon displays otherwise. Amazon caps the count it displays at 1,000, so a count of 1,000 means 1,000 or more |
| Products on the page | The number of products the answer carried |
| Sample | The number of products the bands below cover, and they are the products of the table |
| Price band | The low, the median and the high price of the sample |
| Median rating | The median average rating of the sample |
| Median rating count | The median number of ratings of the sample |
| The table | The sample itself: the position, the ASIN, the price, the list price, the rating, the rating count, the Prime flag, the badge, the sponsored flag, the availability and the title |

**THE SAMPLE IS THE CLAIM.** The bands cover the products the command prints,
and the command prints the size of the sample. A band over the whole page
would measure a population the reader never sees, and the numbers beside the
table would not agree with the table.

**THE COUNT IS A DIRECTION, NOT A MARKET SIZE.** It is capped at 1,000 on the
page, and the page carries a count of ten when it carries no statistics for
the phrase at all. The report says which one it is, and the skill does not put
a band table on it.

## 1. The rating count band

The median rating count of the sample. The command's own band is low at or
under fifty, high at or over a thousand, and mid between, and this table
splits the middle.

| The median rating count | The reading |
| --- | --- |
| At or under 50 | The publisher can rank here. The top products of the niche are new |
| Over 50 to 300 | Winnable with a good article |
| Over 300 to 1,000 | Hard. The product quality and the price have to carry it |
| Over 1,000 | Closed, without a different angle |

**A LOW RATING COUNT IS NOT AN OPPORTUNITY BY ITSELF.** It can also mean the
products are new, or that the niche is thin, or that the phrase is wrong.
Read the top products of the table before you call it winnable.

## 2. The price band

The median price of the sample.

| The band | The reading |
| --- | --- |
| The median at or under 10 dollars | The commission per sale is small. The traffic has to be large |
| The median over 10 to 40 dollars | The workable band for an Amazon publisher |
| The median over 40 to 100 dollars | The strong band. One sale pays for a lot of traffic |
| The median over 100 dollars | The commission is good and the rating counts are the barrier |

**THE PRICE BAND IS NOT THE COMMISSION.** The rate of the programme is a fact
of the programme and of the category, and it comes from the programme list of
the publisher. The price band says what the reader pays, and the rate says
what the publisher earns.

## 3. The review themes

Read the reviews of the top result of the sample. They hold the article
angles and the gap between the review and the listing.

| What the reviews say | What it means for the publisher |
| --- | --- |
| The same complaint on several products | A category-wide problem. The article that names it is the only one that ranks |
| The reviews are thin and generic | The category has no content to compete with |
| The reviews are detailed and specific | The publisher has to be as detailed, or better |

## The verdict

| The reading | The verdict |
| --- | --- |
| A stocked niche, a low rating count band, and a workable price band | A candidate |
| A stocked niche and a high rating count band | A niche for a publisher with an existing audience, not for a first publisher |
| Nothing stocked and a low count | The phrase is wrong. Widen the niche and read again |
| A stocked niche and a strong rating count band | A closed niche |

**THE VERDICT IS ABOUT THE MARKETPLACE ONLY.** It says what is stocked and
how hard it is to out-rank. It says nothing about the competition for the
publisher's voice, about the demand, or about the programmes, and the report
does not let it stand in for them.

## The rules

- **Never invent a search volume.** The read gives the count, the price band
  and the rating count band. Report those.
- **Never call a niche a blue ocean on this read alone.** Read the top
  products, and read the competition with the web search of Step 3.
- **A niche with no programme is a content niche, not a money niche.** Say
  which one it is, and name the source of the rate.
- **One marketplace per read.** The niche is different in each market.
- **A read that failed is a state, not an empty niche.** Report the source,
  the number of items and whether the set is complete.
