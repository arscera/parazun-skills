# From Terms to a Listing

The keyword set becomes a listing through four slots. Each slot has a rule
that the shopper's query meets in a different way.

## The four slots

| Slot | What it is | Budget | Rule |
| --- | --- | --- | --- |
| Title | The name of the product | About 200 characters on most categories | The brand first, then the product noun, then the highest-volume qualifier, then the attribute that separates it |
| Bullets | Five benefit lines | About 500 characters each | One benefit per bullet, each starting with a capitalised phrase, each carrying a concrete fact |
| Description | The long prose | No fixed limit | The story of the use, the specification, and the objection the bullets do not answer |
| Backend search terms | The words with no visible slot | 249 bytes in most categories | No repeats of the title, no brand name, no punctuation |

## The order to use the terms

1. **Head terms** go in the title, in descending order of demand. A head term
   with no place in the title has no place in the listing.
2. **Mid terms** go in the bullets, in the bullet that matches the intent.
3. **Long-tail terms** go in the backend terms, and in the description where
   they read naturally.
4. **Terms that are already visible in the title** do not go in the backend
   terms again. Amazon indexes the visible text.

## The rules that earn a suppression

- **A repeated word in the backend terms.** It wastes the byte budget.
- **A brand name in the backend terms, your own included.** The field prohibits
  your own brand and the brand names of other sellers. A competitor brand name
  in the title is a trademark issue and a policy issue.
- **A temporary claim.** Words like "best", "cheapest", "sale", and "new"
  in the title can trigger a suppression.
- **A subjective claim in the bullet.** "Amazing" is not a fact. "Holds
  2 litres" is.
- **A title longer than the category limit.** The limit is a suppression.

## The coverage measure

Coverage is the share of the target terms that appear in the title, the
bullets, or the backend terms.

```text
coverage = (terms found in the listing) / (terms in the target set) x 100
```

Report the coverage as a percentage and as a count, and list the terms that
are missing. A coverage number with no missing-term list is not a report.

## The check after the write

Read the listing back from the API and confirm:

- The title is the title that was written.
- The bullet count is the bullet count that was written.
- The backend terms carry no brand name and no repeated title word.

Amazon edits listings asynchronously. A read straight after a write can return
the old copy. Read again after a pause before you report a verified state.
