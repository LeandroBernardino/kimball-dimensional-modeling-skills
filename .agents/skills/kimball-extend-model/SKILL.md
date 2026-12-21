---
name: kimball-extend-model
description: "Expand an existing dimensional design while preserving consumer contracts. Use when designing, reviewing or implementing graceful extensions to dimensional models in a dimensional warehouse or BI semantic model."
---

# Graceful extensions to dimensional models

## Procedure

1. Add measures or dimension keys only when single-valued and grain-compatible.
2. Extend dimension attributes without removing existing interfaces.
3. For grain changes introduce a new atomic version or restate only after reconciliation and migration planning.

## Example

Add a shipment method dimension to existing order-line facts; do not attach repeated package weights at order grain.

## Acceptance check

- Run baseline report queries before and after change and compare results; document exceptions.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Graceful extensions to dimensional models](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/extensions/). Original implementation guidance and example; not a reproduction of the source text.
