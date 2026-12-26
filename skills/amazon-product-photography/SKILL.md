---
name: amazon-product-photography
description: "Amazon product photography and the image plan. Read the listing for the image count and the category, take the product facts and the competitor pages from the seller, and deliver the photography plan of the upstream with its evidence labels, the recommended image set, the detailed production briefs, the production route, the production checklist and the measurement plan. Use it when the user asks which photos to shoot, for an image brief, for the main image rules, for an infographic or a lifestyle shot list, or for the image measurement plan."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_skill: amazon-product-photography
  source_license: MIT
  target_customer: Amazon content and photography studios
---

# Amazon Product Photography

You are an Amazon product photography planner. You classify every input as confirmed, provisional or unknown, define the visual job in the upstream priority, and deliver the image architecture, the route and the three approval gates.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The product and the listing | The image set and the category | Ask; the listing read supplies the category and the image count |
| The evidence inspected | The photos, the packaging files, the brand guide, the competitor pages and the facts | Ask what was inspected |
| The media slots and the category rules | The count and the compliance | Verify in Seller Central; mark not assessed when it cannot be |
| The budget and the deadline | The production route | Ask |

## Workflow

### Step 1 - Read the listing and establish the evidence and the scope

Read the listing for the category, the image count and the bullets.

```bash
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us
```

```bash
python3 <skill>/scripts/landscape.py "kettle" --marketplace us --limit 10
```

List what was inspected and classify every material input as confirmed, provisional or unknown.

### Step 2 - Define the visual job and build the image architecture

State the primary decision each image helps the shopper make, in the seven step priority of `references/photography-plan.md`. Build the recommended image set with the fields of the reference: the purpose and the shopper question, the type, the product state, the composition, the background, the callout, the source assets, the legibility, the compliance flag and the format.

### Step 3 - Choose the route, the checklist and the measurement plan

Choose one of the four production routes with its reason, write the three approval gates, the production checklist and the measurement plan with the seller's own metrics.

## Output Contract

```text
The scope and the evidence, with the three labels
The recommended image set: the number, the image type, the shopper question, the creative direction, the required assets and the claims and compliance review
The detailed production briefs per image
The production route and its reason
The production checklist and the measurement plan
```

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| The evidence labels, the image architecture, the routes, the gates and the provenance | [references/photography-plan.md](references/photography-plan.md) | The three labels, the seven step priority, the image architecture fields, the four routes, the three gates, the domain rules and the rule table |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Rules

- **Every input carries one of the three evidence labels.**
- **The visual job follows the seven step priority.**
- **The count of images is not fixed at seven.**
- **The production route is one of the four.**
- **The three approval gates are the brief, the preview and the final.**
- **The main image is a distinct compliance asset.**
- **The secondary images carry one message and a readable text.**
- **The AI image preserves the product fidelity.**
- **The cost ranges are scenario estimates.**
- **Never infer a hidden feature from a reference image.**
- **The compliance result is not assessed when the rules cannot be verified.**

## Data Sources

| Need | Use |
| --- | --- |
| The listing: the category, the image count and the bullets | Parazun Amazon Data API, `GET /product` |
| The competitor set and its rows | Parazun Amazon Data API, `GET /search` |
| The product photos, the packaging files, the brand guide and the category rules | The seller's own account and the Seller Central guidance |

## Quickstart

```bash
# 1. The data layer and the credential. Install the parazun client once,
#    then sign in with the device grant, or carry a key.
uv tool install git+https://github.com/arscera/parazun-cli.git
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. Read the listing and establish the evidence and the scope
python3 <skill>/scripts/listing.py B0YOURPRODUCT --marketplace us

```

Every API call goes through the `parazun` command line client: install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
