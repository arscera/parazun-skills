# The Plan of Action

The three parts Amazon reads, and the wording rules for each.

## The three parts

### 1. The root cause

**The root cause is a process that failed, not a mistake that happened.**

| It is a root cause | It is not a root cause |
| --- | --- |
| "The batch listing did not pass the image check before publishing" | "We made a mistake" |
| "The supplier was never asked for the test certificate" | "We did not know we needed it" |
| "The weekly account health check does not happen" | "We were busy" |
| "The packing list did not match the purchase order" | "The order was wrong" |

Write the process in the past tense when the process has already been fixed,
and in the present tense when the root cause is still live.

### 2. The corrective actions

What has already been done. Each action carries a date and an owner.

```text
1. The image check was added to the batch listing process on 12 November.
   The owner is the listing manager. The check runs before every publish.
2. The supplier was asked for the test certificate on 13 November and the
   certificate was received on 18 November. The owner is the compliance lead.
3. The account health check moved to a weekly calendar slot on 14 November.
   The owner is the account manager.
```

**An action without a date is not done.** An action without an owner will not
happen again.

### 3. The preventive measures

The new process, the owner, the frequency, and the record that proves it runs.

| The field | The example |
| --- | --- |
| The process | The image check runs before every listing publish |
| The owner | The listing manager |
| The frequency | Every publish |
| The record | The check is logged in the publish log, and the log is reviewed monthly |

**This is the part Amazon reads.** The corrective actions say what happened.
The preventive measures say whether it will happen again.

## The wording rules

| The rule | The reason |
| --- | --- |
| No excuse | An excuse is read as an admission that the process still fails |
| No promise about the future without a process | "We will be more careful" is not a measure |
| No new claim about compliance | A new claim creates a new question |
| Plain language | The reader is an account manager, not a lawyer |
| One page | A long plan is not read |

## The worked example

```text
Root cause
The third-party listing tool published the batch without an image
validation step, so the 14 listings in the batch went live with a main
image that carried a watermark.

Corrective actions
1. The 14 affected listings were corrected on 4 November, and the
   watermark was removed. The owner is the listing manager.
2. The listing tool was taken out of the publish path on 5 November. The
   owner is the operations lead.
3. The inventory of 1,900 listings was checked on 7 November, and 37 more
   with a watermark were corrected. The owner is the listing manager.

Preventive measures
1. Every publish now runs a watermark and a white background check before
   the listing goes live. The owner is the listing manager. The check runs
   on every publish, and the result is written to the publish log.
2. The publish log is reviewed on the first Monday of every month. The
   owner is the operations lead. The review checks that every publish in the
   month has a check result.
```

## The rule

**A plan with a root cause and no preventive measure reads as an excuse.**
Amazon has seen the root cause before. It wants to know what stops it.
