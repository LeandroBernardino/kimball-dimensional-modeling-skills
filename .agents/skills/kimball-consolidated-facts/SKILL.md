---
name: kimball-consolidated-facts
description: "Combine closely compared processes at a single compatible grain. Use when designing, reviewing or implementing consolidated fact tables in a dimensional warehouse or BI semantic model."
---

# Consolidated fact tables

## Procedure

1. Verify grain, dimensionality, metric meaning and units across sources.
2. Align dimensions and preaggregate only to the declared common level.
3. Materialize a consolidated table when workload benefit justifies ETL cost.

## Example

Monthly planned and actual labor hours by department and job family share one comparison fact.

## Acceptance check

- Compare actual and plan separately to independent source totals; never repeat plan on each transaction.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Consolidated fact tables](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/consolidated-fact-table/). Original implementation guidance and example; not a reproduction of the source text.
