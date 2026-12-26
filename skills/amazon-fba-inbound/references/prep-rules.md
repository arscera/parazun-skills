# The FBA Prep Rules

The rules that decide whether a fulfilment centre accepts the shipment. A
rejection costs a re-label, a re-pack, and the storage time.

## The FNSKU

Every unit carries the Amazon barcode. The label goes on the outside of the
package, in a scannable position, with nothing over it.

| The rule | The rejection |
| --- | --- |
| One label per unit, on the outside | The shipment cannot be scanned |
| The label is flat and unobstructed | The unit cannot be scanned |
| The label is the Amazon label for that SKU | The unit is sent to the wrong place |
| The label is not covered by tape or a wrapper | The unit cannot be scanned |
| The label is not on the product itself | The unit is repackaged |

## The polybag

A bag is needed when the product is a consumable, a sharp, a small, or a
liquid, or when the product could be confused with another.

| The rule | The detail |
| --- | --- |
| The bag is sealed | An open bag is a leakage and a contamination risk |
| The bag is large enough for the product | A bag that is too small tears |
| The bag is clear | A tinted bag hides the product at the check |
| The bag has the suffocation warning | A bag over 5 inches needs the warning |
| The bag has the barcode outside | The same rule as the FNSKU |

## The carton

| The rule | The detail |
| --- | --- |
| The boxes are strong enough for the weight | A weak box is a damage rejection |
| The carton is larger than the unit | A carton exactly the size of the unit is a handling rejection |
| The box is not over 50 pounds, unless the box is marked heavier | The weight limit needs the marking |
| No box over 108 inches, unless it is marked oversized | The size limit needs the marking |
| The units are packed tightly, with no movement | A loose unit is a damage rejection |
| The carton is labelled with the shipment and the seller | The label is the routing |

## The dimensions and the weight

The dimensions and the weight on the shipment decide the fee. A wrong
dimension is the most common overpayment.

- Measure the packed carton, not the product.
- Measure to the nearest tenth of an inch.
- Round the weight up, never down.
- A heavy item in a light box still pays the dimensional weight, so balance
  the box against the item.

## The rejection reasons to check before the shipment leaves

1. The FNSKU is missing, wrong, or covered.
2. The polybag is missing where one is required, or is unsealed.
3. The carton is too small, too weak, or too heavy.
4. The dimensions on the shipment are wrong.
5. The product is not the product in the shipment plan.
6. The item is restricted in the destination marketplace and the seller is
   not approved.

Check 1 to 6 before the plan is confirmed. A rejection after the shipment
arrives is paid for twice.

## The source of the dimensions

The product dimensions come from the product record. The packed dimensions
come from the packer. The two are different numbers, and the fee uses the
packed one.
