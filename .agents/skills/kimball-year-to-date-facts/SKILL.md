---
name: kimball-year-to-date-facts
description: "Calculate cumulative period metrics at query time rather than duplicating them in the base fact. Use when designing, reviewing or implementing year-to-date facts in a dimensional warehouse or BI semantic model."
---

# Year-to-date facts

## Procedure

1. Store atomic or periodic additive inputs.
2. Use governed calendar and fiscal boundary logic to derive YTD or period-to-date.
3. Apply correct balance and ratio aggregation semantics.

## Example

Compute Fiscal YTD Net Sales in the semantic layer using the fiscal date dimension.

## Acceptance check

- Compare month-end and cross-year results to independently calculated cumulative totals.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Year-to-date facts](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/year-to-date-fact/). Original implementation guidance and example; not a reproduction of the source text.
