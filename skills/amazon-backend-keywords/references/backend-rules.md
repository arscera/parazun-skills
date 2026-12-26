# The backend rules

## Contents

- The byte budget
- The rules of the set
- Where each rule comes from
- The exclusions
- The open points

## The byte budget

The upstream states a 250-byte limit for the backend search terms field. The
field reference of the target marketplace in Seller Central is the authority
for that marketplace; when the two differ, the field wins.

**THE COUNT IS IN BYTES, NOT IN CHARACTERS.** The upstream says 250 bytes in
one place and 249 to 250 characters in another. A byte is not a character
outside the Latin script, so the count beside the set is the byte count.

## The rules of the set

1. **A term already in the listing copy is out.** The title, the bullets, the
   description and the subject fields are all indexed.
2. **A competitor brand is out.** A brand of another seller in the backend is
   a takedown risk and a trademark claim.
3. **A word appears once in the set.** The index reads the set and not the
   phrase, and a repeated word costs bytes.
4. **The set uses the whole budget.** Fill the field with the terms that pass
   the rules; when they do not fill it, say so and name what would.
5. **The variants the shoppers type are in the set.** A plural, a spelling, a
   hyphenation and an abbreviation the shopper types each earn their bytes.
6. **The string is separated by spaces and carries no punctuation.** The byte
   count is the count of the string the seller pastes.

## Where each rule comes from

| The rule | Stated in | It comes from | The sentence it comes from |
| --- | --- | --- | --- |
| A term already in the listing copy is out | the skill, the reference | the upstream, line 421 | Never duplicate keywords from title, bullets, or description |
| A competitor brand is out | the skill, the reference | the upstream, line 368 | All keywords relevant to product and compliant with Amazon policies |
| A word appears once in the set | the skill, the reference | the upstream, line 69 | Apply deduplication and optimization techniques to maximize keyword coverage within 250-byte limit |
| The set uses the whole budget | the skill, the reference | the upstream, line 419 | Always use 249-250 characters for maximum keyword coverage |
| The variants the shoppers type are in the set | the skill, the reference | the upstream, line 215 | Strategic mix to capture both search patterns |
| The string is separated by spaces and carries no punctuation | the skill, the reference | the collection, the field format of Seller Central, read 2026-12-06 | none |
| The reads that were not made are named | the skill | the collection, this repair, read 2026-12-06 | none |
| A term is never removed because the product ranks for it | the skill | the collection, this repair, read 2026-12-06 | none |

## The exclusions

| The term | Why it is out | The rule |
| --- | --- | --- |
| A term in the title, the bullets or the description | Already indexed | 1 |
| A brand of another seller | A trademark claim | 2 |
| A word the set already holds | It costs bytes | 3 |
| A variant the shoppers do not type | It earns no byte | 5 |

## The open points

**The subjective claim.** The upstream lists best [product] as a
purchase-intent term, and it also asks that every keyword is compliant with
Amazon policy. The two do not agree, so this skill does not decide it: the
seller checks the current policy of the marketplace, and the answer decides
whether a term like best kettle goes in.

**The byte budget of the marketplace.** The upstream states 250 bytes. The
field reference of the target marketplace is the authority.

**The competitor backend field.** A competitor backend field is not public.
The competitive read of this skill is the result count and the brand set of
the head terms, and nothing more.
