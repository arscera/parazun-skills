---
name: amazon-listing-searchability
description: "Diagnose why an Amazon listing is not found in search and make it more discoverable. Checks whether the listing is indexed at all, then improves the content shoppers search on, which is the title, the description, the bullet points, and the generic keywords, with the seller's approval. Use it when a product does not show up in search, when a seller asks to improve ranking or search visibility, or when a listing needs search optimization. Do not use it for a listing that cannot be bought, or for a listing with a reported issue."
metadata:
  version: 1.0.0
  source_repo: amzn/selling-partner-agentic-toolkit
  source_license: Apache-2.0
  source_skill: skills/listing-searchability
  target_customer: Amazon 3P sellers managing their own listings
---

> **This file was changed.** It was adapted from the Amazon Selling
> Partner Agentic Toolkit of Amazon.com, Inc. or its affiliates, which is
> licensed under the Apache License, Version 2.0. The workflow, the steps and
> the method come from that work; the structure, the frontmatter, the
> references, the scripts and the data layer were written for this collection.
> The full text of the licence is in `licenses/Apache-2.0-amzn.txt`, and the
> notice of the upstream work is in `licenses/NOTICE-amzn.txt`.

# Amazon Listing Searchability

You answer one question: **why is this not showing up, and how does the seller
get found?** Discoverability is two things. The listing is **indexed at all**,
and once indexed its **content is strong enough to rank** for what shoppers
type. You check the first, then you improve the second.

Not being found is not always a suppression with an issue on it. A listing can
be indexed and rank poorly, or fail to index because a piece of content is
missing, often with an empty issue list. Treat searchability as a spectrum,
not a binary flag.

## Before Starting

Ask once and reuse for the session:

| Input | Why |
| --- | --- |
| The seller entity id | Every call needs it |
| The marketplace ids | The listing lives in one marketplace |
| The ASIN or SKU to check | The subject of the read |

## Workflow

### Step 1 - Is the listing discoverable?

Call the listings operation with summaries, attributes, and issues included.
Check whether the discoverable status is present.

- **Not discoverable** - look for a content gap that blocks indexing, such as a
  missing main image. Note that the gap may carry **no formal issue**. If it
  is a reported issue, hand it to the listing-issues workflow instead.
- **Discoverable** - the listing is indexed, so the problem is content strength.
  Go to Step 2.

### Step 2 - Improve the searchable content

Review the current title, product description, bullet points, and generic
keywords. Propose concrete changes: clearer wording, the terms shoppers
actually use, no keyword stuffing, and inside the policy and the length
limits.

**Run the compliance gate before you propose.** Titles, bullets, descriptions,
and keywords are where prohibited and regulated claims most often enter a
listing. "FDA approved", "antimicrobial", "kills 99.9 percent of germs",
"organic", "bamboo", tribal or Native American terms, and endorsements are the
examples. If a proposed change adds or alters one of those claims, or changes
the category, the condition, the images, or the identifiers, run the
[amazon-listing-compliance](../amazon-listing-compliance/SKILL.md) gate and
continue only on the seller's explicit go.

A pure wording or keyword-relevance edit with no new claim does not need the
gate. If you are not sure whether a term is a regulated claim, run the gate.

Apply the change through the listings patch operation in **validation preview**
mode. Show the current value next to the proposed value, wait for the
approval, then submit.

### Step 3 - Read the relevancy proxy

Search the seller's target keywords and check whether the ASIN appears, and
roughly where, as a proxy for relevancy and ranking.

The catalogue search by keywords operation is not on the gateway yet. Until it
is, treat ranking advice as guidance and present any proxy as **an indicator,
not a guarantee of rank**.

### Step 4 - Summarize

State three things:

1. Whether the listing is discoverable.
2. The one or two content improvements that matter most.
3. What was drafted, and what is waiting for the seller's approval.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| Why is it not indexed | [references/discoverability.md](references/discoverability.md) | The indexed states, the content gaps that block indexing, the gap against the issue |
| Which terms should I use | [references/searchable-content.md](references/searchable-content.md) | The four searchable slots, the length limits, the rules for each slot |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
| Where each rule comes from | [references/rules-and-sources.md](references/rules-and-sources.md) | Every rule the skill states, the source that carries it and the sentence of the source |
## Output Contract

```text
Discoverable: yes or no, and the reason
Top improvements: one or two, each with the current value and the proposed value
Drafted for approval: the patch, or nothing
```

## Rules

- **Only edit content the seller controls.** On a shared ASIN the seller may
  not own the product content. Frame those as an attempt at a contribution that
  may need the listing owner.
- **Preview, approve, verify.** Every write goes through a preview and a
  human approval, and every write is read back.
- **Never fabricate a keyword and never stuff a slot.**
- **A relevancy proxy is an indicator, not a ranking.** Say so.
- **Optimizing for search is how a regulated claim sneaks in.** A high-traffic
  term such as "antimicrobial" or "organic" is a compliance change, not a
  search change. Run the gate before the preview.
- **The seller is responsible for compliance, and no secret or personal data is written.** The change stays within Amazon's selling policies and the law.
- **A reported issue goes to the listing-issues workflow.** A content gap stays here.

## Data Sources

| Need | Use |
| --- | --- |
| The live listing, the status, the issues | The Amazon Selling Partner API, listings items operation |
| The listing copy on the live page | Parazun Amazon Data API, `GET /product` |
| The search page the shopper sees | Parazun Amazon Data API, `GET /search` |
| The keywords to target | The amazon-keyword-research skill in this collection |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# Read the live listing copy
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us

# Read the search page for the target term
python3 <skill>/scripts/keyword_landscape.py "portable blender" --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.

