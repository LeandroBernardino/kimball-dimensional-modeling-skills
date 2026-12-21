---
name: kimball-degenerate-dimensions
description: "Keep transactional reference identifiers without unnecessary descriptor tables. Use when designing, reviewing or implementing degenerate dimensions in a dimensional warehouse or BI semantic model."
---

# Degenerate dimensions

## Procedure

1. Identify transaction numbers that have analytical value but no remaining standalone attributes.
2. Store the identifier at the fact grain and propagate relevant header context.
3. Scope it with source or tenant when needed for uniqueness.

## Example

Keep PurchaseOrderNumber on FactPurchaseOrderLine and group lines by order without an empty DimOrder.

## Acceptance check

- Verify identifier supports traceability without being assumed unique at line grain.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Degenerate dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/degenerate-dimension/). Original implementation guidance and example; not a reproduction of the source text.
