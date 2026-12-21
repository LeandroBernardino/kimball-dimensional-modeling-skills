---
name: kimball-flatten-dimensions
description: "Denormalize stable dimension hierarchies into descriptive columns. Use when designing, reviewing or implementing denormalized flattened dimensions in a dimensional warehouse or BI semantic model."
---

# Denormalized flattened dimensions

## Procedure

1. Map many-to-one source relationships to a dimension entity.
2. Bring hierarchy labels and codes onto each leaf row.
3. Define how parent attribute changes affect history.

## Example

DimItem contains Item, Brand, Category and Department instead of separate lookups in the star.

## Acceptance check

- Check no row expansion during denormalization and confirm each leaf maps to a single parent per level.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Denormalized flattened dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/denormalized-flattened-dimension/). Original implementation guidance and example; not a reproduction of the source text.
