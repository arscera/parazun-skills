> **This file was changed.** It was adapted from the Amazon Selling
> Partner Agentic Toolkit of Amazon.com, Inc. or its affiliates, which is
> licensed under the Apache License, Version 2.0. The workflow, the steps and
> the method come from that work; the structure, the frontmatter, the
> references, the scripts and the data layer were written for this collection.
> The full text of the licence is in `licenses/Apache-2.0-amzn.txt`, and the
> notice of the upstream work is in `licenses/NOTICE-amzn.txt`.

# The Seller Questions

One grouped question, in multiple choice, carrying every fact that no API can
answer.

## Why one question

The Seller Assistant costs several round trips. A question the seller can
answer in one message costs none. The questions that the map already settles
are not asked at all.

## The facts only the seller holds

| The fact | The question | The answer shape |
| --- | --- | --- |
| The manufacturer | Who manufactures this product? | The name and the address |
| The country of origin | Where was it made? | The country and the city |
| The test report | Do you hold a test report or a certificate for this product? | Yes or no, and the document |
| The certificate | Which certificate, and who issued it? | The name, the number, and the date |
| The label | What does the product label say? | The label text |
| The ingredients | What are the ingredients or the materials? | The list |
| The invoice | Do you hold the purchase invoice for this stock? | Yes or no |
| The brand authorisation | Do you hold the authorisation to sell this brand? | Yes or no |
| The intended use | What is the product intended for? | The use |
| The age grading | What age group is the product for? | The band |
| The battery | Does the product have a battery, and what kind? | Yes or no, and the chemistry |
| The GTIN | What is the GTIN, the UPC, or the EAN? | The number |

## The format

Use multiple choice, and let the seller answer in shorthand.

```text
Before the listing can go live, I need six facts. Answer like "1b 2a 3c".

1. Who manufactures the product?
   a. The seller itself
   b. A named manufacturer, and the address
   c. A reseller, and the reseller is unknown

2. Do you hold a test report for this product?
   a. Yes, and it is in the documents
   b. No, and none is required in this category
   c. No, and one is required

3. What age group is the product for?
   a. A general audience
   b. Children, and the band is stated
   c. It is not for children

4. Do you hold the authorisation to sell this brand?
   a. Yes
   b. No, and it is a generic product
   c. I do not know

5. Which country did it ship from?
   a. The country of manufacture
   b. A different country
   c. It depends on the batch

6. Where is the invoice for this stock?
   a. I have it
   b. The supplier can supply it
   c. I do not have it
```

## The rules

- **Ask only what the map leaves open.** A category with no regulated family
  needs no certificate question.
- **Never ask for a fact the account read already holds.** The account check
  runs before the question.
- **Never ask for a document itself in the message.** Ask whether it exists.
- **One message.** Not one question per turn.
- **A missing answer is a gate.** An unanswered question about a required
  document is an unmet requirement, not a low priority.
