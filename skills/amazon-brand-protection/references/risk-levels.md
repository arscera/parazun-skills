# The risk levels and the routes

## Contents

- The three risk levels
- The three routes
- The evidence each route needs
- A worked example

## The three risk levels

| The level | The signal | The route |
| --- | --- | --- |
| Low | The seller is on the authorised list, or the offer is the brand's own | None. Report it and move on |
| Medium | The seller is not on the authorised list, and the offer is a used or a third-party condition | The seller is asked to stop, through the account manager |
| High | The seller is not on the authorised list, the condition is new, and the listing or the reviews carry a counterfeit signal | The Brand Registry complaint, or the counterfeit report of the marketplace |

**A PRICE UNDER THE ADVERTISED PRICE IS A FINDING OF ITS OWN, AND IT NEVER
MOVES A SELLER UP A LEVEL.** The price violation carries the gap and the
level the gap carries: more than 30 % under is Critical, more than 15 %
under is High, and anything else under is Medium. The hijacker level still
needs the seller, the condition and the listing.

**THE LEVEL IS A JUDGEMENT AND THE JUDGEMENT IS WRITTEN DOWN.** The report
gives the reason next to the level, so a reader can disagree with it.

**THE LEVEL ALSO FOLLOWS THE RULES THE READS CAN CARRY.** Three reviews
that name the counterfeit make the finding Critical. A title that carries
one of the five trademark patterns makes the finding Medium. The Buy Box
holder raises a hijacker to High, and no marketplace read names the holder,
so the report says MISSING and asks the operator for it.

## The three routes

| The route | It needs | It is for |
| --- | --- | --- |
| Ask the seller to stop | The seller id, the brand, and the fact that the seller is not on the authorised list | A seller in good standing who got the product from a distributor |
| The Brand Registry complaint | The trademark number, the ASIN, the seller id, and the evidence of the counterfeit | A seller with the wrong product |
| The counterfeit report of the marketplace | The listing url, the evidence, and the brand | A seller with a copied listing or a copied image |

**THE ROUTE WITHOUT ITS EVIDENCE IS NOT A ROUTE.** The report delivers the
evidence and names the missing piece when the seller has not supplied it.

## The evidence each route needs

| The evidence | What it shows |
| --- | --- |
| The offer rows of the ASIN | That the seller offered the product, at what price, in what condition |
| The profile of the seller | The rating, the rating count, the legal name, and the size of the catalogue. The read needs a seller id, and the offer of the live answer carries the name of the seller and not the id |
| The brand field of the listing | Whether the listing claims the brand |
| The image count and the image read | Whether the images look copied |
| The reviews that name the counterfeit | The statement of the buyers, with the date and the verified flag |
| The catalogue of the seller | Whether the seller sells the brand and nothing else |

## A worked example

The read of B0YOURBRAND01 on Amazon US returned five offers. The answer
carries the name of the seller and not the id, so the table is built from the
name, the price and the condition, and the level is a judgement over those
three and the listing.

| The seller | The price | The condition | The level |
| --- | --- | --- | --- |
| The brand | 89.99 | New | Low |
| A distributor on the authorised list | 84.99 | New | Low |
| An unknown seller | 59.99 | New | Medium |
| An unknown seller | 41.99 | Used | Medium |

The third offer is the one to look at: the seller is not on the authorised
list, the condition is new, the price is a third under the brand's own price,
and the price is far under the band of the brand. The fourth offer is a used
offer, which is the Medium case and not the High one.

The read of the listing gives the brand field as the brand and five images,
and the reviews name the counterfeit in three of the ten most recent reviews,
with the dates and the verified flags.

The route for the third offer is the Brand Registry complaint, and it needs
the trademark number. The report delivers the evidence and names the missing
piece. The profile of the seller is not in the read, because the offer does
not carry the id of the seller.

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| A price under the advertised price is a violation of its own | the Rules of the skill | the upstream, line 21 | MAP violation alerts |
| The trademark abuse is read in the title | the Rules of the skill | the upstream, line 23 | Title/keyword infringement detection |
| A counterfeit finding needs a test buy before the complaint | the Rules of the skill | the upstream, line 25 | Evidence collection procedure |
| A finding is tracked to its resolution | the Rules of the skill | the upstream, line 127 | Track Resolution |
| The authorised seller list is an input of the run | the Rules of the skill | the upstream, line 51 | "authorized_sellers": ["A1B2C3D4E5F6G7"] |
| The advertised price is an input of the run | the Rules of the skill | the upstream, line 53 | "min_price": 29.99 |
| The offer of the live answer carries the name of the seller and not the id | the Rules of the skill | the collection, the published specification read on 2026-12-05 | - |
| The Buy Box holder is an input the operator supplies | the Rules of the skill | the collection, the F1 ruling of 2026-12-05 | - |
| No risk level is set while the authorised seller list or the Buy Box holder is missing | the Rules of the skill | the collection, the F-59 ruling of 2026-12-24 | - |
| Never state that a seller is a counterfeiter | the Rules of the skill | the collection, the rule of the collection of 2026-11-26 | - |
| One marketplace per answer | the Rules of the skill | the collection, the rule of the collection of 2026-11-26 | - |
| The trademark number is required for the complaint route | the Rules of the skill | the collection, the rule of the collection of 2026-11-26 | - |
| A US LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE ARCHIVE DOES NOT | the Rules of the skill | the collection, the archive rule of 2026-12-01 | - |
| THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS OUT OF THE SNAPSHOT | the Rules of the skill | the collection, the browser rule of 2026-11-29 | - |
