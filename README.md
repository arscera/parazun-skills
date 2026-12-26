# Parazun Agent Skills

**Amazon agent skills for AI agents.** A collection of 44 skills for the Amazon work that sellers, advertisers, brands, agencies and publishers run every week: keyword research, listing optimization and compliance, PPC and Amazon Ads, Buy Box and pricing, reviews and reputation, product research for sellers, FBA inbound and inventory, cross-border selling, and Amazon Associates product research and content creation.

Every skill in this collection is a real-world workflow, tested on real use cases. The marketplace data each skill needs comes from the [Parazun Amazon Data API](https://parazun.com). A skill follows the [Agent Skills specification](https://agentskills.io/specification.md) and installs into the skills directory of Claude Code, Codex, and any other agent that reads that format.

## Who can use these skills

The collection is built for the people who run an Amazon business week by week, and for the agencies and consultants who run it for them.

| Who you are | What the skills do for you | The skills |
| --- | --- | --- |
| Amazon 3P sellers, and seller operations teams | Listing diagnosis, search visibility, buyability, backend keywords and the marketplace read | `amazon-listing-doctor`, `amazon-listing-searchability`, `amazon-listing-buyability`, `amazon-cosmo-listing-audit`, `amazon-search-optimization`, `amazon-backend-keywords`, `amazon-keyword-research`, `amazon-marketplace-toolkit`, `amazon-seller-analytics` |
| FBA private label brands | Prep, inbound, stock cover and listing copy | `amazon-fba-prep`, `amazon-fba-inbound`, `amazon-stockout-prevention`, `amazon-listing-optimization` |
| Amazon advertising teams | Keyword and rank tracking, negative keywords and PPC campaigns | `amazon-keyword-tracker`, `amazon-negative-keywords`, `amazon-rank-tracker`, `amazon-ppc-campaign` |
| Advertising agencies and retail media teams | The account audit against a control set | `amazon-ads-audit` |
| Amazon finance and profit teams | The FBA fee breakdown, the profit margin and the shipping cost | `amazon-fba-calculator`, `amazon-profit-margin-calculator`, `amazon-shipping-calculator` |
| Price intelligence vendors and repricing teams | Buy Box eligibility, price tracking and repricing rules | `amazon-buy-box`, `amazon-price-tracker`, `amazon-repricing-strategy` |
| Brand protection and trademark owners | The offers, seller profiles and reviews of protected ASINs | `amazon-brand-protection` |
| Amazon product research agencies and sourcing teams | Opportunity scoring, niche discovery, trending products, competitor and differentiation reads, sales estimates | `amazon-product-research`, `amazon-seller-niche-finder`, `amazon-trending-products`, `amazon-competitor-analysis`, `amazon-product-differentiation`, `amazon-sales-estimator` |
| Amazon review and reputation services, and product teams | Review authenticity checks and review intelligence | `amazon-review-checker`, `amazon-review-analyzer` |
| Amazon account health and compliance consultants | The pre-flight compliance gate and suspension appeals | `amazon-listing-compliance`, `amazon-suspension-appeal` |
| Cross-border EU and UK operators | Marketplace expansion, landed economics and the UK and EU suite | `amazon-global-selling`, `amazon-uk-eu-business` |
| Amazon content and photography studios, and brand teams | A+ content, image plans and product photography | `amazon-a-plus-content`, `amazon-listing-images`, `amazon-product-photography` |
| Amazon Associates publishers and content teams | The niche, the product research and the roundup article | `affiliate-amazon-niche-finder`, `affiliate-amazon-listicle` |
| Amazon marketplace managers and agencies | The daily price, stock and competitor watch | `amazon-competitor-monitoring` |
| Amazon promotions operators | The deal campaign plan | `amazon-deal-finder` |

**Not covered:** Amazon developers and integrators. The collection carries marketplace workflows, not Selling Partner API integration builds.

## What is in the collection

Every skill is a folder under `skills/`. The table below is generated from the skill files.

<!-- BEGIN: the skills table -->
| The skill | What it does | The original workflow |
| --- | --- | --- |
| [affiliate-amazon-listicle](skills/affiliate-amazon-listicle/) | Helps an Amazon Associates publisher with the product research and the content creation of a roundup article. Writes a best-of list article for a physical product category, with Amazon products and… | [skills/blog/listicle-generator](https://github.com/Affitor/affiliate-skills/tree/main/skills/blog/listicle-generator) |
| [affiliate-amazon-niche-finder](skills/affiliate-amazon-niche-finder/) | Finds the niche an Amazon Associates publisher can be the only voice in. Crosses two domains the publisher knows, generates the intersection niches, reads the competition for each phrase and the… | [skills/research/monopoly-niche-finder](https://github.com/Affitor/affiliate-skills/tree/main/skills/research/monopoly-niche-finder) |
| [amazon-a-plus-content](skills/amazon-a-plus-content/) | Plan the A+ Content of an Amazon listing. Writes the module architecture that follows the customer journey, the copy for each module, the image brief for each module, and the comparison chart that… | [amazon-a-plus-content](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-a-plus-content) |
| [amazon-ads-audit](skills/amazon-ads-audit/) | Audit an Amazon Ads account against a control set that covers measurement, campaign structure, targeting, retail readiness, creative, budget, policy, and experiment design. Produces findings with the… | [skills/ads-amazon](https://github.com/AgriciDaniel/claude-ads/tree/main/skills/ads-amazon) |
| [amazon-backend-keywords](skills/amazon-backend-keywords/) | Amazon backend search term planning for sellers. Read the term set and the competitive read of the head terms, apply the exclusions the listing copy and the competitor brands impose, and deliver the… | [amazon-backend-keywords](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-backend-keywords) |
| [amazon-brand-protection](skills/amazon-brand-protection/) | Amazon brand protection for trademark owners and brand teams. Read the offers of the protected ASINs, read the profile of every seller that offers them, read the reviews of the listings for the… | [brand-protection/brand-protection-amazon](https://github.com/nexscope-ai/eCommerce-Skills/tree/main/brand-protection/brand-protection-amazon) |
| [amazon-buy-box](skills/amazon-buy-box/) | Amazon Buy Box strategy and eligibility analysis. Read the offer list and the account factors, score the eligibility table against the Amazon thresholds, analyse the price position, the fulfilment… | [amazon-buy-box](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-buy-box) |
| [amazon-competitor-analysis](skills/amazon-competitor-analysis/) | Amazon competitor analysis for sellers, agencies and sourcing teams. Read the live competitor set of a keyword, build the price, rating and rating-count matrix of the listings that matter, read the… | [amazon-competitor-analysis](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-competitor-analysis) |
| [amazon-competitor-monitoring](skills/amazon-competitor-monitoring/) | Amazon competitor monitoring for marketplace managers, agencies and sellers. Read the price, the availability, the rating, the rank and the review velocity of a set of competitor ASINs, compare the… | [amazon-competitor-monitoring](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-competitor-monitoring) |
| [amazon-cosmo-listing-audit](skills/amazon-cosmo-listing-audit/) | Amazon assistant listing audit for sellers. Read the live listing of an ASIN and its reviews, then deliver the COSMO, Rufus and conversion diagnosis of the upstream in its ten blocks, with the seven… | [the repository](https://github.com/luotwo/BSC-Amazon-Rufus-Cosmo) |
| [amazon-deal-finder](skills/amazon-deal-finder/) | Amazon deal finder and the deal campaign plan. Read the listing and its offers for the price, the best seller rank and the competition, assess the four deal types with their eligibility and their… | [amazon-deal-finder](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-deal-finder) |
| [amazon-fba-calculator](skills/amazon-fba-calculator/) | Amazon FBA calculator, the complete fee breakdown and the profit analysis of one unit. Read the listing or take the measurements, classify the unit into the 2024 size tier, compute the fulfilment… | [amazon-fba-calculator](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-fba-calculator) |
| [amazon-fba-inbound](skills/amazon-fba-inbound/) | Guide a seller end to end through sending inventory to the Amazon fulfilment network, which is creating an inbound plan, packing, placement, transportation, the delivery window, and shipment… | [skills/fba-inbound-management](https://github.com/amzn/selling-partner-agentic-toolkit/tree/main/skills/fba-inbound-management) |
| [amazon-fba-prep](skills/amazon-fba-prep/) | Build a product-specific Amazon FBA prep, labeling, packing and shipment-readiness plan. Read the listing for the dimensions and the weight, screen the attribute families that trigger the extra… | [amazon-fba-prep](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-fba-prep) |
| [amazon-global-selling](skills/amazon-global-selling/) | Decide and run an Amazon marketplace expansion. Compares the candidate marketplaces on one decision model, builds a landed-economics model with the assumptions written down, maps the tax, customs… | [amazon-global-selling](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-global-selling) |
| [amazon-keyword-research](skills/amazon-keyword-research/) | Amazon keyword research and market-opportunity analysis for sellers. Mine long-tail terms from Amazon autocomplete, read the competitor landscape, and score the opportunity for a keyword on 12… | [amazon-keyword-research](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-keyword-research) |
| [amazon-keyword-tracker](skills/amazon-keyword-tracker/) | Amazon keyword position monitoring and SERP analysis. Read the live search page of each tracked term, record the position of the product and the sponsored flag, compare with the stored read, and… | [amazon-keyword-tracker](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-keyword-tracker) |
| [amazon-listing-buyability](skills/amazon-listing-buyability/) | Diagnose why an Amazon listing cannot be bought and give the reason with the next step. Checks the three things that make a listing buyable, which are a complete product, a valid purchasable offer… | [skills/listing-buyability](https://github.com/amzn/selling-partner-agentic-toolkit/tree/main/skills/listing-buyability) |
| [amazon-listing-compliance](skills/amazon-listing-compliance/) | Run the pre-flight compliance gate before any Amazon listing write. Identifies which listing and regulatory requirements apply, such as FDA, EPA, CPSC, FCC, FTC, disclosures, GTIN, and category… | [skills/listing-compliance](https://github.com/amzn/selling-partner-agentic-toolkit/tree/main/skills/listing-compliance) |
| [amazon-listing-doctor](skills/amazon-listing-doctor/) | Amazon listing diagnosis for sellers and agencies. Read the live listing of an ASIN, normalize the fields the front page shows, split a spliced title and highlights, extract the COSMO intent concepts… | [the repository](https://github.com/buluslan/amazon-listing-doctor) |
| [amazon-listing-images](skills/amazon-listing-images/) | Plan the image set of an Amazon listing. Writes the visual strategy from the customer and the competition, the shot list with the technical specifications for every slot, the infographic and mobile… | [amazon-listing-images](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-listing-images) |
| [amazon-listing-optimization](skills/amazon-listing-optimization/) | Create or optimize an Amazon listing copy from a keyword set or a competitor ASIN. Writes the title, the bullet points, the description, and the backend search terms, then scores the listing on eight… | [amazon-listing-optimization](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-listing-optimization) |
| [amazon-listing-searchability](skills/amazon-listing-searchability/) | Diagnose why an Amazon listing is not found in search and make it more discoverable. Checks whether the listing is indexed at all, then improves the content shoppers search on, which is the title… | [skills/listing-searchability](https://github.com/amzn/selling-partner-agentic-toolkit/tree/main/skills/listing-searchability) |
| [amazon-marketplace-toolkit](skills/amazon-marketplace-toolkit/) | The Amazon marketplace read for buyers, sellers and affiliates. Read the search page of a product, the listing, the offers, the reviews and the seller behind them, and answer the buying, the selling… | [skills/amazon](https://github.com/clawic/skills/tree/main/skills/amazon) |
| [amazon-negative-keywords](skills/amazon-negative-keywords/) | Amazon negative keyword management and optimisation. Read the candidate terms, analyse the search term data the seller supplies, and deliver the negative keyword report of the upstream with its… | [amazon-negative-keywords](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-negative-keywords) |
| [amazon-ppc-campaign](skills/amazon-ppc-campaign/) | Amazon PPC campaign builder and optimiser for sellers. Two modes, Mode A builds a complete campaign structure from scratch with the keyword groupings, the bid calculations and the negative keyword… | [amazon-ppc-campaign](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-ppc-campaign) |
| [amazon-price-tracker](skills/amazon-price-tracker/) | Track the price of an Amazon product and of the sellers beside it, set the watch and its alerts, write the dynamic pricing rules with their floor, their cap and their review date, and read what a… | [amazon-price-tracker](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-price-tracker) |
| [amazon-product-differentiation](skills/amazon-product-differentiation/) | Amazon product differentiation for sellers, agencies and sourcing teams. Read the listings of your product and its competitors, read the negative reviews of the competitors and the positive reviews… | [product-differentiation/product-differentiation-amazon](https://github.com/nexscope-ai/eCommerce-Skills/tree/main/product-differentiation/product-differentiation-amazon) |
| [amazon-product-photography](skills/amazon-product-photography/) | Amazon product photography and the image plan. Read the listing for the image count and the category, take the product facts and the competitor pages from the seller, and deliver the photography plan… | [amazon-product-photography](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-product-photography) |
| [amazon-product-research](skills/amazon-product-research/) | Research an Amazon product opportunity end to end and score it out of 10. Reads the market, the competition, the demand, the profit, the entry barriers, the growth, the differentiation, the… | [amazon-product-research](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-product-research) |
| [amazon-profit-margin-calculator](skills/amazon-profit-margin-calculator/) | Amazon profit margin calculator for sellers. Read the listing for the price and the measurements, take the product cost, the shipping, the FBA fee, the storage and the advertising ratio, and deliver… | [profit-margin-calculator/profit-margin-calculator-amazon](https://github.com/nexscope-ai/eCommerce-Skills/tree/main/profit-margin-calculator/profit-margin-calculator-amazon) |
| [amazon-rank-tracker](skills/amazon-rank-tracker/) | Amazon product rank tracking for sellers and agencies. Read the live listing of the product and the search page of its term, record the best seller rank and the position in the results, compare with… | [amazon-rank-tracker](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-rank-tracker) |
| [amazon-repricing-strategy](skills/amazon-repricing-strategy/) | Amazon repricing strategy and the dynamic pricing rules. Read the offers of the listing, map the competitive landscape, choose the pricing tier, write the repricing rules with the margin protection… | [amazon-repricing-strategy](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-repricing-strategy) |
| [amazon-review-analyzer](skills/amazon-review-analyzer/) | Turn the reviews of an Amazon product into competitive intelligence and a product improvement roadmap. It reads the sentiment pattern by product feature, the complaints ranked by frequency, severity… | [amazon-review-analyzer](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-review-analyzer) |
| [amazon-review-checker](skills/amazon-review-checker/) | Amazon review authenticity checks for sellers, agencies and review services. Read the review set of an ASIN, run the six detection dimensions with their weights, turn the weighted suspicion score… | [review-checker/amazon-review-checker](https://github.com/nexscope-ai/eCommerce-Skills/tree/main/review-checker/amazon-review-checker) |
| [amazon-sales-estimator](skills/amazon-sales-estimator/) | Amazon sales estimation for sellers, agencies and sourcing teams. Three modes. Mode A turns a known best seller rank, a marketplace, a price and a category into monthly units, monthly revenue and… | [amazon-sales-estimator](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-sales-estimator) |
| [amazon-search-optimization](skills/amazon-search-optimization/) | Amazon search ranking optimisation and the A9 algorithm. Read the listing, the keyword landscape and the ranking of an ASIN, score the four A9 factor families, and deliver the search optimisation… | [amazon-search-optimization](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-search-optimization) |
| [amazon-seller-analytics](skills/amazon-seller-analytics/) | Read the public storefront of an Amazon seller and reverse-engineer the strategy behind it. Estimates the revenue, maps the product portfolio, reads the growth pattern and the market positioning, and… | [amazon-seller-analytics](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-seller-analytics) |
| [amazon-seller-niche-finder](skills/amazon-seller-niche-finder/) | Amazon niche discovery for sellers, agencies and sourcing teams. Map a category into its subcategories, its long-tail terms and its underserved segments, validate the demand of every candidate niche… | [amazon-niche-finder](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-niche-finder) |
| [amazon-shipping-calculator](skills/amazon-shipping-calculator/) | Amazon shipping and fulfilment cost analysis. Read the listing for the dimensions and the weight, compute the dimensional weight and the billable weight, place the unit in the 2024 size tier, and… | [amazon-shipping-calculator](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-shipping-calculator) |
| [amazon-stockout-prevention](skills/amazon-stockout-prevention/) | Monitor FBA inventory health, find the stockout risk from the sales velocity, and drive the prevention work, which is the inbound shipment gap analysis and the restock. Use it when the user asks for… | [skills/stockout-prevention](https://github.com/amzn/selling-partner-agentic-toolkit/tree/main/skills/stockout-prevention) |
| [amazon-suspension-appeal](skills/amazon-suspension-appeal/) | Prepare an Amazon account suspension appeal. Collects the violation facts through a structured intake, drafts the Plan of Action with its root cause, its corrective actions, and its preventive… | [amazon-suspension-appeal](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-suspension-appeal) |
| [amazon-trending-products](skills/amazon-trending-products/) | Amazon trending product research for sellers, agencies and sourcing teams. Read the rising set of a category node, the best seller rank of the products it names, the competition of the term and the… | [amazon-trending-products](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-trending-products) |
| [amazon-uk-eu-business](skills/amazon-uk-eu-business/) | The Amazon UK and EU private-label suite and business hub. Read the marketplaces, route the request to the guides of the upstream, apply the stage gates and the evidence labels, and deliver the… | [amazon](https://github.com/samansalari/Amazon-UK-EU-Skillset/tree/main/amazon) |
<!-- END: the skills table -->

## Installation

### With the skills CLI

```bash
# Install every skill
npx skills add arscera/parazun-skills

# Install the skills you need
npx skills add arscera/parazun-skills --skill amazon-keyword-research amazon-buy-box

# List the skills
npx skills add arscera/parazun-skills --list
```

The CLI detects the agents that are installed and asks where to install. For Claude Code it installs into `.claude/skills/`. The universal location is `.agents/skills/`.

> [!TIP]
> Run the command from **inside** an agent session and pass the agent explicitly, or the CLI may install only into `.agents/skills/`, which Claude Code does not read:
>
> ```bash
> npx skills add arscera/parazun-skills -a claude-code
> ```

### As a clone

```bash
git clone git@github.com:arscera/parazun-skills.git
```

Copy the skill folders you want into `.agents/skills/` of your project.

### The shared data layer

The skills that read the marketplace call the Parazun Amazon Data API through the `parazun` command line client. Install it once:

```bash
uv tool install git+https://github.com/arscera/parazun-cli.git
```

The package in `tools/parazun` is the command and report layer that wraps the client: it turns an answer into the report of a skill. It is the Python standard library only and has no third-party dependency. In a checkout the scripts find it in place; for a skill copied into an agent's skills directory on its own, install the package (`pip install .` from the root of the repository).

Set the credential in the environment, or sign in the Parazun CLI with `parazun auth login`:

```bash
export PARAZUN_API_KEY=<your key>
```

The key lives at `https://portal.parazun.com/keys/`. The parazun client reads it from the environment or the host environment file and never prints it. The specification of the API is public and needs no key: `https://api.parazun.com/openapi.json`.

## Quickstart

Ask your agent for the job, in your own words. The skill that matches it loads the method, runs its scripts against the Parazun API, and writes the deliverable with the read date and the source of every number.

```text
Use amazon-keyword-research to find the long-tail keywords for "portable blender" in the US marketplace.
Use amazon-buy-box to check whether B0XXXXXXXX is eligible for the Buy Box.
Use affiliate-amazon-listicle to plan the best-of article for portable blenders.
```

The scripts behind the skills are thin wrappers over one shared command line:

```bash
# The autocomplete expansion for a seed keyword
python3 skills/amazon-keyword-research/scripts/research.py "portable blender" --marketplace us

# The competitive read of a keyword
python3 skills/amazon-keyword-research/scripts/landscape.py "portable blender" --marketplace us

# The listing read of an ASIN
python3 skills/amazon-listing-optimization/scripts/listing_read.py B0XXXXXXXX --marketplace us

# The offer list of an ASIN
python3 skills/amazon-buy-box/scripts/offer_read.py B0XXXXXXXX --marketplace us
```

Every command takes `--marketplace` and `--json`. The marketplace codes are `us`, `uk`, `de`, `fr`, `it`, `es`, `jp`, `ca`, `au`, `in`, `mx`, and `br`.

## The rules every skill holds

- **No invented numbers.** A search volume that was not measured is written as MISSING. A gap in a read is reported as a gap, never as a zero.
- **The read date is part of the number.** Every price, every rating, and every count carries the date it was read.
- **Every write is a draft.** A price change, a listing edit, a bid change, a campaign pause. The agent prepares it and the human approves it.
- **One marketplace per answer.** The competition, the price, and the fees change with the region.
- **The source stays visible.** Each skill names the repository and the upstream skill it came from.

## What is in the repository

```text
parazun-skills/
├── skills/<skill-name>/
│   ├── SKILL.md          the workflow: the steps, the output contract and the rules
│   ├── references/       the depth, loaded by intent
│   ├── scripts/          the thin wrapper over the shared command line
│   └── evals/            the evaluation prompts and their assertions
├── tools/parazun/        the command and report layer over the Parazun CLI
├── pyproject.toml        the package of the command and report layer
├── licenses/             the licence text of every source repository
├── scripts/              the checks of the collection
├── .claude-plugin/       the Claude Code plugin manifests
├── .codex-plugin/        the Codex plugin manifest
├── .agents/plugins/      the cross-agent marketplace manifest
├── ATTRIBUTION.md        the source of every skill, its licence and its copyright line
├── LICENSE               the MIT licence of this collection
└── README.md
```

## Attribution and licences

The collection is MIT licensed. The skills that came from other repositories keep the licence of the repository they came from. The licence text and the copyright line of each source are listed below; the full licence texts are in `licenses/`, and the source of every skill is named in [ATTRIBUTION.md](ATTRIBUTION.md).

<!-- BEGIN: the attribution -->
| The source | The license | The copyright |
| --- | --- | --- |
| [nexscope-ai/Amazon-Skills](https://github.com/nexscope-ai/Amazon-Skills) | MIT — [`licenses/MIT-nexscope.txt`](licenses/MIT-nexscope.txt) | Copyright (c) 2026 Nexscope AI |
| [amzn/selling-partner-agentic-toolkit](https://github.com/amzn/selling-partner-agentic-toolkit) | Apache-2.0 — [`licenses/Apache-2.0-amzn.txt`](licenses/Apache-2.0-amzn.txt), [`licenses/NOTICE-amzn.txt`](licenses/NOTICE-amzn.txt) | Copyright Amazon.com, Inc. or its affiliates. |
| [nexscope-ai/eCommerce-Skills](https://github.com/nexscope-ai/eCommerce-Skills) | MIT — [`licenses/MIT-nexscope.txt`](licenses/MIT-nexscope.txt) | Copyright (c) 2026 Nexscope AI |
| [Affitor/affiliate-skills](https://github.com/Affitor/affiliate-skills) | MIT — [`licenses/MIT-Affitor.txt`](licenses/MIT-Affitor.txt) | Copyright (c) 2026 Affitor |
| [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | MIT — [`licenses/MIT-AgriciDaniel.txt`](licenses/MIT-AgriciDaniel.txt) | Copyright (c) 2026 Daniel Agrici (AgriciDaniel) |
| [buluslan/amazon-listing-doctor](https://github.com/buluslan/amazon-listing-doctor) | MIT — [`licenses/MIT-buluslan.txt`](licenses/MIT-buluslan.txt) | Copyright (c) 2026 Buluu@新西楼 |
| [clawic/skills](https://github.com/clawic/skills) | MIT — [`licenses/MIT-clawic.txt`](licenses/MIT-clawic.txt) | Copyright (c) 2026 Ivan G. Davila |
| [luotwo/BSC-Amazon-Rufus-Cosmo](https://github.com/luotwo/BSC-Amazon-Rufus-Cosmo) | MIT — [`licenses/MIT-luotwo.txt`](licenses/MIT-luotwo.txt) | Copyright (c) 2026 |
| [samansalari/Amazon-UK-EU-Skillset](https://github.com/samansalari/Amazon-UK-EU-Skillset) | MIT — [`licenses/MIT-samansalari.txt`](licenses/MIT-samansalari.txt) | Copyright (c) 2026 Saman Salari |
<!-- END: the attribution -->
