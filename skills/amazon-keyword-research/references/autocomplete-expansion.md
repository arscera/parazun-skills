# Autocomplete Expansion

## The endpoint

Each marketplace exposes a completion endpoint that answers with the
suggestions Amazon shows under the search box.

```text
https://completion.<domain>/api/2017/suggestions?mid=<market id>&alias=aps&prefix=<prefix>
```

The answer is JSON. The suggestion list is under `suggestions`, and each entry
carries a `value`.

## The marketplace table

| Code | Domain | Market id | Parazun region |
| --- | --- | --- | --- |
| us | amazon.com | ATVPDKIKX0DER | US |
| uk | amazon.co.uk | A1F83G8C2ARO7P | GB |
| de | amazon.de | A1PA6795UKMFR9 | DE |
| fr | amazon.fr | A13V1IB3VIYZZH | FR |
| it | amazon.it | APJ6JRA9NG5V4 | IT |
| es | amazon.es | A1RKKUPIHCS9HS | ES |
| jp | amazon.co.jp | A1VC38T7YXB528 | JP |
| ca | amazon.ca | A2EUQ1WTGCTBG2 | CA |
| au | amazon.com.au | A39IBJ37TRP1C6 | AU |
| in | amazon.in | A21TJRUUN4KGV | IN |
| mx | amazon.com.mx | A1AM78C64UM0Y8 | MX |
| br | amazon.com.br | A2Q3Y263D00KWC | BR |

The market id is a different value from the Parazun region code. The market id
belongs to the completion endpoint. The region code belongs to the Parazun
Amazon Data API.

## The expansion rules

| Rule | Why |
| --- | --- |
| Call the seed with no prefix | The seed itself, the highest-signal term |
| Call with "best ", "cheap " and "top " | Modifier shoppers add, and each one opens a different intent |
| Call the seed with " a" through " z" | The long tail that a single call never returns |
| Deduplicate on the lowercased value | The same term comes back from several calls |
| Sort the final list alphabetically | The list is an input to the next step, not a ranking |

## What autocomplete shows and what it does not

**It shows.**

- The phrasing shoppers use, not the phrasing a tool invented.
- The modifier words that carry intent, such as "for camping" or "with lid".
- The long tail, when the alphabet expansion runs.

**It does not show.**

- **Search volume.** Never write a volume number from this source.
- **Competition.** The completion endpoint has no result count and no product
  data. Read competition from the search page.
- **Rank.** The order of the suggestions is not a rank order.
- **Conversion.** A suggestion is a query, not a sale.
- **A term that does not exist.** A seed with no suggestions returns nothing,
  and that is a finding.

## Handling a refusal

The completion endpoint can answer with a challenge page or an empty body. The
script returns no terms for that call and keeps going. If every call returns
nothing, report that the endpoint refused the host, and do not present an empty
term list as a market with no demand.

## Cost and rate

One expansion is 30 calls: 4 prefixes and 26 suffixes. The script makes those
calls in sequence with a short timeout each. Run it once per keyword and reuse
the output for the whole analysis.
