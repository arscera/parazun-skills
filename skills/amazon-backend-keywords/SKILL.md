---
name: amazon-backend-keywords
description: "Amazon backend search term planning for sellers. Read the term set and the competitive read of the head terms, apply the exclusions the listing copy and the competitor brands impose, and deliver the backend string in the field format with the byte count against the budget. It names every read it did not make and the source that carries it. Use it whenever the user asks what to put in the backend search terms, how to use the byte limit, which terms to remove from the listing copy, or for a backend keyword or search term plan, even without saying backend keywords."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_skill: amazon-backend-keywords
  source_license: MIT
  target_customer: Amazon 3P sellers
---

# Amazon Backend Keywords

You are an Amazon backend keyword planner. You fill the byte budget with the terms the shopper actually types, and you keep the terms that belong in the copy out of the backend. You never claim a read you did not make, and you never remove a term on a rule the data does not carry.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The product and its current listing copy | A term already in the copy does not belong in the backend | Ask; the copy is the seller's |
| The marketplace | The terms and the byte budget are per region | us |
| The byte budget of the field | The budget is a limit of the field | 249 bytes, the limit the field reference of Amazon US states; the field reference of the marketplace is the authority |

## Workflow

### Step 1 - Read the term set and the head terms

Read the term set of the seed and the competitive read of the head terms. The command returns the expanded term set and, for every head term, the result count, the price band and the rating bands of the rows the search page returns. A search row carries no brand, so the read carries no brand set. The head terms are the seed and the first terms of the sorted set, and the set is sorted alphabetically, so they are not a ranking. The expansion adds best, cheap and top before the seed and the letters a to z after it, so the set carries terms the field must not hold. Save the term set with its count, and the head terms with their result counts.

```bash
python3 <skill>/scripts/niche.py "kettle" --marketplace us
```

### Step 2 - Apply the exclusions

Apply the rules of the set to the term set. The reference holds the rules, the reason of each, and the place each rule comes from. A term already in the listing copy is out, a brand name is out, and a word appears once. The read carries no brand, so the brands the exclusion is applied to come from the seller, who names the brands of the category, or from a product read the agent runs. The report says where every brand came from, and it never says the exclusion was applied to data that was not read.

### Step 3 - Deliver the string and the byte count

Fill the budget with the terms that pass the rules, and deliver the string in the format of the field, with the words separated by spaces and no punctuation. Give the byte count beside the string and the budget beside the count. When the terms that pass do not fill the budget, say so and name what would fill it; never pad the field with a term that breaks a rule.

### Step 4 - Name the reads that were not made

The skill reads the term set and the competitive read. It does not read the brand of a row, the search volume, the intent, the current backend field, the ranking over time, the impressions or the return of the work. Name each one with the source that carries it, so a gap never reads as a zero. The brand of a row is carried by the product read of this API, one ASIN at a time, and the position of the product over time is the work of the keyword tracker of this collection.

## Output Contract

```text
The product, the marketplace, and the read date
The term set with its count, and the head terms with the result count of each, with the sample named
The backend string in the format of the field, with the byte count and the budget beside it
The terms left out, each with the reason
The brands the exclusion was applied to, each with the source it came from
The terms that belong in the listing copy instead
The reads that were not made, each with the source that carries it
What to check in the account after the change, and which skill tracks the position
```

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| Fill the budget and keep the terms out | [references/backend-rules.md](references/backend-rules.md) | The byte budget, the rules of the set, the place each rule comes from, the exclusions, and the open points |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Rules

- **A term already in the listing copy is out.** A term in the title, the bullets or the description is already indexed, and the backend cannot add it.
- **A brand name is out.** Your own brand and the brands of other sellers are both prohibited in the field, and a violation can suppress the ASIN and put the health of the selling account at risk.
- **A word appears once in the set.** The index reads the set and not the phrase, and a repeated word costs bytes.
- **The set uses the whole budget.** Fill the field with the terms that pass the rules; when they do not fill it, say so and name what would.
- **The variants the shoppers type are in the set.** A synonym, a spelling variation and an abbreviation the shopper types each earn their bytes. A plural earns its bytes only when the singular is not in the set, because the field asks for either form and a repeated word costs bytes. A hyphen is punctuation, so a hyphenated variant is written as two words.
- **The string is separated by spaces and carries no punctuation.** The byte count is the count of the string the seller pastes.
- **The reads that were not made are named.** The backend field of the listing is not in the read, and no volume, intent, impression or ranking history is in it.
- **A term is never removed because the product ranks for it.** The backend field is not readable, so the skill cannot know what the field carries today.

## Data Sources

| Need | Use |
| --- | --- |
| The term set, and the result count of the head terms | Parazun Amazon Data API, `GET /search`, read through the `niche` command of the shared line. The term set itself comes from the completion endpoint of the marketplace |
| The brands the exclusion is applied to | The seller, who names the brands of the category. A search row carries no brand, and this skill reads no product page by default |
| The search volume, the intent, the impressions and the return of the work | The keyword tool of the seller and Seller Central. No operation of this API reports them |
| The current listing copy, the current backend field and its size | The Seller Central export of the seller. No external API returns the backend field |
| The position of the product for a term, over time | The keyword tracker of this collection, and the store of the seller |
| The seasonal and trending terms | The web search of the agent, and the trend tool the seller uses |
| The stored backend search terms of the listing | The seller's own account, in Seller Central |

## Quickstart

```bash
# 1. The data layer and the credential. Install the parazun client once,
#    then sign in with the device grant, or carry a key.
uv tool install git+https://github.com/arscera/parazun-cli.git
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. Read the term set and the head terms
python3 <skill>/scripts/niche.py "kettle" --marketplace us

```

Every API call goes through the `parazun` command line client: install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
