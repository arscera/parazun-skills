# The Market Gates

The checks that decide whether a marketplace can be entered at all. They run
before any score.

## The gate list

| The gate | The question | The evidence |
| --- | --- | --- |
| The product eligibility | Is the product allowed in this marketplace? | The restricted product list and the category rules |
| The safety and the labelling | Does the product need a test, a certificate, or a local language label? | The regulatory map, and the certificate the seller holds |
| The restricted families | Is it a battery, a chemical, a cosmetic, a food, a medical, a children's, or a radio device? | The product record |
| The dangerous goods | Does the shipment carry a dangerous good, and can the freight handle it? | The transport documentation |
| The trademark | Can the brand be sold in this market? | The trademark position and the brand authorisation |
| The brand authorisation | Does the seller hold the authorisation to sell this brand? | The authorisation document |
| The importer of record | Who is the importer, and is one appointed? | The plan |
| The customs and the tax | Is the tax registered, and is the invoicing right? | The tax registration |
| The producer responsibility | Is the packaging or the electrical registration done? | The registration |
| The fulfilment route | Can the product reach the customer in this market? | The route and the returns |
| The returns handling | Where does the return go, and who pays? | The policy |
| The account readiness | Are the identity, the banking, and the payout ready? | The account state |

## The hold for verification rule

**An open legal or compliance question is not a negative conclusion.** It is
a hold.

| The state | When it applies | What it means |
| --- | --- | --- |
| Met | The evidence settles it | The market can be scored |
| Unmet | The evidence shows the market cannot be entered | The market is out |
| Hold for verification | The answer can change the feasibility, and the evidence is not in hand | The market is not scored, and the question is named |

**A hold is a question with an owner and a date.** "The VAT registration for
the local entity" is a question. "The market is risky" is not.

## The cost order

| The order | The gate | The cost |
| --- | --- | --- |
| 1 | The product eligibility and the restricted families | A cheap read |
| 2 | The trademark and the brand authorisation | A cheap read |
| 3 | The account readiness | A cheap read |
| 4 | The fulfilment route | A cheap read |
| 5 | The tax, the customs, and the producer responsibility | A professional question |
| 6 | The safety and the labelling | A document question |

**Never pay for the professional answer on a market the cheap reads already
ruled out.** The order stops the flow early.

## The report of a gate

```text
The market | the gate | the state | the evidence | the owner | the date
```

A gate with no owner and no date stays open. A gate with an owner and a date
is a task.
