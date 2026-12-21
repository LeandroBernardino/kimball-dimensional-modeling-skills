---
name: kimball-behavior-tag-series
description: "Expose temporal sequences of categorical behavior for pattern-based filtering. Use when designing, reviewing or implementing behavior tag time series in a dimensional warehouse or BI semantic model."
---

# Behavior tag time series

## Procedure

1. Define consistent period buckets, categorical tags and assignment rules.
2. Capture recent tag periods as positional attributes and optionally an encoded sequence.
3. Version or refresh attributes according to the required as-of perspective.

## Example

A subscriber dimension carries engagement tags for the previous three months: active, dormant, active.

## Acceptance check

- Verify tag order, handling of missing periods and reproducibility for the same reference date.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Behavior tag time series](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/behavior-tag-series-attribute/). Original implementation guidance and example; not a reproduction of the source text.
