# The Searchable Content

The four slots Amazon reads for a query. Each one has a job, and each one has
a rule that a change can break.

## The slots

| Slot | What Amazon reads it for | The rule |
| --- | --- | --- |
| The title | The primary match field | The head term, the product noun, and the brand, in that order |
| The bullet points | The secondary match field and the feature matches | The feature nouns, written as phrases a shopper would type |
| The description | The long-tail matches | The use case, the specification, and the natural language |
| The generic keywords | The backend match field | The words with no visible slot |

## The length limits

These numbers are the collection's read of the marketplace limits on
2026-12-18, and NOT a rule the upstream states: the upstream says only to stay
within the policy and the length limit. The limit of a category is read from
the category, and the seller's own account is the authority.

| Slot | The limit | The note |
| --- | --- | --- |
| The title | 200 characters on most categories, and some categories cap at 50 or 75 | Read the category limit, do not assume 200 |
| The bullets | 500 characters each on most categories | The limit is per bullet |
| The description | 2000 characters on most categories | A long description that repeats the title wastes the space |
| The generic keywords | 249 bytes in most categories | Bytes, not words. A multi-byte character costs more than one |

## The relevancy rules

- **The head term belongs in the title.** A term that appears only in the
  backend is a weak match.
- **A feature term belongs in the bullet that owns the feature.** A feature
  scattered across two bullets is matched against neither.
- **A use-case term belongs in the description.** That is where a shopper
  writes the use case.
- **One term, one slot.** Repeating a term in three slots does not make the
  listing match it better. It wastes the budget and looks like stuffing.

## The change that needs the compliance gate

These changes turn a search edit into a compliance change:

| The change | Why it needs the gate |
| --- | --- |
| Adding a regulated claim word | The claim needs a certificate |
| Changing the category | The category decides the compliance rules |
| Changing the condition | The condition decides the rules |
| Replacing or removing an image | The image may carry the claim or the certification |
| Changing an identifier, the GTIN, the UPC, or the EAN | The identifier ties to the compliance file |

These changes do not need the gate:

- A wording change that keeps the same meaning.
- A keyword that adds no claim.
- A punctuation change.
- A typo fix.
- A title rewrite that keeps every factual claim the same.

## The measurement

After the write, read the listing back and confirm the copy. Then read the
target term on the search page and note where the ASIN sits. That position is
an indicator. A movement of one or two positions on one read is noise.

The read-back date matters more than the read itself. Amazon indexes on its
own schedule, and a check on the same day as the write measures the queue,
not the change.
