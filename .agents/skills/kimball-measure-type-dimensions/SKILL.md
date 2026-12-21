---
name: kimball-measure-type-dimensions
description: "Evaluate sparse long-form measures only when their scale warrants it. Use when designing, reviewing or implementing measure type dimensions in a dimensional warehouse or BI semantic model."
---

# Measure type dimensions

## Procedure

1. Prefer named typed measure columns for most facts.
2. If hundreds of possible measures are extremely sparse, define measure type, unit, aggregation policy and a grain including measure identity.
3. Expose safe typed calculated measures and prevent incompatible aggregation.

## Example

An instrumentation reading may carry a small subset of hundreds of sensor metrics; FactReadingValue includes ReadingId and MeasureTypeKey.

## Acceptance check

- Validate per-type totals, duplicate event/type combinations, and row expansion compared with wide storage.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Measure type dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/measure-type-dimension/). Original implementation guidance and example; not a reproduction of the source text.
