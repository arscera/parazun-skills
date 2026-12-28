# The backend rules

## Contents

- The byte budget
- The rules of the set
- Where each rule comes from
- The exclusions
- What the field documentation changed
- The open points

## The byte budget

The upstream states a 250-byte limit for the backend search terms field. The
field reference of the target marketplace in Seller Central is the authority
for that marketplace; when the two differ, the field wins.

**THE FIELD OF AMAZON US IS 249 BYTES, AND A FIELD OVER THE LIMIT IS NOT
INDEXED.** "Keyword attributes explained" (Seller Central, US, read 2026-12-28)
gives Search Terms (`generic_keywords`) a length limit of 249 bytes and says
the field "should be less than 250 bytes long"; "If it exceeds the limit, the
attribute is completely ignored by Amazon Search". A set that fills 250 bytes
is a set Amazon does not index, so the default budget of this skill is 249.
Every other keyword field is cut at its limit instead: Amazon Search "indexes
up until the length limit and ignores any excess".

**THE COUNT IS IN BYTES, NOT IN CHARACTERS.** The upstream says 250 bytes in
one place and 249 to 250 characters in another. A byte is not a character
outside the Latin script, so the count beside the set is the byte count.

## The rules of the set

1. **A term already in the listing copy is out.** The title, the bullets, the
   description and the subject fields are all indexed.
2. **A brand name is out.** Your own brand and the brands of other sellers are
   both prohibited in the field, and a violation can suppress the ASIN and put
   the health of the selling account at risk.
3. **A word appears once in the set.** The index reads the set and not the
   phrase, and a repeated word costs bytes.
4. **The set uses the whole budget.** Fill the field with the terms that pass
   the rules; when they do not fill it, say so and name what would.
5. **The variants the shoppers type are in the set.** A synonym, a spelling
   variation and an abbreviation the shopper types each earn their bytes. A
   plural earns its bytes only when the singular is not in the set, because
   the field asks for either form and a repeated word costs bytes. A hyphen is
   punctuation, so a hyphenated variant is written as two words.
6. **The string is separated by spaces and carries no punctuation.** The byte
   count is the count of the string the seller pastes.

## Where each rule comes from

| The rule | Stated in | It comes from | The sentence it comes from |
| --- | --- | --- | --- |
| A term already in the listing copy is out | the skill, the reference | the upstream, line 421 | Never duplicate keywords from title, bullets, or description |
| A brand name is out | the skill, the reference | the collection, the field documentation of Seller Central, read 2026-12-28 | Your brand or other brand names |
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
| A brand name, yours or another seller's | A trademark claim and a policy violation | 2 |
| A word the set already holds | It costs bytes | 3 |
| A variant the shoppers do not type | It earns no byte | 5 |

## What the field documentation changed

"Use search terms effectively" (Seller Central, US, read 2026-12-28) was read
against the rules of this set, and three of them changed:

- **The budget.** The default is 249 bytes and not 250, and a field over the
  limit is ignored by Amazon Search instead of being cut.
- **The brands.** The field prohibits your own brand as well as the brands of
  other sellers, so the rule names every brand name.
- **The variants.** The field asks for either the singular or the plural, asks
  for no repetition and carries no punctuation, so a plural is in the set only
  when the singular is not, and a hyphenated variant is written as two words.

The page names other prohibited words that the rules of this set do not carry.
The seller checks the current policy of the marketplace before the field is
written.

## The open points

**The subjective claim.** The upstream lists best [product] as a
purchase-intent term, and it also asks that every keyword is compliant with
Amazon policy. The two do not agree, so this skill does not decide it: the
seller checks the current policy of the marketplace, and the answer decides
whether a term like best kettle goes in.

**The byte budget of the marketplace.** The upstream states 250 bytes and the
field of Amazon US states 249 (read 2026-12-28). The field reference of the
target marketplace is the authority, and another marketplace may state another
limit.

**The competitor backend field.** A competitor backend field is not public.
The competitive read of this skill is the result count of the head terms, and
nothing more. A search row carries no brand, so the read carries no brand set
and the brands of the exclusion come from the seller or from a product read.
