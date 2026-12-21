---
name: kimball-junk-dimensions
description: "Combine miscellaneous low-cardinality descriptors into one manageable dimension. Use when designing, reviewing or implementing junk dimensions in a dimensional warehouse or BI semantic model."
---

# Junk dimensions

## Procedure

1. Inventory small independent flags and categorical indicators.
2. Create unique keys for observed combinations.
3. Resolve fact rows to existing or newly encountered combinations during load.

## Example

DimOrderProfile groups GiftFlag, Priority, FraudReviewStatus and CouponUsed.

## Acceptance check

- Verify combination uniqueness and avoid eagerly materializing a giant Cartesian product.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Junk dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/junk-dimension/). Original implementation guidance and example; not a reproduction of the source text.
