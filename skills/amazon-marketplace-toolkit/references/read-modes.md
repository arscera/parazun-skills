# The three modes, the request table and the rules of conduct

## Contents

- The three modes
- The request table
- What the marketplace read cannot do
- The security rules
- The legal constraints
- Where each rule comes from

## The three modes

**BUYER MODE.** The product research (a search with filters, the review
sentiment and the fake pattern, the comparison with a feature matrix, the
seller reputation), the price intelligence (the price history, the alert on a
drop, the best time to buy, the comparison across regions) and the purchasing
(adding to the cart, the coupon, the Subscribe and Save, the reorder, the gift
and the return).

**SELLER MODE.** The listing management (the listing, the keyword research, the
A plus content, the image requirements), the operations (the inventory, the FBA
shipment plan, the price against the competition, the review monitoring) and
the analytics (the sales velocity, the conversion, the advertising performance,
the profit margin).

**AFFILIATE MODE.** The link management (the tagged link, the short link, the
tracking) and the content optimisation (the commission of the category, the
seasonal product, the comparison idea).

## The request table

| The user request | The action of the agent |
| --- | --- |
| find the best X under Y | search, compare the reviews, the rating and the price, recommend |
| track the price of a product | monitor, alert on a drop, suggest the buy timing |
| reorder a consumable | find the previous order, check the price against the last one, reorder |
| is this deal real | check the price history, detect the inflate then discount |
| compare A against B | the side by side specification, the review sentiment, the value analysis |
| help me sell a product | the listing optimisation, the keyword research, the pricing |
| generate an affiliate link | create the tagged link, track the performance |

## What the marketplace read cannot do

This collection reads what the marketplace shows. It does not place an order,
add to a cart, reorder, apply a coupon, open a return, write a listing, or
generate and track an affiliate link: those are account actions of the user,
and the skill says so when the question asks for one. The price history, the
sales velocity, the conversion and the advertising performance are the user's
own store: the API is a live read and carries no history.

## The security rules

| The area | The rule |
| --- | --- |
| The credential | never store the Amazon password in plain text, never share a session cookie across devices, never bypass the two-factor prompt |
| The payment | always confirm the total before a purchase, verify the shipping address, alert on an unusual amount |
| The automation | rate limit every request, never an automated purchase without human confirmation, respect the session timeouts |

## The legal constraints

- Amazon's terms of service prohibit certain bots, and the automation has a
  limit.
- The affiliate disclosure is required on all monetized content.
- A seller account action needs manual confirmation.
- What is allowed: the price tracking on a public page, the affiliate link
  generation, the listing optimisation help.
- What needs caution: an automated purchase (it needs the explicit
  authorisation of the user), the review analysis at scale (the rate limit) and
  the product data scrape (use the official API when there is one).

## Where each rule comes from

| The rule | Stated in | The source | The quote |
| --- | --- | --- | --- |
| Never answer from memory of what Amazon shows | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| The answer names the mode and the read date | the skill, Rules | the collection, this repair, read 2026-12-18 | none |
| A seller id comes from the offers read when the answer carries one | the skill, Rules | the collection, this repair, read 2026-12-18; amended 2026-12-23 | none |
| Never store the Amazon password, never share a session cookie and never bypass 2FA | the skill, Rules | the upstream, line 102 | Store Amazon password in plain text |
| No automated purchase without human confirmation | the skill, Rules | the upstream, line 113 | No automated purchasing without human confirmation |
| Confirm the total, the address and an unusual amount before a purchase | the skill, Rules | the upstream, line 107 | Confirm total before purchase |
| Rate limit every request | the skill, Rules | the upstream, line 112 | Rate limit all requests (avoid account flags) |
| The affiliate disclosure is required on all monetized content | the skill, Rules | the upstream, line 122 | Affiliate disclosure required on all monetized content |
| A seller account action needs manual confirmation | the skill, Rules | the upstream, line 123 | Seller account actions need manual confirmation |
| The terms of Amazon limit the automation | the skill, Rules | the upstream, line 121 | Amazon ToS prohibits certain bots |
| The price history is the user's own store | the skill, Rules | the upstream, line 51 | Track historical prices (detect fake discounts) |
