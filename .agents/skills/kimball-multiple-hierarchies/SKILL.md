---
name: kimball-multiple-hierarchies
description: "Support distinct valid rollup paths in one dimension. Use when designing, reviewing or implementing multiple hierarchies in dimensions in a dimensional warehouse or BI semantic model."
---

# Multiple hierarchies in dimensions

## Procedure

1. Identify separate business hierarchies and their levels.
2. Store each set of attributes on the same dimension row where functional dependencies hold.
3. Expose each named path and handle levels that do not actually nest.

## Example

DimDate supports Calendar Year > Month > Day and Fiscal Year > Fiscal Period > Day.

## Acceptance check

- Check parent-child consistency independently for both paths.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Multiple hierarchies in dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multiple-hierarchies/). Original implementation guidance and example; not a reproduction of the source text.
