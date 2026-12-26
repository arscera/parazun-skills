# Discoverability

A listing is discoverable when Amazon can find it and can show it. The two
are separate, and the skill tests them in that order.

## The states

| State | What it means | What it causes |
| --- | --- | --- |
| Discoverable and indexed | Amazon can find the listing | It can appear in search |
| Indexed but not surfaced | Amazon knows the listing and does not show it | It can appear for a narrow query |
| Not indexed | Amazon cannot find the listing | It appears nowhere |

## The content gaps that block indexing

A gap is a missing piece of the content. It is different from an issue, and
the difference matters.

| The gap | What the shopper sees | What the fix is |
| --- | --- | --- |
| No main image | A listing with no picture | The main image, on white, of the product alone |
| No title | A listing with no name | The title, with the brand and the product noun |
| No bullets | A listing with nothing to read | The five bullets |
| A missing required attribute | A listing that cannot be bought or indexed | The attribute, from the product type definition |
| A title with a banned word | A listing that is suppressed | The title, rewritten |
| A category the seller is not approved for | A listing that stays hidden | The approval, or the category |

**A gap can carry no issue at all.** An empty issue list with a missing main
image is still a gap. Do not read "no issues" as "fine".

## The issue against the gap

| It is an issue when | It is a gap when |
| --- | --- |
| Amazon raised a formal issue with a policy reference | The content is missing or weak and no issue exists |
| The fix is in the issue resolution flow | The fix is a content edit |
| The listing has a suppression state | The listing is merely weak |

A reported issue is handed to the listing-issues workflow. A gap is fixed
here.

## The order of the work

1. Confirm the discoverable status.
2. If not discoverable, find the content gap. Fix the gap first.
3. If discoverable, the content is weak. Move to the content review.
4. If the content is strong and the listing still does not show, the problem
   is relevancy, not content. Say so, and read the search page for the target
   term.

## The relevancy proxy

Search the seller's target keywords and look for the ASIN on the page. The
position is an indicator of relevancy, not a guarantee of rank. The catalogue
search by keywords operation is not on the gateway yet, so the proxy comes
from the marketplace read.

A proxy has three states: present and high, present and low, or absent. An
absent ASIN on the target term is a relevancy finding. It is not a rank
guarantee, and it is not a promise that a title change will fix it.
