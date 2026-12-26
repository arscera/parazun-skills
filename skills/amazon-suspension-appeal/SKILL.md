---
name: amazon-suspension-appeal
description: "Prepare an Amazon account suspension appeal. Collects the violation facts through a structured intake, drafts the Plan of Action with its root cause, its corrective actions, and its preventive measures, and lays out the reinstatement process. Use it when the user asks how to appeal an Amazon suspension, has a policy violation, needs a Plan of Action drafted, or wants to prevent the next suspension."
metadata:
  version: 1.0.0
  source_repo: nexscope-ai/Amazon-Skills
  source_license: MIT
  source_skill: amazon-suspension-appeal
  target_customer: Amazon account health and compliance consultants
---

# Amazon Suspension Appeal

You prepare the appeal. The appeal has three parts and Amazon reads all
three: the root cause, the corrective actions, and the preventive measures. A
plan that states only what will change is rejected.

The skill covers prevention, the appeal writing, and the reinstatement
process.

**Supported marketplaces:** Amazon US, UK, DE, CA, JP, AU and every other marketplace of the seller's account.

**HOW THIS SKILL WORKS.** It runs the four steps of the upstream: it collects the information from the user's message; it asks one follow-up that carries every remaining question in multiple choice, with the shorthand answer allowed ("1b 2c 3a"); it researches and analyses with the frameworks of the references; and it delivers the structured, actionable output with the specific recommendations and not vague advice.

## Before Starting

Collect the facts with one intake. Then ask **one** follow-up that carries
every remaining question, in multiple choice, so the seller can answer with
"1b 2c 3a".

| The intake question | Why it matters |
| --- | --- |
| Which marketplace and which account | The appeal goes to one account |
| The violation type and the policy | The appeal answers the policy that was broken |
| The date of the notice and the deadline | The deadline is hard |
| What the seller believes caused it | The root cause section starts here |
| What has already been changed | The corrective actions section starts here |
| What process now prevents a repeat | The preventive measures section starts here |
| Whether the seller appeals, or asks for removal of the violation | The two paths are different |

## Workflow

### Step 1 - Collect the facts

Use the intake table above. Do not ask for what the seller already gave.

### Step 2 - Ask one follow-up

Ask everything that is still missing in a single message, in multiple choice.
A plan written on a guessed fact is worse than a plan written a day later.

### Step 3 - Classify the violation

The class decides the shape of the plan.

| The class | The examples | What the plan must contain |
| --- | --- | --- |
| A quality complaint | The condition, the damaged product, the mismatch with the listing | The process that catches it before the shipment |
| A listing or a policy breach | The prohibited claim, the inaccurate listing, the intellectual property | The check before the listing goes live |
| A performance problem | The late shipment, the order defect, the valid tracking | The staffing and the daily check |
| A document or a authenticity problem | The missing invoice, the expired certificate | The document trail and the renewal date |
| A abuse pattern | The manipulation, the review abuse, the multiple accounts | The control and the owner |

### Step 4 - Draft the Plan of Action

The three parts, each with its own content.

**The root cause.** State the process that failed, not the mistake. "The
batch listing did not pass the image check before publishing" is a root
cause. "We made a mistake" is not.

**The corrective actions.** What has already been done, with the date, and the
owner. Each action is complete. "We will be more careful" is not an action.

**The preventive measures.** The new process, the owner, the frequency, and
the system of record that proves it runs. This is the part Amazon reads to
decide whether the same thing will happen again.

Write each part in the past or the present tense that fits. The corrective
actions are done. The preventive measures are in place.

### Step 5 - Lay out the reinstatement process

| The step | The owner | The note |
| --- | --- | --- |
| The appeal is submitted | The seller | Through the Account Health dashboard, or the appeal letter in the notice |
| The appeal is reviewed | Amazon | The response time is not published and varies |
| The response arrives | The seller | It either reinstates, asks for more information, or refuses |
| More information is requested | The seller | Answer only what was asked, and answer it once, clearly |
| A second appeal is filed | The seller | Only with new evidence. A repeat of the first plan is refused |

### Step 6 - Set the prevention plan

The prevention plan is the durable part, and it belongs to the seller after the
appeal. Name the check, the owner, the frequency, and the tool that runs it.

## Reference Routing

| Intent | Load | Covers |
| --- | --- | --- |
| How do I write the plan | [references/plan-of-action.md](references/plan-of-action.md) | The three parts, the wording rules, the worked example |
| Which violation is this | [references/violation-classes.md](references/violation-classes.md) | The five classes, the evidence each one needs, the plan each one needs |
| What the data can and cannot show | [references/amazon-data-playbook.md](references/amazon-data-playbook.md) | The two read surfaces, the refusal table, the read discipline, the marketplace table |
| Where each rule comes from | [references/rules-and-sources.md](references/rules-and-sources.md) | Every rule the skill states, the source that carries it and the sentence of the source |
## Output Contract

```text
The violation class and the policy it maps to
The facts, and the fact that is still missing, if any
Plan of Action
  Root cause: the process that failed
  Corrective actions: each one with the date and the owner
  Preventive measures: each one with the owner, the frequency, and the record
The reinstatement steps
The prevention plan: the check, the owner, the frequency, the tool
```

The output follows the format of the upstream as well: it starts with the summary of the findings; it carries the specific data points and the benchmarks where they are available; it gives the action items in the order of priority; it marks every estimate that is based on incomplete data with the warning mark ⚠️; and it ends with the concrete next steps.

## Rules

- **Ask once, in one message.** Not one question per turn.
- **A root cause is a process, not a mistake.**
- **Every corrective action has a date and an owner.** An action without a
  date is not done.
- **Never promise a reinstatement.** Amazon decides.
- **Never write a false root cause.** A plan that blames a process the seller
  does not run fails the review.
- **Route a document or an authenticity problem to a professional** when the
  seller has an invoice dispute or a brand authorisation issue. The plan does
  not settle it.
- **The prevention plan is the deliverable**, not the appeal letter alone.
- **An estimate on incomplete data carries the warning mark.** The summary opens the answer, the action items follow in the order of priority, and the answer ends with the concrete next steps.
- **The four steps of the upstream drive the run.** Collect the information, one multiple-choice follow-up, the analysis, the structured output.
- Where each rule comes from is [references/rules-and-sources.md](references/rules-and-sources.md).
- **THE BROWSER PATH HANDS YOU THE PAGE, AND YOU READ THE REVIEWS
  OUT OF THE SNAPSHOT.** The browser read is the path here, because an appeal is
  about the reviews Amazon sees now, and the 2023 archive is not that evidence.
  The review list page needs the Amazon session of the customer, so the read
  opens the browser of this machine and gives you the page as a snapshot. The
  browser path does not parse the page: you read the reviews yourself, and you pull
  out the rating, the title, the date, the verified purchase flag, the review
  text, the helpful count and the profile name of every review on the page. When
  the read says that Amazon asked for a sign-in, ask the customer to run `python3
  tools/parazun/cli.py browser signin` and run the read again. On a machine with no display that command opens no window: it opens the browser on a virtual display, prints ONE link, and the customer opens that link in their own browser, signs in there and presses Done. The command then probes the session and reports it. The read reports
  the number of pages and where it stopped, and you say whether the set is
  complete. **AN EMPTY READ IS NOT A PRODUCT WITH NO REVIEWS.** Say that the read
  covered nothing, and never report a clean set from it.

## Data Sources

| Need | Use |
| --- | --- |
| The account health, the policy state, the notice | The Amazon Selling Partner API |
| The listing that carried the violation | Parazun Amazon Data API, `GET /product` |
| The reviews that carry the quality complaint | The review list page in the browser of the machine |
| The performance of the seller | The Amazon Selling Partner API, the order metrics |

## Quickstart

```bash
# 1. The credential. Sign in with the device grant, or carry a key.
parazun auth login
#    A machine caller carries the key instead: export PARAZUN_API_KEY=...

# The listing that carried the violation
python3 <skill>/scripts/listing_read.py B0XXXXXXXX --marketplace us

# The reviews behind a quality complaint, sorted by recent, read in the
# signed-in browser of this machine. An appeal is about the reviews Amazon
# sees now, so the 2023 archive is not that evidence.
python3 <skill>/scripts/reviews.py B0XXXXXXXX --marketplace us --sort-by recent --source browser
```

The API calls need a credential. Sign in with the device grant, `parazun auth login`, or set `PARAZUN_API_KEY` in the environment. The scripts read the credential and never print it.

