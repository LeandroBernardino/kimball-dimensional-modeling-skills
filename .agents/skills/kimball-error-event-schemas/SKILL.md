---
name: kimball-error-event-schemas
description: "Capture ETL validation failures at useful operational and detail grains. Use when designing, reviewing or implementing error event schemas in a dimensional warehouse or BI semantic model."
---

# Error event schemas

## Procedure

1. Design an error event fact with one row for each detected failure and rule or batch context.
2. Design a related detail fact with one row per implicated field or source record association as defined.
3. Restrict sensitive values, classify severity and retain traceability to remediation.

## Example

A failed currency conversion raises one event and details for RateDate and CurrencyCode checks.

## Acceptance check

- Check events reconcile to validation logs and detail rows are uniquely tied to their event without leaking raw protected data.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Error event schemas](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/error-event-schema/). Original implementation guidance and example; not a reproduction of the source text.
