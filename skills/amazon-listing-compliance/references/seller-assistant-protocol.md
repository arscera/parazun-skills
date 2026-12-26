> **This file was changed.** It was adapted from the Amazon Selling
> Partner Agentic Toolkit of Amazon.com, Inc. or its affiliates, which is
> licensed under the Apache License, Version 2.0. The workflow, the steps and
> the method come from that work; the structure, the frontmatter, the
> references, the scripts and the data layer were written for this collection.
> The full text of the licence is in `licenses/Apache-2.0-amzn.txt`, and the
> notice of the upstream work is in `licenses/NOTICE-amzn.txt`.

# The Seller Assistant Protocol

The Seller Assistant answers a seller's own question with the current Amazon
rules. The call is expensive, so it runs only when the regulatory map does not
already settle the question.

## The flow

1. **Create** the request with the seller's question, verbatim.
2. **Poll** the request until the answer is complete.
3. **Read** the answer and record it with its date.

The answer is stored as a source and quoted in the compliance checklist. A
summary of the answer is not a record of it.

## The cost

| The step | The cost |
| --- | --- |
| The create | One call |
| The polls | Three to five polls over 15 to 35 seconds |
| The read | One call |

The poll loop is what costs. The poll interval grows: about 10 to 15 seconds
before the first re-check, then roughly double each wait. Never poll in a
tight loop, and never poll past the fifth check.

## When to skip it

Skip the Seller Assistant when:

- The regulatory map settles the question.
- The cheap account reads already ruled the product out.
- The question was already answered in this session.

**Never pay for the professional answer on a product that steps 3 and 4 of the
compliance workflow already ruled out.** The cost order in the workflow
exists for this.

## The question format

The seller's question goes in verbatim. Do not paraphrase it and do not
narrow it.

```text
Do I need a safety certificate to list a stainless steel child's water bottle
with a magnetic lid on Amazon UK, and what documents do you need from me?
```

A good Seller Assistant question names the product, the marketplace, and the
document.

## The safety notes

- The connector classifies the Seller Assistant operations, including the
  poll, as destructive. The poll is still a poll, and it still needs the
  same handling.
- A refusal from the Seller Assistant is a refusal, not an empty answer. It
  is reported as a gap, and the gate stays open.
- The answer is a statement of the current Amazon rules. It is not legal
  advice, and the seller owns the compliance decision.

## The record

```text
The question, verbatim
The date
The answer, quoted
The answer's own date, if it carries one
The checklist rows it settles
```

A checklist row that rests on the Seller Assistant carries the answer as its
evidence, not a memory of the answer.
