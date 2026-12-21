---
name: kimball-fact-additivity
description: "Specify which aggregations are valid for every measure. Use when designing, reviewing or implementing additive, semi-additive, and non-additive facts in a dimensional warehouse or BI semantic model."
---

# Additive, semi-additive, and non-additive facts

## Procedure

1. Classify each metric as additive, partially additive or non-additive.
2. Store numerator and denominator for weighted ratios.
3. Define time aggregation and currency or unit constraints in the semantic layer.

## Example

Account balances add over accounts, not daily dates; margin percent equals total margin divided by total revenue.

## Acceptance check

- Test grand totals for balances, rates and weighted percentages against hand-calculated samples.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Additive, semi-additive, and non-additive facts](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/additive-semi-additive-non-additive-fact/). Original implementation guidance and example; not a reproduction of the source text.
