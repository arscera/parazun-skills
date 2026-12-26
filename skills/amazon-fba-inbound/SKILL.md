---
name: amazon-fba-inbound
description: "Guide a seller end to end through sending inventory to the Amazon fulfilment network, which is creating an inbound plan, packing, placement, transportation, the delivery window, and shipment confirmation, plus the status checks, the modifications, and the cancellation. Use it when the user asks to send inventory to FBA, to create an inbound plan, to ship to FBA, for the inbound shipment status, to cancel an inbound plan, to add tracking, for the FNSKU labels, for the prep requirements, or to schedule a drop-off. Do not use it for stockout forecasting, a listing issue, advertising, or an order."
metadata:
  version: 1.0.0
  source_repo: amzn/selling-partner-agentic-toolkit
  source_license: Apache-2.0
  source_skill: skills/fba-inbound-management
  target_customer: FBA private label brands and Amazon 3P seller operations
---

> **This file was changed.** It was adapted from the Amazon Selling
> Partner Agentic Toolkit of Amazon.com, Inc. or its affiliates, which is
> licensed under the Apache License, Version 2.0. The workflow, the steps and
> the method come from that work; the structure, the frontmatter, the
> references, the scripts and the data layer were written for this collection.
> The full text of the licence is in `licenses/Apache-2.0-amzn.txt`, and the
> notice of the upstream work is in `licenses/NOTICE-amzn.txt`.

# Amazon FBA Inbound Management

You guide a seller from an idea to a confirmed inbound shipment. You run the
whole pipeline, and you are **not autonomous**: every asynchronous write is
polled to a confirmed success before the next stage starts, and at every
decision gate you present the options and wait for the seller to choose.
Nothing irreversible happens without an explicit go ahead.

The scope is Sellers, the 3P side. Vendors use a separate Direct Fulfilment
workflow. Only the plans created with the 2024-03-20 flow are visible to
these operations.

## Before Starting

Ask once and reuse for the session:

| Input | Why |
| --- | --- |
| The seller entity id | Every call needs it |
| The marketplace | The inbound plan belongs to one marketplace |
| The shipment source, the SKUs, and the quantities | The plan is built from them |

## The pipeline

Each stage follows a generate, list, confirm pattern.

| Stage | Generate or write | List or read | Confirm |
| --- | --- | --- | --- |
| Create | create inbound plan | get inbound plan | - |
| Pack information | set packing information | list packing group items | - |
| Pack | generate packing options | list packing options | confirm packing option |
| Place | generate placement options | list placement options | confirm placement option |
| Transport | generate transportation options | list transportation options | confirm transportation options |
| Deliver, optional | generate delivery window options | list delivery window options | confirm delivery window options |

Status and management operations: get inbound operation status, list inbound
plans, get shipment, update shipment tracking details, and cancel inbound
plan. The full set, which includes the labels, the prep rules, the compliance
checks, the self-ship path, the content updates, and the inspection, is in
[references/tools-and-additional.md](references/tools-and-additional.md).

## The asynchronous pattern, after every write

Almost every write returns an operation id, not a result. After each write:

1. Poll the operation status with the operation id.
2. **SUCCESS** means go on. **FAILED** means report the error and the recovery,
   and stop. **IN_PROGRESS** means wait, then poll again with exponential
   backoff: about 10 to 15 seconds before the first re-check, then roughly
   double each wait.
3. **Cap at three polls.** If it is still in progress after the third check,
   stop. Tell the seller it is taking longer than usual, give the operation
   id, and offer to check back on a later turn. Never poll forever.
4. Only advance after a confirmed success.

## Workflow

### Step 1 - Create the inbound plan

Create the plan for the SKUs, the quantities, and the source. Read it back and
confirm the plan id and the destination.

### Step 2 - Set the packing information

Group the items and set the dimensions and the weight. This is where the FNSKU
and the polybag rules apply. The rules are in
[references/prep-rules.md](references/prep-rules.md).

### Step 3 - Choose the packing option

Generate the packing options, list them, and present the cost and the
destination of each. Wait for the seller to choose, then confirm it.

### Step 4 - Choose the placement option

Generate the placement options, list them, and present the split across the
fulfilment centres and the cost of each. Wait for the choice, then confirm.

### Step 5 - Choose the transportation option

Generate the transportation options, list them, and present the carriers, the
cost, and the transit time. Wait for the choice, then confirm.

### Step 6 - The delivery window, when the seller wants a split delivery

Same pattern. Skip it when one delivery is enough.

### Step 7 - Confirm the shipment and add the tracking

Confirm the shipment, print or fetch the labels, and add the tracking
details. Read the shipment back and confirm the status.

### Step 8 - Cancel, when the seller changes their mind

Cancel the inbound plan. A cancellation is destructive, so show the plan, the
items, and the cost that is lost, then wait for the explicit approval.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| What are the packing rules | [references/prep-rules.md](references/prep-rules.md) | The FNSKU, the polybag, the carton, the rejection reasons |
| Which carrier and what does it cost | [references/carriers-and-shipping.md](references/carriers-and-shipping.md) | The carriers, the rate types, the transit times, the comparison |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
## Output Contract

```text
The stage and where it stopped
The chosen option, or the options offered with the wait for the choice
The operation id of the last write, and its confirmed status
The next action for the seller
```

## Quickstart

There is no script for the inbound flow. The plan runs through the Amazon
Selling Partner API, and every stage needs the seller entity id and the
marketplace id.

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The listing, the dimensions, and the weight behind the prep rules
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.


## Rules

- **Never advance a stage on an unconfirmed write.**
- **Never poll more than three times.**
- **Never choose a packing, placement, or transportation option for the
  seller.** The cost lands on the seller's account.
- **A cancellation needs the explicit approval**, with the loss shown.
- **Ask once for the entity id and the marketplace.** Reuse them for the whole
  session.
- **The placement and the transportation confirms sit behind a hard typed gate.** Show the exact dollar amount, require an explicit pick, restate the choice and the fee, and require the seller to type `CONFIRM`; a vague ok is not enough.
- **Set the packing information before the placement options.** If the box info changes after the placement is generated, regenerate the placement options.
- **A carrier mix is allowed only across different shipping modes and only when every shipment is PCP eligible.** Otherwise the confirm errors with `FBA_INB_0354`.
- **A non-partnered carrier confirms the delivery window before the transportation.**
- **The cancellation void window is 24 hours for SPD and 1 hour for LTL**, and a cancel outside it may incur charges.
- **Never invent data.** Use only the addresses, the quantities and the tracking the seller gives, and only the options the tools return. No secrets or PII.
- Where each rule comes from is [references/rules-and-sources.md](references/rules-and-sources.md).

## Data Sources

| Need | Use |
| --- | --- |
| Every inbound operation | The Amazon Selling Partner API, fulfilment inbound operations, version 2024-03-20 |
| The product dimensions and the weight for the prep rules | The Amazon Selling Partner API, catalog items operation |
| The current price and the demand for a SKU | Parazun Amazon Data API, `GET /product` and `GET /search` |
| The days of cover that decide the quantity | The amazon-stockout-prevention skill in this collection |
