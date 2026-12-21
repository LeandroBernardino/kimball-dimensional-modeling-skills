---
name: kimball-allocated-facts
description: "Distribute higher-grain amounts using governed allocation drivers. Use when designing, reviewing or implementing allocated facts in a dimensional warehouse or BI semantic model."
---

# Allocated facts

## Procedure

1. Choose the target atomic grain and obtain a business-approved driver.
2. Handle zero drivers, excluded rows, rounding residuals and reproducible precision.
3. Write allocated values to line-level facts and retain lineage to original amounts.

## Example

Allocate a 15 shipping charge across lines based on each line's share of total net value, with remainder assigned deterministically.

## Acceptance check

- For every header, allocated amounts must exactly reconcile to the amount being distributed.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Allocated facts](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/allocated-fact/). Original implementation guidance and example; not a reproduction of the source text.
