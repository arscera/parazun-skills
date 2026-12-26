# The Amazon Data Playbook

Every skill in this collection reads Amazon through one of two surfaces. This
file states what each surface gives, what it does not give, and the rules that
keep a report honest.

## Contents

- The two surfaces
- The marketplace read
- The browser read
- The read discipline
- The account read
- The marketplace table
- The cross-skill map

## The two surfaces

| Surface | What it is | What it reads |
| --- | --- | --- |
| The Parazun Amazon Data API | The marketplace as a shopper sees it | The search page, the product page, the offers, the rankings |
| The Amazon Selling Partner API | The seller's own account | The listing, the offers, the inventory, the orders, the reports |

**A marketplace read tells you what a shopper sees. An account read tells you
what the seller owns.** A skill that mixes them without saying which one a
number came from is producing an unreadable report.

**THE REVIEW READ HAS TWO SURFACES.** The archive of 2023 answers the US
region with the review items themselves, and the browser of the customer
answers every other region, and the reviews of today, with the review list
page as a snapshot. See The archive read and The browser read.

## The marketplace read

### The operations

| Operation | The path | The answer |
| --- | --- | --- |
| Search | `GET /search` | The result rows and the result statistics |
| Product | `GET /product` | The title, the bullets, the price, the rating, the images, the category |
| Offers | `GET /product/offers` | Every offer, its price, its seller, and its condition |
| Summaries | `GET /product/summaries` | A list of products in one call |
| Rankings | `GET /bestseller/by-category` | The best sellers of a category |
| New releases | `GET /new-releases/by-category` | The new releases of a category |
| Categories | `GET /category`, `GET /category/descendants` | The category tree and the node ids |
| Departments | `GET /departments` | The department aliases |
| Deals | `GET /deals` | The deals of the day |
| Seller | `GET /seller` | A seller profile and its catalogue |
| Reviews | `GET /product/reviews` | The review set of one ASIN. The US region answers from the 2023 archive |

### The credential

The credential is one of two headers.

```text
Authorization: Api-Key <key>
Authorization: Bearer <token>
```

**THE `parazun` COMMAND LINE CLIENT IS THE DATA LAYER.** Every marketplace read of
this collection goes through it. Install it once:

```bash
uv tool install git+https://github.com/arscera/parazun-cli.git
```

There are two routes, and they suit two different callers.

| The route | The command | Who it is for |
| --- | --- | --- |
| The device grant | `parazun auth login` | A person with a browser. The command prints an address and a code, the customer allows the device in the portal, and the machine is signed in |
| The API key | `export PARAZUN_API_KEY=...` | A machine with nobody to click. The key is on the page of the API keys of the portal |

**THE KEY OF THE ENVIRONMENT WINS OVER THE TOKEN OF THE SIGN IN.** The key is
the credential the caller gave for this call, and the token is the state of
the machine, which may hold the account of another customer. A machine
caller that sets a key is metered against the account of the key.

**EVERY REQUEST GOES THROUGH THE `parazun` COMMAND.** The command owns the
credential, the refresh of the token (the refresh token rotates on every
refresh), the transport and the timeout. The scripts of this collection send
every request through the command.

The credentials live in `~/.config/parazun/credentials.json`, and
`PARAZUN_CONFIG_DIR` moves the directory. **The scripts never print the
credential.** `python3 tools/parazun/cli.py auth` reports which credential the
machine would use, and where it comes from.

### The refusal table

| Status | The reason | What to do |
| --- | --- | --- |
| 401 | The credential is missing or not valid | Ask for the key. Do not retry. |
| 402 | The plan allowance is used up | Report the credit balance from the headers. |
| 403 | The credential carries no plan for this API | Report the refusal. Do not work around it. |
| 410 | The operation is retired | Use the current operation. |
| 422 | The request failed validation | Fix the parameter. The body names it. |
| 429 | The rate limit is spent | Read `Retry-After` and wait. |

**A 403 from the edge of the network with a browser-signature error is not an
API refusal.** It means the request never reached the API. Send a browser
User-Agent.

### The rate headers

Every admitted answer carries the allowance of the customer: the rate limit,
the quota, and the credit balance. Read them when a plan has to be measured,
and read them before a large batch of calls.

## The archive read

### The archive of 2023 answers the US region

The Parazun Amazon Data API answers `GET /product/reviews` from the Amazon
Reviews 2023 archive for the US region, and from the live path for every
other region. The corpus is amazon.com, so the archive answers the US region
only.

**THE ARCHIVE ANSWERS THE REVIEW ITEMS THEMSELVES.** There is no snapshot and
nothing to read out of a page: the answer carries the rating, the title, the
date, the verified purchase flag, the review text and the helpful count of
every review on the page.

### What the answer carries

| Field | What it means |
| --- | --- |
| `reviews` | The review items of the page, twenty a page |
| `reviews_total` | The number of reviews in the set the pages cover |
| `reviews_pages` | The number of pages of that set, at twenty reviews a page |
| `reviews_complete` | True when this answer carries every review of that set |
| `reviews_source` | `archive-2023` for the archive, `browser` for the live path |
| `reviews_note` | The vintage, and any caveat of the provider |
| `insights` | The rating bands of the set, with the counts |
| `summary` | The average rating and the count of the set |

### The filters

The archive applies the sort and the filters, and the answer says so.

| Filter | What it does |
| --- | --- |
| `sort_by` | `helpful` (the default) or `recent` |
| `page` | The page of the set, one page is twenty reviews |
| `reviewer_type` | `avp_only_reviews` narrows the set to the verified purchases |
| `filter_by_keyword` | Narrows the set to the reviews that carry the word |
| `format_type` | Not applied: the archive stores the reviews at product level and cannot separate them by variant. The note says so |
| `media_type` | Refused by the collection: the archive stores no image and no video field, so it cannot answer a question about the reviews that carry media |

### The vintage goes with every number

**THE ARCHIVE HOLDS THE REVIEWS THAT WERE PUBLIC ON AMAZON.COM IN 2023.** It is
a history, not a feed. A rating, a complaint share and a review count read
from the archive describe the set of 2023, and every number that comes from it
carries that vintage. A question about what people think today needs the
browser read.

### The three states of the read

| State | What it means |
| --- | --- |
| `archive` | The answer came from the archive, and its note names the vintage |
| `fallback` | The archive did not answer with enough reviews, and the browser of the customer answered instead |
| `not-covered` | The archive does not hold the product, and the browser of the customer added nothing |

**AN ANSWER THAT THE ARCHIVE DOES NOT COVER IS NOT A PRODUCT WITH NO REVIEWS.**
The live path of amazon.com answers with no review item without a signed-in
session, so the empty answer says that the read covered nothing. The note
says which of the two happened. A listing the archive does not hold can also
answer with a refusal, because the live path could not read the page at all;
the refusal is a failure of the read and the report says so.

### The fallback is the browser of the customer

**THE ARCHIVE ANSWERS FIRST, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE
ARCHIVE DOES NOT ANSWER WITH ENOUGH REVIEWS.** The archive does not hold
every product, and it holds a thin set for the products that arrived after
2023. When the archive answers with fewer review items than the read asked
for, the browser of the customer answers instead, because it is the customer's
own session and it carries the reviews of today.

**THE FALLBACK IS A FALLBACK AND NOT A REPLACEMENT.** When the browser adds
nothing -- no session, a bot check, a page that brought no review -- the
answer of the archive is the report, because it is the better of the two. The
report says which path answered, and it never says that a product has no
reviews when neither path answered.

`--min-reviews` sets how many review items the archive must answer with. The
default is 5, which is the floor the review checker of this collection states:
a set of one or two rows cannot carry a theme, a trend or a rating spread. A
set from the archive that is shorter than that opens the browser of the
machine behind it, and a caller that needs a larger sample asks for it with
`--min-reviews`.

### The command

```text
python3 tools/parazun/cli.py reviews <ASIN> --source archive
```

The source is `auto` by default, and `auto` means the archive for the US
region and the browser for every other region. `--source browser` asks for
the browser read, and `--source archive` asks for the archive. The archive
refuses a region it does not hold.

## The browser read

### The review read gives you the page, and you read the reviews

A review read opens the review list page of the marketplace in the browser of
the machine and gives you the page as a SNAPSHOT. The collection does not
parse the page. There is no selector and no hook, because the markup of the
list page is not a contract the collection can hold, and a guess about a page
that was never measured is only a guess.

**THE AGENT READS THE REVIEWS OUT OF THE SNAPSHOT.** The snapshot is the page
as the browser read it: a tree of text, with the rating, the title, the date,
the verified purchase flag, the review text, the helpful count and the profile
name of every review on the page. You read them.

### What to pull out of every review

| Field | Where it is in the snapshot |
| --- | --- |
| The rating | the star text, for example "5 out of 5 stars" |
| The title | the heading of the review |
| The date | the sentence that says where and when it was reviewed |
| The verified purchase | the badge that says so |
| The review text | the paragraph or the paragraphs of the review |
| The helpful count | the count of the people who found it helpful |
| The profile name | the name of the reviewer |

A field the snapshot does not carry is left out, and the report says how many
fields you could not read. A field is never guessed.

### The browser is the customer's own

- The browser is `patchright-cli`, run through `uvx`. The machine needs no
  install step.
- The collection holds no credential. The customer signs in to Amazon in the
  browser window with their own account, and the read continues on its own.
- The read never types a password and never reads one.
- The profile directory holds the session between the runs.
- A machine with no display sets `PARAZUN_BROWSER_HEADLESS=1`. The customer
  signs in once on a machine with a display and copies the profile over.

### The commands

| Command | What it does |
| --- | --- |
| `python3 tools/parazun/cli.py reviews <ASIN>` | Opens the review list page and prints the pages, as snapshots. The script of the skill wraps this command, and the Quickstart of the skill names it |
| `python3 tools/parazun/cli.py browser signin` | Opens Amazon and reports whether the machine holds a session. On a machine with no display it opens the browser on a virtual display, prints ONE link, and the customer signs in through that link |
| `python3 tools/parazun/cli.py browser snapshot <ASIN>` | Opens the review list page and writes the page to a file |
| `python3 tools/parazun/cli.py browser probe <ASIN>` | Opens the review list page and prints the page, as the browser read it |
| `python3 tools/parazun/cli.py reviews <ASIN> --from-file <path>` | Prints the report of a body of reviews that you wrote from a snapshot |
| `python3 tools/parazun/cli.py reviews <ASIN> --source archive` | The read from the 2023 archive, for the US region |
| `python3 tools/parazun/cli.py reviews <ASIN> --source browser` | The read from the browser of the machine |
| `python3 tools/parazun/cli.py reviews <ASIN> --min-reviews 50` | The read that needs at least fifty review items from the archive |

**THE COMMANDS ARE THE COLLECTION'S OWN.** `parazun` on a customer machine is
the vendor command line, and its review command reads the same API review
operation as this collection. Use the script of the skill, or the shared
command line above, so that the source of the read stays named and the state
of the read stays with the answer.

## The page read of any page

The Amazon browser read opens a page whose address the collection knows. The
page read opens a page whose address it does not know: the product page of a
retailer that is not Amazon, and the review page of that retailer.

**THE COLLECTION DOES NOT PARSE THE PAGE.** The markup of a retailer's page is
not a contract this collection can hold, so the read gives you the page as a
snapshot and you read the product out of it. That is the rule the Amazon
browser read already holds, and the page read holds the same rule.

**THE STATE IS A HINT AND THE PAGE IS THE TRUTH.** When the state and the
page disagree, the page is the truth, and you say which of the two you saw.

### The commands

| Command | What it does |
| --- | --- |
| `python3 tools/parazun/cli.py page <url>` | Opens the address and prints the page, as a snapshot, with the state of the page |
| `python3 tools/parazun/cli.py page <url> --json` | The same read, as a report |

### The states of the page

| The state | What the read saw |
| --- | --- |
| `loaded` | The page carried content |
| `empty` | The page carried no text at all |
| `sign-in` | The address is a sign-in address |
| `challenge` | The address is a blocked address, or the page carries a bot check marker |
| `not-found` | The page carries a not found marker |
| `failed` | The page could not be opened at all, and the reason is in the note |

**A PAGE THE READ COULD NOT OPEN IS NOT A PRODUCT WITH NO PRICE.** Say that
the read covered nothing. A failed read carries no snapshot, and the exit
code of the command is not zero.

**THE MARKERS ARE A STARTING SET.** A retailer of your own may word its bot
check or its empty page differently. The customer adds the marker with
`PARAZUN_PAGE_CHALLENGE_MARKERS` and `PARAZUN_PAGE_NOT_FOUND_MARKERS`, a
comma-separated list.

**THE AMAZON SESSION NEVER TRAVELS TO ANOTHER SITE.** The page read has its
own profile directory and its own browser session, so the cookies of the
Amazon session stay on Amazon.

### What the read reports

The read reports the state of the PAGE. It does not report the state of the
review set, because the collection did not read the reviews.

| Field | What it means |
| --- | --- |
| `reviews_pages` | The number of list pages that were opened |
| `reviews_stopped` | Where the read stopped: the cap, a sign-in, a bot check, or a page that brought no new content |
| `reviews_note` | Why the read stopped, when it stopped early |
| `reviews_complete` | Always null: the set is for you to judge |

### You say whether the set is complete

The read stops at a cap of pages, so the pages it gives you may be a part of
the set. You read the pages and you say which it was:

- The last page brought reviews the page before it did not, or the page
  carries no next page: the set is complete.
- The read stopped at the cap and the last page brought new reviews: the set
  is a part of the review set, and the report says so.
- The page asked for a sign-in: the customer signs in with
  `python3 tools/parazun/cli.py browser signin` and you run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it.
- The page asked for a bot check: the read stops, and the report says so.

### The empty read is not a clean set

A read that covered no review says so. The report must not say that the
product has no reviews, that no complaint was found, or that the review set is
clean. A snapshot that holds no review says nothing about the review set of
the product.

### The read is polite

The pages are loaded with a pause between them, and the read stops at a cap of
pages. `PARAZUN_REVIEWS_MAX_PAGES` and `PARAZUN_REVIEWS_SLEEP_SECONDS` set the
two.

## The read discipline

### One marketplace per answer

The autocomplete, the competition, the price band, the fees, and the review
set all change with the region. A report that mixes marketplaces says which
marketplace every number came from, or it does not mix them.

### The read date is part of the number

A price without a date is a price that is already wrong. Every price, every
rating, and every review count in a report carries the date it was read.

### The gap is not a zero

A call that could not read a value reports the gap. It does not report zero,
and it does not report an empty list as an empty market.

### Never invent a number that the source does not carry

| The source does not carry | Never write |
| --- | --- |
| Search volume | A volume figure, unless a named source measured it |
| The ranking of a keyword | A rank position |
| The conversion rate of a page | A conversion rate |
| The profit of a product | A profit figure without the cost stack |

### The sample size is part of the claim

A sentiment read from ten reviews is a read of ten reviews. State the sample
size next to the claim, and say when the sample cannot settle the question.

## The account read

The Amazon Selling Partner API covers the listing, the offers, the inventory,
the inbound shipments, the orders, the reports, and the account health.

Three rules govern every account write:

1. **Preview, approve, verify.** A write goes through a validation preview, a
   human approval, and a read-back.
2. **The seller id and the entity id are different identifiers.** Never reuse
   one as the other.
3. **Every call needs the marketplace id.** Ask once and reuse it for the
   session.

## The marketplace table

| Code | Domain | Market id | API region |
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

The market id belongs to the Amazon completion endpoint. The API region
belongs to the Parazun API. They are different values for the same
marketplace.

## The cross-skill map

| The question | The skill that answers it |
| --- | --- |
| Which article to write | affiliate-amazon-listicle |
| Which niche to publish in | affiliate-amazon-niche-finder |
| What the A plus content says | amazon-a-plus-content |
| What is wrong with the account | amazon-ads-audit |
| Which terms belong in the backend search terms | amazon-backend-keywords |
| Who is selling my brand and who should not be | amazon-brand-protection |
| Why the Buy Box was lost | amazon-buy-box |
| How does my listing compare with the competition | amazon-competitor-analysis |
| What changed on the competitor price and the stock | amazon-competitor-monitoring |
| Will the assistant find and recommend my listing | amazon-cosmo-listing-audit |
| Which deals are worth running, and when | amazon-deal-finder |
| What does this product cost to sell on FBA | amazon-fba-calculator |
| How to send the stock | amazon-fba-inbound |
| How do I prep and label this product for FBA | amazon-fba-prep |
| Whether to enter another market | amazon-global-selling |
| What to search for, and whether the term is worth it | amazon-keyword-research |
| Where does my keyword rank, and where did it move | amazon-keyword-tracker |
| Why the listing cannot be bought | amazon-listing-buyability |
| What the rules are before a write | amazon-listing-compliance |
| What is wrong with this listing | amazon-listing-doctor |
| What to shoot and in what order | amazon-listing-images |
| How to write or audit the listing copy | amazon-listing-optimization |
| Why the listing is not found | amazon-listing-searchability |
| What does the marketplace show about this product | amazon-marketplace-toolkit |
| Which search terms should I stop paying for | amazon-negative-keywords |
| How to build and price the campaigns | amazon-ppc-campaign |
| What to do about a price move | amazon-price-tracker |
| How do I make my product different from the competition | amazon-product-differentiation |
| What should I shoot, and in what order | amazon-product-photography |
| Whether the product is worth selling | amazon-product-research |
| What is the margin on this product, and where does it go | amazon-profit-margin-calculator |
| How did the rank of my product move | amazon-rank-tracker |
| What price should I set, and when | amazon-repricing-strategy |
| What the customers complain about | amazon-review-analyzer |
| Are the reviews of this listing real | amazon-review-checker |
| How many units does this product sell | amazon-sales-estimator |
| How do I win the search for my term | amazon-search-optimization |
| What does this seller sell, and what does it earn | amazon-seller-analytics |
| Which niche is worth entering | amazon-seller-niche-finder |
| What does this product cost to ship and store | amazon-shipping-calculator |
| Whether the stock will last | amazon-stockout-prevention |
| How to answer a suspension | amazon-suspension-appeal |
| What is rising in a category | amazon-trending-products |
| How does this product and this niche hold up in the UK and the EU | amazon-uk-eu-business |
