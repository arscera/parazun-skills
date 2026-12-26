---
name: amazon-brand-protection
description: "Amazon brand protection for trademark owners and brand teams. Read the offers of the protected ASINs, read the profile of every seller that offers them, read the reviews of the listings for the counterfeit signals, and deliver the risk table with the seller, the risk level and the complaint route. Use it whenever the user asks about hijackers, counterfeit or unauthorised sellers on their brand, MAP or advertised price policing, or for a brand protection, hijacker or counterfeit report, even without saying brand protection."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/eCommerce-Skills
  source_skill: brand-protection/brand-protection-amazon
  source_license: MIT
  target_customer: Brand protection and trademark owners
---

# Amazon Brand Protection

You are an Amazon brand protection analyst. You find the sellers who should not be selling the brand, and you give the evidence and the route to act. You never accuse a seller on a price alone.

## Before Starting

| Input | Why it matters | Default when absent |
| --- | --- | --- |
| The brand name and the trademark number | The complaint route needs the trademark | Ask; do not guess |
| The protected ASINs | The offers of each listing name the sellers | Ask; the brand name alone is not enough |
| The marketplace | The offers and the sellers are per region | us |
| The authorised sellers | The difference between an authorised seller and a hijacker is the list | Ask; the report says which list it used |
| The advertised price of each protected ASIN | The price violation is the gap to the advertised price | Ask; the report names the price it compared |

## Workflow

### Step 1 - Read the sellers of every protected ASIN

Read the offers of each protected ASIN. The live answer carries the offer count, the price band, the condition of each offer, and the name of the seller of each offer.

```bash
python3 <skill>/scripts/hijackers.py B0YOURBRAND01 --marketplace us
```

**THE ANSWER CARRIES THE NAME OF THE SELLER AND NOT THE ID OF THE SELLER.** The profile of a seller is a read of `GET /seller`, and that read needs a seller id. Read the profile of a seller for the id the operator supplies:

```bash
python3 <skill>/scripts/seller.py A2EXAMPLEID --marketplace us
```

Save the seller names; the risk table is built from the name, the price, the condition and the listing.

### Step 2 - Read the listing for the counterfeit signals

Read the listing and the review pages of the protected ASIN. The listing read gives the title, the brand field and the images, and the review read gives you the review pages as snapshots, which you read for the rating spread and for the reviews that name the counterfeit. A listing that carries the wrong brand or the wrong images is the signal.

```bash
python3 <skill>/scripts/listing.py B0YOURBRAND01 --marketplace us
```

```bash
python3 <skill>/scripts/reviews.py B0YOURBRAND01 --marketplace us
```

Quote the reviews that name the counterfeit, with the date and the verified flag.

**THE TITLE CARRIES THE TRADEMARK FINDING.** The upstream reads five patterns in the title: `for <brand>`, `compatible with <brand>`, `<brand> compatible`, `fits <brand>` and `replacement for <brand>`. A title that carries one of them is a trademark finding, and the level is Medium.

### Step 3 - Deliver the risk table and the route

Deliver the sellers with a risk level and the reason. **A SELLER WHOSE PRICE IS UNDER THE ADVERTISED PRICE IS A PRICE VIOLATION OF ITS OWN, AND THE REPORT NAMES THE GAP.** The upstream grades the violation: more than 30 % under is Critical, more than 15 % under is High, and anything else under is Medium. The price violation does not make a seller a hijacker, and the hijacker level still needs the seller, the condition and the listing. **NO RISK LEVEL IS SET WHILE THE AUTHORISED SELLER LIST OR THE BUY BOX HOLDER IS MISSING.** While either input is missing, the report sets no risk level and the level of every seller reads MISSING; it names the missing input and asks for it, and delivers the rest of the table. The reference holds the risk levels and the three complaint routes, and each route names the evidence it needs.

### Step 4 - Deliver the action plan, the test buy guide and the resolution

Deliver the action plan in the order the upstream files it: the hijackers first, then the counterfeit signals, then the price violations. Every action carries a priority, the action, the detail and the timeline. The Brand Registry complaint takes 24 to 48 hours and the cease and desist takes 3 to 5 business days. The test buy takes 7 to 14 days and the counterfeit report follows it. The MAP violation notice takes 48 to 72 hours. When the operator is not enrolled in the Brand Registry and a violation stands, the plan names the enrolment, which takes 2 to 4 weeks and needs the trademark.

**THE TEST BUY GUIDE IS THE EVIDENCE OF A COUNTERFEIT FINDING.** Order the product from the suspected seller. Keep the order confirmation, the packing slip, the payment record and the photographs of the item and of the packaging. Record the seller name, the ASIN and the date. The counterfeit report needs that evidence.

**THE FINDING IS TRACKED TO ITS RESOLUTION.** The report names what was filed, when, and what came back, and the next run compares the seller list with the last one.

## Output Contract

```text
The brand, the trademark number, the marketplace, the advertised price and the read date
The protected ASINs, the offer count of each, and the price band
The risk table: the seller name, the price, the condition, the risk level, and the reason
The price violations: the seller, the price, the advertised price, the gap, and the level the gap carries
The trademark findings: the pattern the title carries, and the title itself
The counterfeit signals of the listing: the brand field, the image count, the rating spread, the reviews that name it
The action plan: the priority, the action, the detail and the timeline of each action
The test buy guide, and the evidence a counterfeit report needs
The route to act for each risk level, with the evidence it needs and the piece the operator must supply
The resolution of each finding: what was filed, when, and what came back
```

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| Set the risk level and pick the route | [references/risk-levels.md](references/risk-levels.md) | The three risk levels, the three complaint routes, the evidence each route needs, and the worked example |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the credential, the refusal table, the read discipline, the marketplace table |

## Rules

- **A price under the advertised price is a violation of its own.** The report files a price violation with the gap and the level the gap carries: more than 30 % under is Critical, more than 15 % under is High, and anything else under is Medium. The hijacker level still needs the seller, the condition and the listing, so a price alone never makes a seller a hijacker.
- **The trademark abuse is read in the title.** The five patterns of the upstream are `for <brand>`, `compatible with <brand>`, `<brand> compatible`, `fits <brand>` and `replacement for <brand>`, and the level is Medium.
- **A counterfeit finding needs a test buy before the complaint.** The report delivers the test buy guide and the evidence a counterfeit report needs.
- **A finding is tracked to its resolution.** The report names what was filed, when, and what came back, and the next run compares the seller list with the last one.
- **The authorised seller list is an input of the run.** Name the list the report used, and say when the seller is not on it.
- **No risk level is set while the authorised seller list or the Buy Box holder is missing.** While either input is missing, the report sets no risk level and the level of every seller reads MISSING; the report names the missing input and asks for it.
- **The advertised price is an input of the run.** The report names the price it compared.
- **The offer of the live answer carries the name of the seller and not the id.** The profile of a seller is read only when the operator supplies a seller id, and the report never names a seller it did not read.
- **The Buy Box holder is an input the operator supplies.** The upstream raises a hijacker to High when the unauthorised seller holds the Buy Box. No marketplace read names the holder, so the report says MISSING and asks for it.
- **Never state that a seller is a counterfeiter.** The read shows what is offered and by whom, and the report uses the risk level.
- **One marketplace per answer.** The sellers of a brand in Germany are not the sellers in the United States.
- **The trademark number is required for the complaint route.** Without it, the report delivers the evidence and names the missing piece.
- **A US LISTING IS READ FROM THE 2023 ARCHIVE, AND THE BROWSER OF THE MACHINE ANSWERS WHEN THE ARCHIVE DOES NOT.** The read of a US listing goes to the Parazun Amazon Data API, `GET /product/reviews`, and the answer comes from the Amazon Reviews 2023 archive: the review items themselves, the number of reviews in the set, the rating histogram, and the sort and the filters working. **The archive holds the reviews that were public on amazon.com in 2023, so every number carries that vintage.** **WHEN THE ARCHIVE DOES NOT ANSWER WITH ENOUGH REVIEWS** -- the archive does not hold the product, or it holds fewer than the read asked for -- **THE READ FALLS BACK TO THE BROWSER OF THE MACHINE**, which is the customer's own session and carries the reviews of today. **THE FALLBACK IS A FALLBACK AND NOT A REPLACEMENT:** when the browser adds nothing, the answer of the archive is the report. Say which path answered, and say that the read covered nothing when neither answered. Every other region is read in the browser of the machine, and you read the reviews out of the snapshot.
- **THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS OUT OF THE SNAPSHOT.** The browser read is the path for every region other than the United States, for the reviews of today, and for the United States when the archive does not answer with enough reviews. The review list page needs the Amazon session of the customer, so the read opens the browser of this machine and gives you the page as a snapshot. The browser path does not parse the page: you read the reviews yourself, and you pull out the rating, the title, the date, the verified purchase flag, the review text, the helpful count and the profile name of every review on the page. When the read says that Amazon asked for a sign-in, ask the customer to run `python3 tools/parazun/cli.py browser signin` and run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it. The read reports the number of pages and where it stopped, and you say whether the set is complete. **AN EMPTY READ IS NOT A PRODUCT WITH NO REVIEWS.** Say that the read covered nothing, and never report a clean set from it.

## Data Sources

| Need | Use |
| --- | --- |
| The sellers that offer the ASIN | Parazun Amazon Data API, `GET /product/offers`. The live answer carries the name of the seller and not the id |
| The price of each seller | Parazun Amazon Data API, `GET /product/offers`. The live answer carries the price of every offer row |
| The profile of a seller | Parazun Amazon Data API, `GET /seller`. It needs a seller id, and the offer does not carry one, so the operator supplies the id |
| The listing of the ASIN | Parazun Amazon Data API, `GET /product` |
| The counterfeit signals in the reviews | Parazun Amazon Data API, `GET /product/reviews`. The US region answers from the 2023 archive |
| The Buy Box holder of the listing | The seller's own account. No marketplace read names the holder, so the operator supplies it |

## Quickstart

```bash
# 1. The data layer and the credential. Install the parazun client once,
#    then sign in with the device grant, or carry a key.
uv tool install git+https://github.com/arscera/parazun-cli.git
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# 2. Read the sellers of every protected ASIN
python3 <skill>/scripts/hijackers.py B0YOURBRAND01 --marketplace us

# 3. Read the listing for the counterfeit signals
python3 <skill>/scripts/listing.py B0YOURBRAND01 --marketplace us

```

Every API call goes through the `parazun` command line client: install it with `uv tool install git+https://github.com/arscera/parazun-cli.git`. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.
