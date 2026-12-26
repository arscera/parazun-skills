# The position bands

## Contents

- The bands of the position
- The rules of a movement
- The stored series
- A worked example

## The bands of the position

| The band | The position | What it means for the click |
| --- | --- | --- |
| The first page | 1 to 16 | The listing is on the page a shopper sees |
| The second page | 17 to 32 | The listing needs a scroll |
| The deep set | 33 and over | The listing is not in the reach of a shopper who does not scroll |

**THE RESULT COUNT CHANGES THE MEANING OF EVERY BAND.** A position of 12 in a
set of 20 results is a weak position in a small set, and a position of 12 in a
set of 20,000 is a strong position in a wide market. The report gives both
numbers, every time.

## The rules of a movement

1. **Two reads, two dates.** The report names both.
2. **The same term, the same marketplace.** A position is a position for a
   term in a marketplace.
3. **The direction is what matters, not the size.** A drop of one place in a
   set of 20,000 is noise; a drop of one place in a set of 20 is the whole
   page.
4. **The sponsored flag travels with the position.** A row that becomes
   sponsored is a row that was bought, and the movement is a budget decision.
5. **A position that leaves the set is a stronger event than a drop.** Say
   "left the first page" and not "moved to position 40".

## The stored series

The API carries no history of the position. The series is a file the seller
keeps, and the file holds the term, the marketplace, the ASIN, the position,
the sponsored flag, the result count and the date.

| The claim | What it needs |
| --- | --- |
| The product ranks for the term | One read |
| The product moved | Two reads and the stored series |
| The product is falling every week | The stored series over several dates |
| The product is on the first page | One read, with the result count |

## A worked example

The term is `glass kettle` on Amazon US. The stored read is from the
2026-11-20 and the new read is from the 2026-11-26.

| The term | The ASIN | The old position | The new position | The movement |
| --- | --- | --- | --- | --- |
| glass kettle | B0YOURPRODUCT | 4 | 9 | down five places, still on the first page |
| glass kettle | B0YOURPRODUCT | sponsored | organic | the row is no longer bought |
| electric kettle | B0YOURPRODUCT | not in the set | 22 | entered the second page |

The result count of `glass kettle` is 2,400 on both dates. A drop of five
places inside a set of 2,400 is a real movement and not noise. The change of
the second row is a budget decision and not a ranking win, and the report says
so. The third row is an entry, and it is not a win either: position 22 is on
the second page.
