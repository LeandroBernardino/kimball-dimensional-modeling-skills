---
name: kimball-scd-type-5
description: "Combine mini-dimension history with current profile reporting. Use when designing, reviewing or implementing type 5: add mini-dimension and type 1 outrigger in a dimensional warehouse or BI semantic model."
---

# Type 5: Add mini-dimension and Type 1 outrigger

## Procedure

1. Implement the Type 4 fact-level profile linkage.
2. Add a current profile reference on the base dimension and update it in place when assignments change.
3. Expose current profile attributes separately from event-time attributes.

## Example

FactCustomerContact stores RiskProfileKey at contact time, while DimCustomer.CurrentRiskProfileKey supports current segmentation.

## Acceptance check

- Change a profile and test that historical fact keys remain fixed while current segmentation updates.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Type 5: Add mini-dimension and Type 1 outrigger](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-5/). Original implementation guidance and example; not a reproduction of the source text.
