# Listing Copy Rules

The four slots, the budgets, and the pattern of each slot. These are the
rules that keep a listing readable, indexable, and inside the policy.

## The four slots

| Slot | What it carries | The budget | The rule |
| --- | --- | --- | --- |
| The title | The name of the product | About 200 characters on most categories | The brand, the product noun, the highest-volume qualifier, the attribute that separates it |
| The bullets | Five benefit lines | About 500 characters each | One benefit per bullet, each opening with a capitalised phrase, each carrying one concrete fact |
| The description | The long prose | About 2000 characters on most categories | The use, the specification, and the objection the bullets do not answer |
| The backend terms | The words with no visible slot | 249 bytes in most categories | No repeat of a title word, no brand name, no punctuation |

## The title pattern

```text
[Brand] [Product noun] [qualifier] [differentiating attribute]
```

For example, a portable blender might read "Acme Portable Blender 20 oz
Personal Smoothie Maker with Six Blades". The brand is first because the
brand is the search term that carries the highest intent from a returning
buyer.

**The rules that get a title suppressed:**

- A temporary claim: "best", "cheapest", "sale", "new", "2026 edition".
- A promotional claim: "free shipping", "buy one get one".
- A subjective superlative: "amazing", "perfect".
- A competitor brand name.
- A price, a discount, or a coupon.
- Exceeding the category limit.
- More than two repetitions of the same word.

## The bullet pattern

Each bullet is three parts: the phrase, the benefit, and the fact.

```text
[Capitalised phrase]: [the benefit]. [the concrete fact].
```

For example, "Six stainless steel blades: blends frozen fruit in 20 seconds
without stopping. The blades are removable and dishwasher safe."

**The rules for a bullet:**

- One benefit. Two benefits in one bullet means neither is read.
- One concrete fact. "High quality" is not a fact. "Stainless steel" is.
- No superlative and no comparative against a competitor.
- A claim that needs a certificate is a compliance change. Run the gate.

## The description

The description answers three questions, in this order:

1. **What is it and who is it for.** The first two sentences.
2. **How it works.** The mechanism, the specification, the size, the material.
3. **The objection.** The thing the shopper is worried about and the reason it
   does not apply.

The description is indexed, so it carries the long-tail terms naturally. It
does not need the keyword stuffing that the backend terms carry.

## The backend terms

- No word that already appears in the title, the bullets, or the description.
- No brand name, yours included.
- No punctuation, no "best", no "cheap", no "sale", no subject lines.
- Lower case, space separated, under 249 bytes.

A backend term block that repeats the title wastes the whole budget. The
budget is small enough that one wasted word is a real loss.

## The read-back check

After a write, read the listing back and confirm the title, the bullet count,
and the backend terms. Amazon edits listings asynchronously, so a read right
after a write can return the old copy. Read again after a pause before you
report a verified state.
