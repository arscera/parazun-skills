# The rank movement

## Contents

- The two ranks
- The rules of a movement
- The causes to check
- A worked example

## The two ranks

| The rank | It is a rank in | It is read from |
| --- | --- | --- |
| The best seller rank | The category | `GET /product` |
| The search position | The result set of a term | `GET /search` |

**THE TWO RANKS MOVE FOR DIFFERENT REASONS.** The search position moves with
the competition and the advertising of the sellers around the product. The
best seller rank moves with the sales of the product inside its category.
A product that holds its position and loses its category rank has lost
category demand, not search visibility.

## The rules of a movement

1. **Two reads, two dates.**
2. **The same category for the best seller rank**, and the same term and
   marketplace for the position.
3. **A movement inside a wide set is small.** A drop of three places in a
   set of 20,000 is noise; a drop of three places in a set of 300 is a
   quarter of the second page.
4. **The position that leaves the result set is a stronger event than a
   drop.** Say "left the first page".
5. **The result count travels with the position.** The count changes, and the
   band of the position changes with it.

## The causes to check

The read does not carry the cause. It carries the number, and the seller
checks the cause in the account.

| The cause | Where the seller checks it |
| --- | --- |
| The stock ran out | The inventory of the seller |
| The price moved | The price history of the seller |
| The advertising stopped | The campaigns of the seller |
| A competitor entered | The search page, on the next read |
| The rating fell | The reviews, on the next read |

## A worked example

The stored read is from the 2026-11-20 and the new read is from the
2026-11-26.

| The rank | The old value | The new value | The movement |
| --- | --- | --- | --- |
| The best seller rank | 42 in Home and Kitchen | 47 in Home and Kitchen | down five places |
| The search position | 6 of 2,400 | 6 of 2,480 | no movement |

The best seller rank moved and the search position did not. The cause to
check is the demand inside the category, and the seller checks the stock and
the price of the account. The report says that the position held, so the
search visibility is not the problem.
