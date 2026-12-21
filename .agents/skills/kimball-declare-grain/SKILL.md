---
name: kimball-declare-grain
description: "Establish and enforce a fact table's row-level contract. Use when designing, reviewing or implementing grain in a dimensional warehouse or BI semantic model."
---

# Grain

## Procedure

1. Write one sentence beginning One row represents.
2. Determine the lowest reliable source granularity and the candidate uniqueness key.
3. Test each dimension and measurement against that statement before selecting physical keys.

## Example

InvoiceLine fact has one row per source system, invoice number and line number, not one per invoice.

## Acceptance check

- Group by the business event key and demand zero duplicates; reject mixed summary rows.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Grain](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/grain/). Original implementation guidance and example; not a reproduction of the source text.
