---
name: kimball-periodic-snapshot
description: "Model measurements at a recurring reporting interval. Use when designing, reviewing or implementing periodic snapshot fact tables in a dimensional warehouse or BI semantic model."
---

# Periodic snapshot fact tables

## Procedure

1. Define cadence and entity population for each period.
2. Generate expected entity-period rows even when activity is absent where required.
3. Separate flows from point-in-time balances and set zero/null rules.

## Example

FactInventoryDaily stores one SKU-location-day row with ending stock, receipts and issues.

## Acceptance check

- Verify expected population coverage and do not sum ending stock across days.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Periodic snapshot fact tables](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/periodic-snapshot-fact-table/). Original implementation guidance and example; not a reproduction of the source text.
