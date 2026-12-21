---
name: kimball-hot-swappable-dimensions
description: "Allow the same measures to be analyzed using alternative compatible descriptive overlays. Use when designing, reviewing or implementing hot swappable dimensions in a dimensional warehouse or BI semantic model."
---

# Hot swappable dimensions

## Procedure

1. Maintain a shared key domain and schema for alternate dimension variants.
2. Select one overlay explicitly per query or semantic model.
3. Isolate proprietary attributes and enforce access rules independently of the common fact.

## Example

Multiple analysts share market prices but attach their own company classification attributes under controlled views.

## Acceptance check

- Check each overlay has a unique key for every applicable fact and user cannot access other overlays.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Hot swappable dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/hot-swappable-dimension/). Original implementation guidance and example; not a reproduction of the source text.
