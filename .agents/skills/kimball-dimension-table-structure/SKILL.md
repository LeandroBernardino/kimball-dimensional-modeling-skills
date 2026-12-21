---
name: kimball-dimension-table-structure
description: "Design dimensions for understandable filters and groupings. Use when designing, reviewing or implementing dimension table structure in a dimensional warehouse or BI semantic model."
---

# Dimension table structure

## Procedure

1. Define entity grain and unique warehouse key.
2. Select business-readable descriptions and flatten stable many-to-one labels.
3. Specify business IDs, attribute domains, history rules and placeholder members.

## Example

DimWarehouse has WarehouseKey, WarehouseCode, City, Region, OperatingStatus and ownership attributes.

## Acceptance check

- Require unique key, descriptive labels and referential integrity for all fact relationships.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Dimension table structure](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimension-table-structure/). Original implementation guidance and example; not a reproduction of the source text.
