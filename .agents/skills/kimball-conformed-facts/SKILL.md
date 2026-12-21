---
name: kimball-conformed-facts
description: "Ensure equivalent metrics remain comparable across processes. Use when designing, reviewing or implementing conformed facts in a dimensional warehouse or BI semantic model."
---

# Conformed facts

## Procedure

1. Establish shared business definition, unit, inclusion criteria, tax treatment and time basis.
2. Compare derivations in every fact table.
3. Use matching names only for equivalent measures and name incompatible variants distinctly.

## Example

Gross bookings and net settled revenue should not both be named Revenue.

## Acceptance check

- Reconcile shared definitions on overlapping data and document known differences.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Conformed facts](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/conformed-fact/). Original implementation guidance and example; not a reproduction of the source text.
