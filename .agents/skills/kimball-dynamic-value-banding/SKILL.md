---
name: kimball-dynamic-value-banding
description: "Create query-time numeric buckets for flexible segmentation. Use when designing, reviewing or implementing dynamic value banding in a dimensional warehouse or BI semantic model."
---

# Dynamic value banding

## Procedure

1. Specify an ordered range set with unambiguous boundaries and null/outlier policy.
2. Use a range table or conditional expressions at the actual measure grain.
3. If bucketing entity totals, aggregate to entity before applying ranges.

## Example

Group customers by calculated monthly support cost into [0,50), [50,200), and [200,infinity).

## Acceptance check

- Check that every eligible value maps to exactly one band and grouped totals reconcile to the unbanded result.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Dynamic value banding](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dynamic-value-banding/). Original implementation guidance and example; not a reproduction of the source text.
