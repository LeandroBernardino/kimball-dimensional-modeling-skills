---
name: kimball-shrunken-rollup-dimensions
description: "Conform dimensions whose detail is naturally coarser or restricted. Use when designing, reviewing or implementing shrunken rollup dimensions in a dimensional warehouse or BI semantic model."
---

# Shrunken rollup dimensions

## Procedure

1. Determine the grouping level or subset supported by the higher-grain process.
2. Derive shared attribute members and keys from the governed base dimension.
3. Keep distinct grain and relationships for the summarized fact.

## Example

FactSalesForecast at Month and Brand uses rollup dimensions consistent with Day and Product from actuals.

## Acceptance check

- Validate each atomic entity maps to exactly one rollup member and forecasts are never replicated over products.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Shrunken rollup dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/shrunken-rollup-dimension/). Original implementation guidance and example; not a reproduction of the source text.
