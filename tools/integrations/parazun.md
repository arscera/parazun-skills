# The Parazun Amazon Data API

The marketplace, as a shopper sees it. This is the read that every skill in
this collection uses when it needs a number about a product, a price, a
review, or a competition.

## The quickstart

### 1. Get a credential

The key lives at `https://portal.parazun.com/keys/`.

```bash
export PARAZUN_API_KEY=<your key>
```

The Parazun CLI also signs in with a device grant:

```bash
parazun auth login
```

**The key in the environment wins over the sign in.** A machine that sets a
key is metered against the account of the key, never against the account of a
session it never asked for.

### 2. Make the first call

```bash
python3 tools/parazun/cli.py listing B00FLYWNYQ --marketplace us
```

Or, without the command line:

```bash
python3 tools/parazun/cli.py search "coffee grinder" --marketplace us --json
```

### 3. Check the setup

```bash
python3 tools/parazun/cli.py landscape "portable blender" --marketplace us
```

A healthy call answers with the report. A refusal names its cause in the
body.

## The operations

| The operation | The path | The parameters |
| --- | --- | --- |
| The search | `GET /search` | `keywords`, `region`, `search_alias`, `node_id`, `page` |
| The product | `GET /product` | `asin`, `region` |
| The offers | `GET /product/offers` | `asin`, `region`, `zip_code`, `page` |
| The related products | `GET /product/related-asins` | `asin`, `region` |
| The summaries | `GET /product/summaries` | `asins`, `region`, `format`, `page`, `all` |
| The categories | `GET /category` | `region`, `parent_id`, `page`, `size` |
| The category tree | `GET /category/descendants` | `node_id`, `level` |
| The departments | `GET /departments` | `region` |
| The deals | `GET /deals` | `region`, `page` |
| The best sellers | `GET /bestseller/by-category` | `node_id`, `region` |
| The best sellers of a department | `GET /bestseller/by-department` | `alias`, `region` |
| The new releases | `GET /new-releases/by-category` | `node_id`, `region` |
| The new releases of a department | `GET /new-releases/by-department` | `alias`, `region` |
| The seller | `GET /seller` | `seller_id`, `region`, `include_products`, `include_feedback`, `products_limit`, `feedback_limit` |
| The search aliases | `GET /search/aliases` | `region` |

The published specification is the ground truth of the surface:
`https://api.parazun.com/openapi.json`. It is public and needs no key.

**The reviews of a product are not read through this API.** A review read
opens the review list page in the browser of the customer and gives the page
to the agent as a snapshot. See The browser read.

**The retired operations** are the most gifted, the most wished for, and the
movers and shakers. They answer 410. The deprecated search parameter
`books_new` does nothing.

## The credential

The credential is one of two headers:

```text
Authorization: Api-Key <key>
Authorization: Bearer <token>
```

The access token lives one hour. The CLI refreshes it before a request that
would use an expired token, and once more when the API refuses a token with
401. The refresh token rotates on every refresh.

**A client that sends the API key does not refresh the token**, because it
does not send one.

## The refusals

| The status | The reason | The action |
| --- | --- | --- |
| 401 | The credential is missing or not valid | Ask for the key. Do not retry |
| 402 | The plan allowance is used up and the credit balance is empty | Read the credit balance from the headers |
| 403 | The credential carries no plan for this API | Report the refusal |
| 410 | The operation is retired | Use the current operation |
| 422 | The request failed validation | Fix the parameter. The body names it |
| 429 | The rate limit is spent | Read `Retry-After` and wait |

**A Cloudflare error 1010 is not an API refusal.** It means the request never
reached the API, because the edge refused the User-Agent. The edge refuses the
`Python-urllib` User-Agent only: the default agents of httpx, curl and
requests, a browser agent and an empty agent were accepted on 2026-12-26. The
`parazun` client sends with httpx.

## The headers

Every admitted answer carries the allowance of the customer.

| The header | The meaning |
| --- | --- |
| `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` | The rate limit |
| `X-Quota-Limit`, `X-Quota-Remaining`, `X-Quota-Reset` | The plan quota |
| `X-Credit-Balance` | The credit balance |
| `Retry-After` | The wait, on a rate limit refusal |

Read them when a plan has to be measured, and before a large batch of calls.

## The output contract

| The channel | The content |
| --- | --- |
| stdout | The report, or the JSON when `--json` is passed |
| stderr | The error, when the call is refused |
| The exit code | 0 when the call answered, 1 when it did not |

**A refusal goes to stderr.** The body of a refusal never goes to stdout, so a
pipe into a parser never reads an error as a result.

## The traps

1. **The environment variable beats the sign in.** The key in the environment
   wins, and the token of the sign in is not refreshed.
2. **The base address of a signed in client comes from the credentials file**,
   not from the environment. Set the address before the sign in.
3. **The client sends only the parameters the caller gave.** The default of a
   parameter lives in the API.
4. **The enumeration parameters take the value of the API.** The `all`
   parameter takes `1` or `0`, not `true` or `false`.
5. **The marketplace is not on every operation.** The descendants of a
   category have no marketplace.
6. **The refresh token rotates.** A copy of the credentials file is a copy of
   a token that is already dead.

## The read discipline

- One marketplace per answer.
- The read date travels with every number.
- A gap in a read is a gap, never a zero.
- A value that was not measured is `MISSING`.
