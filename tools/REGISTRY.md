# The Tool Registry

The tools the skills in this collection use. Every skill that reads the
marketplace goes through one of them.

## The Parazun Amazon Data API

The marketplace, as a shopper sees it. The one client, the one command line,
and one credential.

| The field | The value |
| --- | --- |
| The name | The Parazun Amazon Data API |
| The base address | `https://api.parazun.com` |
| The client | `tools/parazun/parazun_api.py` |
| The command line | `tools/parazun/cli.py` |
| The guide | [integrations/parazun.md](integrations/parazun.md) |
| The credential | `PARAZUN_API_KEY` in the environment, or the device grant in the Parazun CLI |
| The specification | `https://api.parazun.com/openapi.json`, public and needs no key |
| The plan and the limits | `https://portal.parazun.com/keys/` |

### The commands

| The command | The read |
| --- | --- |
| `autocomplete` | The expanded autocomplete term set for a seed keyword |
| `landscape` | The competitive read of one keyword |
| `listing` | The title, the bullets, the price, the rating, the images, and the category of one ASIN |
| `offers` | Every offer, its price, its seller, and its condition |
| `reviews` | The reviews, the rating histogram, and the paywall flag |
| `rankings` | The best sellers of a category |
| `related` | The related products of one ASIN |
| `snapshot` | The price snapshot of many ASINs |
| `categories` | The category tree of a marketplace |
| `deals` | The deals of the day |

### The modules

| The module | The job |
| --- | --- |
| `parazun_api.py` | The adapter to the Parazun CLI, the operations, and the refusal handling |
| `analysis.py` | The reading of each answer shape: the landscape, the reviews, the offers, the rankings |
| `marketplaces.py` | The marketplace table: the domain, the market id, and the API region |
| `autocomplete.py` | The autocomplete expansion over the `GET /autocomplete` operation of the API, and the expansion rules |
| `cli.py` | The shared command line |
| `tables.py` | The formatting helpers and the output contract |

## The Amazon Selling Partner API

The seller's own account. The listing, the offers, the inventory, the inbound
shipments, the orders, the reports, and the account health.

| The field | The value |
| --- | --- |
| The name | The Amazon Selling Partner API |
| The transport | The Amazon Selling Partner Connector, as an MCP server |
| The version that the inbound flow uses | Fulfillment inbound, version 2024-03-20 |
| The credential | The seller's own authorization |
| The identifiers | The entity id, the seller id, and the marketplace id |

**The skills that read the account** are `amazon-listing-searchability`,
`amazon-listing-buyability`, `amazon-listing-compliance`,
`amazon-stockout-prevention`, and `amazon-fba-inbound`.

## The Amazon Ads API

The advertising account. The campaigns, the spend, the reports, and the
search terms.

| The field | The value |
| --- | --- |
| The name | The Amazon Ads API |
| The guide | `https://advertising.amazon.com/about-api/` |
| The skills that use it | `amazon-ads-audit`, `amazon-ppc-campaign` |

## The Amazon Associates programme

The publisher side. The links, the reports, and the programme policy.

| The field | The value |
| --- | --- |
| The name | The Amazon Associates programme |
| The skills that use it | `affiliate-amazon-niche-finder`, `affiliate-amazon-listicle` |

## The rule

**Every number in a report names the tool it came from.** A number with no
tool is a number nobody can check.
