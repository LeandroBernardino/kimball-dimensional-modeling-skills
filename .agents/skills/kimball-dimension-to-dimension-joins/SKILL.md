---
name: kimball-dimension-to-dimension-joins
description: "Control history propagation when dimensions reference one another. Use when designing, reviewing or implementing dimension-to-dimension table joins in a dimensional warehouse or BI semantic model."
---

# Dimension-to-dimension table joins

## Procedure

1. Identify secondary keys and whether descriptor changes would force new base versions.
2. Prefer storing both dimensions on the event when correlation is meaningful at fact grain.
3. When retaining a secondary join, specify as-of behavior and versioning impact.

## Example

Store AccountKey and RelationshipManagerKey on monthly account snapshots instead of versioning accounts for every manager region change.

## Acceptance check

- Test row-growth scenarios, as-of reporting, and correlation coverage for intervals without transactions.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Dimension-to-dimension table joins](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimension-to-dimension-join/). Original implementation guidance and example; not a reproduction of the source text.
