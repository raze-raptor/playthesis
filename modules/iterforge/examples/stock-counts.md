# Worked example · Stock counts

A warehouse receives several counts for each product. A zero means the shelf is empty. A blank means nobody checked. Treating both as zero can trigger an unnecessary reorder.

## Try it in a fresh chat

Copy the prompt below into an agent with Iterforge installed.

```text
Use Iterforge to build a reusable stock-count import workflow.
Sum repeated SKUs, preserve measured zeros and flag missing counts
with their original CSV line number. Sort totals by SKU.
Use this fixture only. Keep the source unchanged.

Input CSV
sku,count
A,2
B,0
A,3
C,

Reference totals
sku,count
A,5
B,0

Reference exceptions
line,sku,reason
5,C,missing count

Show the baseline, the smallest useful change and the rerun.
Return the reusable procedure separately from this trial.
```

## What to look for

| Check | Defaulting blanks to zero | Checking for blanks first |
| --- | --- | --- |
| Repeated SKU | A totals 5 | A totals 5 |
| Measured zero | B stays at 0 | B stays at 0 |
| Missing value | C appears as 0 | C is excluded from totals |
| Audit trail | No exception | Line 5 identifies C |

The key decision happens **before numeric conversion**. Once a blank becomes zero, the importer cannot tell whether the shelf was checked.

## Reusable procedure

1. Map the identifier and quantity columns. Keep the source line number.
2. Trim the raw quantity. If empty, record the line, identifier and reason, then skip aggregation for that row.
3. Parse valid quantities, including zero. Flag invalid values for review.
4. Sum by identifier and sort the totals. Return exceptions separately.
5. Check that every input row contributed to a total or appears in the exception report exactly once.

## Test a second case

Add `B,` on line 6. The total for B must stay at zero and the exception report must include both lines 5 and 6. This catches workflows that drop an entire SKU when just one reading is missing.

This example illustrates the feedback loop. Production imports also need explicit rules for negative counts, numeric formats and duplicate submissions.
