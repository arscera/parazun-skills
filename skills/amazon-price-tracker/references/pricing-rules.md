# The Pricing Rules

The shape of a rule, and the four things every rule needs.

## The shape

```text
when   <the trigger>
and    <the condition>
and    <the limit>
then   <the action>
never  <the floor>
review <the date>
```

A rule with fewer than four of these lines is not a rule. It is a note.

## The four things every rule needs

### 1. The floor

The floor is written into the rule, not held in the operator's head.

```text
never  below the landed cost + the fees + the target profit
```

### 2. The cap

| The cap | The value | The reason |
| --- | --- | --- |
| The size of one move | 10 percent | A bigger jump loses the position and the trust of the buyer |
| The moves in a day | One per ASIN | Two moves hide the effect of each |
| The floor | Never crossed | The floor is not a target |

### 3. The review date

Every rule says when it is read again. A rule with no review date never gets
turned off, and a rule that is never read is a rule that keeps running.

### 4. The escape

A rule that has fired twice in a day stops and reports. Two firings in a day
means the market moved, or the rule is wrong. Either way, a person decides
the next move.

## The rule families

| The family | The trigger | The action |
| --- | --- | --- |
| The competitor follow | The lowest offer price of the ASIN falls | Move to the lowest offer price minus the stated margin, if the floor allows it |
| The stockout window | The availability of the competitor leaves the in-stock state | Raise, by the stated percentage, for the stated window |
| The promotion end | The promotion on the competitor ends | Return to the reference price, if the reference is still valid |
| The margin guard | The computed margin falls below the target | Lower to the floor and stop |
| The Buy Box recovery | The holder of the Buy Box changes | The trigger is read in the seller's own account. No read of this collection carries it, so the rule names that source and the watch does not arm it |

## The report of a rule

```text
The rule, in the shape above
The state: armed, paused, or finished
The firings: the date, the trigger, the before, the after
The effect: what the read-back showed
The next read: the date
```

## The rules of the set

- **The margin floor is absolute.** No rule prices below the floor, and the
  floor is written into the rule.
- **Every rule has a review date, and a rule that fires twice in a day stops.**
  The escape stops it, and a person decides the next move.
- **A rule that has no read-back result is marked as such.** An unevaluated
  rule is not a rule that works.
- **Never write a rule that changes the price and the campaign in the same
  step.** Two changes at once hide each other.
