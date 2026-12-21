---
name: kimball-drill-down
description: "Increase detail in analytical results by adding grouping context. Use when designing, reviewing or implementing drilling down in a dimensional warehouse or BI semantic model."
---

# Drilling down

## Procedure

1. Start from an aggregated result and identify the dimension attribute to expose.
2. Append the attribute at a grain supported by the fact.
3. Recompute measures using valid aggregate definitions instead of summing displayed ratios.

## Example

Group orders by region, then add product brand even without a predefined region-brand hierarchy.

## Acceptance check

- Ensure rollup of additive child groups equals their parent total.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Drilling down](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/drilling-down/). Original implementation guidance and example; not a reproduction of the source text.
