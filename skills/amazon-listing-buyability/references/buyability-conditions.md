# The Buyability Conditions

A listing is buyable only when all three of these hold. Test them in order
and stop at the first failure.

## The three conditions

### 1. The product is complete

The required attributes of the product type are present and valid.

| The symptom | What it means |
| --- | --- |
| An error issue naming an attribute | The attribute is missing or invalid |
| No issue, and the listing is still not buyable | The product may be complete and the fault is elsewhere |

Verifying completeness fully needs the product type definitions operation,
which is not on the gateway yet. Report what the data shows.

### 2. There is a valid purchasable offer

An offer with a price, a condition, and a fulfilment path.

| The symptom | What it means |
| --- | --- |
| The offer list is empty | There is no offer. This is the fix in scope. |
| The offer has no price | The offer is not purchasable |
| The offer is for the wrong condition | The condition does not match |
| The offer belongs to another seller | The seller does not control it |

### 3. There is available inventory

| The symptom | What it means |
| --- | --- |
| The product is complete and the offer is present, yet the listing is not buyable | Out of stock |
| FBA, no fulfillable units | Route to the stockout workflow |
| FBM, the available quantity is zero | The seller updates the quantity |

**A missing issue list does not mean the listing is fine.** An out-of-stock
listing and an offer-less listing both carry no issue.

## The order of the test

```text
Is it already buyable?          -> say so and stop
Is there a valid offer?         -> the fix is in scope
Is the product complete?        -> relay it, and route a reported issue
Is there inventory?             -> relay it, and route the stock
```

The order matters. A seller with no offer and no stock has two problems, and
the offer is the one that is in scope.

## The offer shape

| Field | The rule |
| --- | --- |
| The price | A real price, above zero, and the currency of the marketplace |
| The condition | New, used, or refurbished, matching the product |
| The fulfilment channel | FBA or FBM, and the available quantity for FBM |
| The ships-from | Consistent with the seller's account, for FBM |
| The handling time | The value that sets the delivery promise |

**A price change alone does not need the compliance gate.** A condition
change does. A product data change does.

## The verification

After the offer patch is accepted, read the listing again and confirm the
buyable status came back. Acceptance is asynchronous, so the read can return
the old state for a while. Report the state you read, and the date.
