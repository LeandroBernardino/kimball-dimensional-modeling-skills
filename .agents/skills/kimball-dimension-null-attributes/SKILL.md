---
name: kimball-dimension-null-attributes
description: "Represent unknown and inapplicable dimension descriptions visibly. Use when designing, reviewing or implementing null attributes in dimensions in a dimensional warehouse or BI semantic model."
---

# Null attributes in dimensions

## Procedure

1. Classify absent attributes by business reason.
2. Populate friendly typed defaults where appropriate rather than ambiguous blanks.
3. Avoid converting unknown numeric measures into fabricated numeric values.

## Example

Use Not applicable for branch region on a virtual channel and Unknown when branch location has not arrived.

## Acceptance check

- Test filters and grouping expose intentional missing categories and no unexpected blank bucket.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Null attributes in dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/null-dimension-attribute/). Original implementation guidance and example; not a reproduction of the source text.
