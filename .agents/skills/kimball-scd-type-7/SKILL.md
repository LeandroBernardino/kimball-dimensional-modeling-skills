---
name: kimball-scd-type-7
description: "Provide dual current and historical join paths for the same fact. Use when designing, reviewing or implementing type 7: dual type 1 and type 2 dimensions in a dimensional warehouse or BI semantic model."
---

# Type 7: Dual Type 1 and Type 2 dimensions

## Procedure

1. Retain both entity durable ID and dimension version surrogate on each fact.
2. Expose a current-only view keyed by durable identity and a historical view keyed by surrogate.
3. Choose the correct perspective according to the business question.

## Example

FactClaim joins a single current customer row for today's sector or the original version for sector at claim time.

## Acceptance check

- Test the durable-key view is unique after filtering current rows and both paths preserve fact totals.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Type 7: Dual Type 1 and Type 2 dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-7/). Original implementation guidance and example; not a reproduction of the source text.
