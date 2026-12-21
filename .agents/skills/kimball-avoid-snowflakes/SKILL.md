---
name: kimball-avoid-snowflakes
description: "Assess and usually flatten hierarchical dimension tables. Use when designing, reviewing or implementing snowflaked dimensions in a dimensional warehouse or BI semantic model."
---

# Snowflaked dimensions

## Procedure

1. Evaluate the usability, key integrity and performance cost of multi-hop dimensions.
2. Flatten fixed-depth hierarchy labels into the leaf dimension where practical.
3. Document any justified exception and test filters through it.

## Example

Collapse DimPostalCode, DimCity and DimRegion into DimStore when each store has one geographic path.

## Acceptance check

- Compare dimension row count, report totals and navigation complexity before and after.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Snowflaked dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/snowflake-dimension/). Original implementation guidance and example; not a reproduction of the source text.
