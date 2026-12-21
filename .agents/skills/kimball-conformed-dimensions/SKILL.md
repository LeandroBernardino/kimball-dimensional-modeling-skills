---
name: kimball-conformed-dimensions
description: "Integrate facts by sharing consistently defined analytical dimension attributes. Use when designing, reviewing or implementing conformed dimensions in a dimensional warehouse or BI semantic model."
---

# Conformed dimensions

## Procedure

1. Identify reused entities and common grouping requirements.
2. Create a governed dimension or equivalent conforming subset with common names, definitions and values.
3. Map each process fact to the appropriate keys.

## Example

Use a shared DimProduct for sales, inventory and procurement so category totals align.

## Acceptance check

- Compare common attribute domains and reconcile cross-process totals at shared grouping levels.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Conformed dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/conformed-dimension/). Original implementation guidance and example; not a reproduction of the source text.
