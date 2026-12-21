---
name: kimball-enterprise-bus-matrix
description: "Represent analytical process coverage and dimension reuse. Use when designing, reviewing or implementing enterprise data warehouse bus matrix in a dimensional warehouse or BI semantic model."
---

# Enterprise data warehouse bus matrix

## Procedure

1. List business processes as rows and candidate dimensions as columns.
2. Mark applicability only when a relationship is valid at the process grain.
3. Expand rows into fact-specific grains, metric lists and delivery priorities.

## Example

Rows Sales Order, Shipment and Payment intersect dimensions Customer, Product, Date and Currency where relevant.

## Acceptance check

- Scan rows for meaningful context and columns for inconsistent entity definitions.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Enterprise data warehouse bus matrix](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/enterprise-data-warehouse-bus-matrix/). Original implementation guidance and example; not a reproduction of the source text.
