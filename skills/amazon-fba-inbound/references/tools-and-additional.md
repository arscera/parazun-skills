> **This file was changed.** It was adapted from the Amazon Selling
> Partner Agentic Toolkit of Amazon.com, Inc. or its affiliates, which is
> licensed under the Apache License, Version 2.0. The workflow, the steps and
> the method come from that work; the structure, the frontmatter, the
> references, the scripts and the data layer were written for this collection.
> The full text of the licence is in `licenses/Apache-2.0-amzn.txt`, and the
> notice of the upstream work is in `licenses/NOTICE-amzn.txt`.

# The Inbound Operations

Every operation of the fulfilment inbound flow, with the stage it belongs to.
The stage order is the pipeline order, and a stage never starts before the
previous one is confirmed.

## The pipeline stages

| The stage | The generate or write operation | The list or read operation | The confirm operation |
| --- | --- | --- | --- |
| Create | create inbound plan | get inbound plan | - |
| Pack information | set packing information | list packing group items | - |
| Pack | generate packing options | list packing options | confirm packing option |
| Place | generate placement options | list placement options | confirm placement option |
| Transport | generate transportation options | list transportation options | confirm transportation options |
| Deliver, optional | generate delivery window options | list delivery window options | confirm delivery window options |

## The status and the management operations

| The operation | What it does |
| --- | --- |
| get inbound operation status | The poll after every write |
| list inbound plans | The plan list, with the states |
| get shipment | The shipment detail, with the labels and the items |
| update shipment tracking details | Adds or changes the tracking |
| cancel inbound plan | The destructive one. It needs the explicit approval |
| get labels | The carton and the item labels |

## The additional operations

| The operation | What it does |
| --- | --- |
| Get the prep requirements | The rules the shipment has to meet |
| Get the labels | The FNSKU labels for the units |
| Get the compliance information | The restricted and the dangerous goods checks |
| Get the self ship options | The shipment where the seller is the carrier |
| Update the content | The shipment name, the destination, and the remarks |
| Get the inspection details | The inspection status of a received shipment |
| Get the estimated arrival | The arrival date, for the stock cover |

## The identifiers every call needs

| The identifier | What it is | Where it comes from |
| --- | --- | --- |
| The entity id | The seller's merchant id | The session account context. Ask once |
| The marketplace id | The marketplace of the plan | The session account context. Ask once |
| The shipment id | The shipment | The create step, or the plan list |
| The operation id | The asynchronous operation | Every write that returns one |

## The state of a plan

| The state | The reading | The next step |
| --- | --- | --- |
| The plan is created, with no items | The plan is empty | Set the packing information |
| The packing options are generated | The seller has to choose | Present the options and wait |
| The packing is confirmed | The plan is packed | Generate the placement options |
| The placement is confirmed | The plan has a destination | Generate the transportation options |
| The transportation is confirmed | The plan has a carrier | Confirm the shipment, or add the delivery window |
| The shipment is confirmed | The plan is shipped | Add the tracking |
| The plan is cancelled | The plan is over | Nothing |

## The rules

- **The operation id is polled after every write.** The status is never
  assumed.
- **The poll is capped at three.** An operation still in progress after the
  third check is reported with its operation id, and the check is offered for
  a later turn.
- **A failed operation stops the pipeline.** The error and the recovery are
  reported.
- **A destructive operation needs the explicit approval**, with the loss
  shown.
- **The seller id and the entity id are different identifiers.** Never reuse
  one as the other.
