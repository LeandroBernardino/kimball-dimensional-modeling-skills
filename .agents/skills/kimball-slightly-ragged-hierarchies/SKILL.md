---
name: kimball-slightly-ragged-hierarchies
description: "Represent shallow variable-depth structures using agreed positional levels. Use when designing, reviewing or implementing slightly ragged/variable depth hierarchies in a dimensional warehouse or BI semantic model."
---

# Slightly ragged/variable depth hierarchies

## Procedure

1. Determine maximum practical depth and level semantics.
2. Decide explicit fill rules for absent intermediate levels.
3. Implement flattened attributes and explain how skipped levels appear in reports.

## Example

Geography has country, province, district and town; territories without province receive an approved not-applicable label.

## Acceptance check

- Verify every leaf maps to a valid governed path without creating duplicate rollup memberships.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Slightly ragged/variable depth hierarchies](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/slightly-ragged-variable-depth-hierarchy/). Original implementation guidance and example; not a reproduction of the source text.
