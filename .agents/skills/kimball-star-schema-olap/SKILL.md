---
name: kimball-star-schema-olap
description: "Expose process measurements through a star or analytical model. Use when designing, reviewing or implementing star schemas and olap cubes in a dimensional warehouse or BI semantic model."
---

# Star schemas and OLAP cubes

## Procedure

1. Create a fact for an agreed grain and one-to-many dimension relationships.
2. Keep filterable labels in dimensions and numerical measures in facts.
3. Build a semantic layer or cube on the relational star if required.

## Example

DimCustomer and DimDate filter FactSubscriptionPayment; a semantic measure computes collected revenue.

## Acceptance check

- Validate relationship direction, dimension uniqueness and total parity between warehouse and semantic model.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Star schemas and OLAP cubes](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/star-schema-olap-cube/). Original implementation guidance and example; not a reproduction of the source text.
