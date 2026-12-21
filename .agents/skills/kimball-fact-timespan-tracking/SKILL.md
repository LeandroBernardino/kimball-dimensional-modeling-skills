---
name: kimball-fact-timespan-tracking
description: "Record intervals of unchanged fact state as an alternative to repeated snapshots. Use when designing, reviewing or implementing timespan tracking in fact tables in a dimensional warehouse or BI semantic model."
---

# Timespan tracking in fact tables

## Procedure

1. Identify slowly varying state and expected point-in-time query pattern.
2. Add effective start, exclusive expiration and current status.
3. Close and insert a new state interval only on meaningful change.

## Example

One inventory-state row for SKU-location remains valid until next balance update.

## Acceptance check

- Assert no overlapping intervals for a state identity and compare as-of queries to sampled daily snapshots.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Timespan tracking in fact tables](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/timespan-fact-table/). Original implementation guidance and example; not a reproduction of the source text.
