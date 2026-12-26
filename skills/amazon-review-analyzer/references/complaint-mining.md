# The Complaint Mining

How a list of complaints becomes a ranked list of defects.

## The grouping

Group the complaints by the part of the product and the moment of use, not by
the wording. "The lid came off" and "it leaks when I tip it" are the same
defect when the product has a screw-on lid.

| The moment | The group |
| --- | --- |
| On arrival | The packaging, the damage in transit, the missing part |
| On first use | The assembly, the setup, the instructions, the fit |
| In normal use | The function, the durability, the performance |
| Over time | The wear, the battery, the material ageing |
| On return | The fit, the expectation, the damage |

## The frequency reading

The frequency is a count of the reviews that carry the complaint, and the
share is that count over the reviews the read covered. The severity is the
judgement the upstream asks for (High, Medium or Low), and the impact is the
rating the reviews of the complaint carry.

| The column | What it is | Where it comes from |
| --- | --- | --- |
| Issue Category | the complaint, grouped | the reviews read |
| Frequency | the share of the sample that mentions it | the count of the reviews read |
| Severity | High, Medium or Low | the reader's judgement, with its reason |
| Impact | the rating impact | the rating of the reviews of the complaint |
| Example Quote | the words of the customer | the review read |

**THE COUNT IS NOT THE PRIORITY BY ITSELF.** A complaint in four of ten reviews
is a larger part of the sample than the same complaint in four of a hundred,
and the share is stated with the count. Always state the sample size next to
the count. "Four of ten" and "four of a hundred" are different findings.

## The priority order

1. **The safety complaints first.** A report of an injury or an electrical
   fault outranks every other complaint.
2. **The defects that break the function.** The product does not do the job.
3. **The defects that drive the returns.** The return cost is real money.
4. **The defects that make the listing wrong.** The listing promises
   something the product does not deliver. That is a copy fix, and it is
   cheap.
5. **The comfort complaints.** The lowest priority.

## The evidence rule

Every complaint carries a quote and the count. A complaint with no quote is
an inference, and it is marked as one.

```text
The complaint: the lid comes off in the dishwasher
The count: 4 of 10 reviews in the sample
The quote: "the lid popped off halfway through the cycle"
The source: the reviews read on this date, on this marketplace
```

**Never quote a review that was not read.** The quote is the evidence.

## The link to the listing

A complaint that points at the listing is a copy fix. It is the cheapest fix
in the whole set, and it is done first.

| The complaint | The listing fix |
| --- | --- |
| "It is smaller than I expected" | The size in the title, and the scale image |
| "It does not come with a charger" | The contents image, and the bullet |
| "The colour is darker" | The main image, and the colour in the title |
| "The instructions are in another language" | The bullet, and the manual |
