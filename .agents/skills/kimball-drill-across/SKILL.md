---
name: kimball-drill-across
description: "Combine measurements across separate fact tables safely. Use when designing, reviewing or implementing drilling across in a dimensional warehouse or BI semantic model."
---

# Drilling across

## Procedure

1. Select identical conformed grouping attributes present on each fact.
2. Aggregate each fact independently using its valid metrics.
3. Align grouped results by key, retaining missing groups as appropriate.

## Example

Compare ordered units and returned units grouped by customer segment and month without joining raw rows.

## Acceptance check

- Verify each result contains at most one row per grouping key and totals match isolated queries.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Drilling across](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/drilling-across/). Original implementation guidance and example; not a reproduction of the source text.
