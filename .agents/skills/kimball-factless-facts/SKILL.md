---
name: kimball-factless-facts
description: "Record events or coverage when no numeric measure is captured. Use when designing, reviewing or implementing factless fact tables in a dimensional warehouse or BI semantic model."
---

# Factless fact tables

## Procedure

1. Identify the unique combination of context keys and event identity.
2. Represent occurrence with a row and count it when appropriate.
3. For absence analysis, subtract observed activity from independently defined eligible coverage at matching grain.

## Example

Compare scheduled employee-shift assignments with recorded attendance to find missed shifts.

## Acceptance check

- Check event uniqueness and ensure coverage includes all eligible opportunities without duplicates.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Factless fact tables](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/factless-fact-table/). Original implementation guidance and example; not a reproduction of the source text.
