---
name: kimball-audit-dimensions
description: "Trace fact ingestion and data quality through analytical audit context. Use when designing, reviewing or implementing audit dimensions in a dimensional warehouse or BI semantic model."
---

# Audit dimensions

## Procedure

1. Define which ETL run, source version, quality flags and pipeline release metadata must be recorded.
2. Create a reusable audit dimension keyed by meaningful combinations.
3. Associate fact rows with the audit record during ingestion.

## Example

FactInvoiceLine references an audit member describing ingestion batch, validation status and transformation release.

## Acceptance check

- Trace a selected fact to an exact load and validate audit fields distinguish retried or quarantined records.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Audit dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/audit-dimension/). Original implementation guidance and example; not a reproduction of the source text.
