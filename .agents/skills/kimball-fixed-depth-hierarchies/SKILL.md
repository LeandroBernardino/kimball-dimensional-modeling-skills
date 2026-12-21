---
name: kimball-fixed-depth-hierarchies
description: "Implement predictable positional many-to-one rollups. Use when designing, reviewing or implementing fixed depth positional hierarchies in a dimensional warehouse or BI semantic model."
---

# Fixed depth positional hierarchies

## Procedure

1. Identify agreed hierarchy levels and confirm stable parent relationships.
2. Place each level as a separate column on the leaf dimension.
3. Expose named rollup paths and order in the semantic layer.

## Example

Facility > Department > Team with a fixed level per employee assignment.

## Acceptance check

- Check each child has a single parent at the effective time and totals aggregate correctly.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Fixed depth positional hierarchies](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/fixed-depth-hierarchy/). Original implementation guidance and example; not a reproduction of the source text.
