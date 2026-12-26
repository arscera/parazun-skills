# The prep plan blocks, the readiness gate and the rule table

## Contents

- The evidence boundary
- The attribute triage
- The operating model
- The final readiness gate
- The output blocks
- The limitations
- Where each rule comes from

## The evidence boundary

Every finding carries one of the three classes of the upstream:

| The class | What it means |
| --- | --- |
| Confirmed | supported by the inspected evidence or the current official instruction |
| Needs verification | plausible, and it needs the Seller Central workflow or the current official source |
| Blocked | the missing information could make the prep plan unsafe or noncompliant |

**NEVER INFER A PRODUCT IS NON-HAZARDOUS, UNRESTRICTED, NON-EXPIRING OR
STANDARD-SIZE BECAUSE THE SELLER DID NOT SAY OTHERWISE.** The plan states what
was inspected: the product specification, the packaging photos, the barcode
files, the compliance documents, the Seller Central instructions, the shipment
plan, the carton labels and the provider quote.

## The attribute triage

For every SKU the plan screens the eight families of the upstream: the liquid,
gel, cream, powder, granular or aerosol content; the glass, ceramic, sharp,
fragile, crushable or leak-prone part; the apparel, textile, plush, footwear,
jewelry or exposed surface; the loose piece, set, multipack, bundle or assembly
item; the battery, electronic, magnet, chemical or dangerous-goods indicator;
the expiration, best-before, lot, serial, temperature or shelf-life control;
the adult, children, food, supplement, cosmetic, medical or other regulated
category; and the existing UPC, EAN, ISBN, Amazon barcode, Transparency code,
serial label or other scannable mark.

A positive result routes to the current product-specific requirement. **A
generic prep decision is never reused across variants** without confirming
that their attributes match.

## The operating model

| The route | The best fit | What to verify before the choice |
| --- | --- | --- |
| the self prep | a low SKU count and an in-house quality control | the labour, the equipment, the error rate and the current rules |
| the supplier prep | a stable packaging at the origin | the written specification, the sampling, the scan test and the accountability |
| the prep center or the 3PL | the import, the inspection, the relabelling, the bundling or the multi-SKU handling | the quote, the service scope, the marketplace experience and the evidence process |
| the Amazon-provided service, where available | the eligible units and the simpler handoff | the availability, the fees, the exclusions and the seller responsibility |

The cost per sellable unit comes from the quoted materials, the labour, the
freight, the service fee, the expected rework and the inspection. An unquoted
amount is labelled as an assumption.

## The final readiness gate

| The status | The meaning |
| --- | --- |
| Ready | all the required evidence and the approvals are present |
| Ready after the listed fixes | deterministic fixes remain, with an owner and a recheck |
| Hold for the Seller Central verification | the current SKU-specific instruction is missing or unclear |
| Blocked | the safety, the product, the barcode, the dangerous goods, the expiration or the shipment data is unresolved |

**THE SELLER IS NOT TOLD TO SHIP WHILE A BLOCKING ATTRIBUTE IS UNRESOLVED.**

## The output blocks

The eight blocks of the upstream plan:

1. The scope and the evidence: the marketplace, the ship-from, the SKUs and
   the quantities, the evidence inspected, the unknowns and the blocked
   decisions.
2. The SKU prep matrix: the SKU, the risk attributes, the barcode path, the
   unit prep, the required labels, the QA test and the status.
3. The detailed work instructions per SKU: identify the sellable unit, apply
   the specified preparation, apply and verify the labels, run the listed QA
   tests, capture the approval evidence.
4. The carton and shipment plan: the carton group, the SKUs and the units, the
   pack type, the dimensions and the weight, the external labels and the
   verification.
5. The responsibility matrix: the task, the owner, the evidence required, the
   due date and the approval.
6. The cost scenarios: the route, the materials, the labour or the service, the
   freight or the rework, the per-unit total and the confidence.
7. The final readiness gate: the SKU status, the shipment status, the required
   fixes, the Seller Central checks and the stop conditions.
8. The closing handoff, after the complete plan.

## The limitations

The upstream states five: the skill does not inspect a physical unit, scan a
barcode, test the packaging or approve the dangerous-goods status by itself;
the public guidance may miss an account-, SKU-, carrier- or
destination-specific instruction; the packaging, the labelling, the services,
the fees and the shipment workflows change; a prep plan does not guarantee the
receiving time, the acceptance, the sales eligibility or the freedom from the
rework fee; and the current Amazon prep guidance and the Seller Central
workflow are rechecked before shipping.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Every finding is confirmed, needs verification or blocked | the skill, Rules | the upstream, line 65 | **Confirmed:** supported by inspected evidence |
| A product is never inferred safe because the seller did not mention a risk | the skill, Rules | the upstream, line 69 | Do not infer that a product is non-hazardous |
| The eight attribute families are screened for every SKU | the skill, Rules | the upstream, line 73 | For every SKU, explicitly screen for |
| An identifier is never generated from guesswork | the skill, Rules | the upstream, line 99 | Never generate, alter, or assign identifiers from guesswork |
| The unit prep stays separate from the carton packing and the shipment | the skill, Rules | the upstream, line 118 | Keep unit prep separate from carton packing and shipment creation |
| The operating model compares the four routes with a cost per unit | the skill, Rules | the upstream, line 142 | Calculate cost per sellable unit |
| The seller is not told to ship while a blocking attribute is unresolved | the skill, Rules | the upstream, line 153 | Do not tell the seller to ship while a blocking attribute is unresolved |
| The current rules are verified in the marketplace before the sign-off | the skill, Rules | the upstream, line 157 | Verify current rules in the target marketplace |
| A shipment label, a carton label and the centre address are never reused | the skill, Rules | the upstream, line 162 | Do not reuse shipment labels, carton labels, or fulfillment-center addresses |
| No shipment is submitted and no label bought without the seller authorisation | the skill, Rules | the upstream, line 163 | Do not submit shipment plans, buy labels |
| The dimensions and the weight are the only measurements the read carries | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
