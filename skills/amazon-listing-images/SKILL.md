---
name: amazon-listing-images
description: "Plan the image set of an Amazon listing. Writes the visual strategy from the customer and the competition, the shot list with the technical specifications for every slot, the infographic and mobile design standards, the A and B test protocol, the compliance checklist, the timeline and the ROI arithmetic, and the measurement plan that decides which image stays. Use it when the user asks for the Amazon images, the image set, the photo brief, the infographic plan, the main image rules, or how to improve the images of a listing."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-listing-images
  target_customer: Amazon content and photography studios
---

# Amazon Listing Images

You plan the images, you do not shoot them. The deliverable is the strategy
plan of the upstream: the customer and the competitive analysis, the seven
slots with a brief for each, the design standards, the compliance checklist,
the timeline, the ROI arithmetic and the test protocol that decides which
image stays.

## Before Starting

| Input | Why it matters | Default |
| --- | --- | --- |
| The product | The subject of every shot | Ask |
| The category | The main image rules and the image count change | Ask |
| The target audience | The scene, the model, and the visual language | Ask |
| The primary goal | Conversion, brand, or differentiation changes the sequence | Conversion |
| The competitor set | The gap that the set must fill | Read the search page of the category term |
| The current image set of the listing | The gap against the seven slots | Read the listing |

## Workflow

### Step 1 - Visual strategy development and customer research analysis

```bash
python3 <skill>/scripts/landscape.py "stainless steel water bottle" --marketplace us --limit 10
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us
```

Read the target customer, the competitive visual landscape and the customer
journey before the shot list:

- The target customer: the demographics, the shopping behaviour, the visual
  preferences, the decision factors, the mobile usage and the competition
  analysis.
- The customer journey: discovery, interest, consideration, decision,
  purchase, and the image that carries each stage.
- The conversion psychology: the colour psychology, the visual hierarchy, the
  trust signals and the emotional triggers.
- The competitive visual analysis: one row per competitor with its image
  strategy, its strengths, its weaknesses and the opportunity it leaves.

### Step 2 - Professional image creation and technical implementation

Write the shot list with one brief per slot, the seven slots of the upstream:
the main image, the feature and scale reference, the in-use demonstration, the
detailed feature infographic, the comparison, the lifestyle integration and the
trust signals and social proof. Every slot carries its objective, its
composition, its technical specifications, its compliance note and its mobile
optimisation.

Write the infographic layout with the proportions of the upstream: a header of
about 25 per cent with the product and the key benefit, a body of about 60 per
cent with a grid of four features, and a footer of about 15 per cent with the
call to action and the trust signal. The mobile rules are part of the brief: a
font of at least 24 points, a contrast of at least 4.5 to 1, one message per
image, and a file size under 10 MB.

```bash
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us
```

### Step 3 - Performance monitoring and continuous visual optimisation

Write the A and B test protocol: the four test categories (the main image, the
infographic, the lifestyle scene and the feature emphasis), the hypothesis, the
single variable, the sample size, the duration and the decision. Name the five
metrics the upstream tracks: the conversion rate, the click-through rate, the
session duration, the bounce rate and the mobile performance. The measurement
plan of `references/measurement-plan.md` holds the traffic floor and the
window.

### Step 4 - The timeline, the ROI and the next actions

Write the four phases of the upstream with their weeks, the investment lines
(the photography, the design, the testing and the ongoing management), the
expected returns, the ROI arithmetic and the success metrics. Close with the
next actions.

## Output Contract

```text
## Amazon Listing Images Strategy Plan
**Product:** [Product Name] | **Category:** [Category] | **Target Audience:** [Demographics] | **Primary Goal:** [Conversion/Brand/Differentiation]

### Visual Strategy & Customer Psychology Analysis
The target customer profile, the visual strategy framework with the customer journey, the conversion psychology application

### Comprehensive Shot List & Photography Plan
Image 1 the hero shot, Images 2 to 7, each with its objective, composition, technical specs, quality requirements and compliance

### Advanced Image Design Strategy
The mobile optimisation framework, the infographic layout framework, the visual design standards

### Competitive Analysis & Differentiation Strategy
The competitor table, the differentiation strategy, the market gap analysis

### A/B Testing & Performance Optimization Strategy
The four test categories, the testing protocol, the five performance metrics

### Technical Implementation & Compliance
The technical specifications, the compliance checklist, the quality assurance standards

### Implementation Timeline & Resource Planning
Phase 1 to Phase 4, with the weeks and the tasks

### ROI Analysis & Business Impact Assessment
The investment breakdown, the expected returns, the performance measurement framework, the long-term value

### Next Actions
```

`references/image-strategy.md` holds every block with the numbers of the
upstream, and the table of where each rule comes from.

## Limitations

- The image creation requires manual design and photography, and the skill
  does not generate an image.
- The optimisation analysis is manual, and the API carries no conversion
  metric.
- The A and B test is set up and read by the seller, from the business
  reports.
- The performance tracking is limited to the metrics the seller supplies.
- The competitive analysis is a read of the listings the commands return.

## Rules

- **The main image is the product alone on pure white.** Every other slot can
  carry text and props. The main image cannot.
- **The main image carries the customer's first impression.** The hero shot
  is the click.
- **The set is designed mobile first.** Most Amazon traffic is a phone
  screen.
- **The infographic carries the features, the benefits and the comparison.**
- **The set is tested systematically.** A test changes one variable.
- **The visual brand stays consistent across the image set.**
- **The competitor visual strategy is monitored.** The gap is the
  opportunity.
- **A claim on an image is a compliance change.** Run the compliance gate
  before the brief goes out.
- **Below the traffic floor, say the sample was too small.** Do not report a
  winner from noise.

## Data Sources

| Need | Use |
| --- | --- |
| The images of the listing | Parazun Amazon Data API, `GET /product` |
| The competitor set and its rows | Parazun Amazon Data API, `GET /search` |
| The category of the listing | Parazun Amazon Data API, `GET /product` |
| The rating and the review count that the images must support | Parazun Amazon Data API, `GET /product` |
| The compliance gate for a claim on an image | The amazon-listing-compliance skill in this collection |

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| What are the image rules | [references/amazon-image-rules.md](references/amazon-image-rules.md) | The main image rules, the slot rules, the pixel rules, the suppression reasons |
| How do I know which image won | [references/measurement-plan.md](references/measurement-plan.md) | The click-through read, the conversion read, the traffic floor, the windows, the test protocol |
| What the strategy plan holds, and where each rule comes from | [references/image-strategy.md](references/image-strategy.md) | The nine blocks of the upstream plan, the design standards, the ROI arithmetic, the timeline and the rule table |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The competitor set of the category term
python3 <skill>/scripts/landscape.py "stainless steel water bottle" --marketplace us --limit 10

# The current image set of a listing
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us
```

The API calls need a credential. Sign in with the device grant, `parazun auth
login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the
credential and never print it.
