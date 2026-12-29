# Autocomplete Expansion

## The endpoint

The autocomplete read is the `GET /autocomplete` operation of the Parazun
Amazon Data API, reached through the `parazun` command line client.

```text
GET https://api.parazun.com/autocomplete/?prefix=<prefix>&region=<region>
```

The answer is JSON. The suggestion list is under `suggestions`, and each entry
carries a `value` and a `type`. One call returns at most 10 suggestions for one
prefix in one region, and a blank prefix or an unknown region is refused with
400. The regions IN and CN are refused with 501, and an upstream failure is
502. An empty list is a successful answer.

## The marketplace table

| Code | Domain | Parazun region |
| --- | --- | --- |
| us | amazon.com | US |
| uk | amazon.co.uk | GB |
| de | amazon.de | DE |
| fr | amazon.fr | FR |
| it | amazon.it | IT |
| es | amazon.es | ES |
| jp | amazon.co.jp | JP |
| ca | amazon.ca | CA |
| au | amazon.com.au | AU |
| in | amazon.in | IN |
| mx | amazon.com.mx | MX |
| br | amazon.com.br | BR |

The command line takes the marketplace code and maps it to the Parazun region
code. The two are different values for the same marketplace: `uk` is the region
GB. The API serves 19 of the 21 regions; IN and CN are refused with 501, so the
`in` marketplace reads no term set.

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
- **Competition.** The autocomplete read has no result count and no product
  data. Read competition from the search page.
- **Rank.** The order of the suggestions is not a rank order.
- **Conversion.** A suggestion is a query, not a sale.
- **A term that does not exist.** A seed with no suggestions returns nothing,
  and that is a finding.

## Handling a refusal

The API refuses a request with a status and a message: 400 for a blank prefix
or an unknown region, 501 for a region it does not serve (IN and CN), 502 when
the upstream fails, and the credential and allowance refusals (401, 402, 403,
429). The command reports the refusal and exits non-zero. It never presents an
empty answer as a market with no demand. An empty suggestion list with status
200 is a real finding: the prefix has no suggestions.

## Cost and rate

One expansion is 30 calls: 4 prefixes and 26 suffixes. The script makes those
calls in sequence through the Parazun client, which owns the credential, the
transport and the timeout. Run it once per keyword and reuse the output for the
whole analysis.
