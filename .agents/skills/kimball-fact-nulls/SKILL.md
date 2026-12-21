---
name: kimball-fact-nulls
description: "Preserve absence of measurement while maintaining referential integrity. Use when designing, reviewing or implementing nulls in fact tables in a dimensional warehouse or BI semantic model."
---

# Nulls in fact tables

## Procedure

1. Distinguish zero, missing, and not applicable.
2. Keep missing measurements nullable when business meaning warrants it.
3. Map unresolved or inapplicable foreign keys to explicitly modeled dimension members.

## Example

An unmeasured handling time stays null, but UnknownAgentKey resolves to a real unknown record.

## Acceptance check

- Check no orphan dimension keys and verify count of recorded durations differs from count of calls when appropriate.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Nulls in fact tables](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/fact-table-null/). Original implementation guidance and example; not a reproduction of the source text.
