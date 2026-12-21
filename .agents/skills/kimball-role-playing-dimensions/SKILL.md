---
name: kimball-role-playing-dimensions
description: "Reuse a dimension in multiple independent semantic roles. Use when designing, reviewing or implementing role playing dimensions in a dimensional warehouse or BI semantic model."
---

# Role playing dimensions

## Procedure

1. Identify each relationship's meaning and foreign key.
2. Expose clearly named aliases or separate semantic views/role tables.
3. Ensure filters for different roles do not accidentally replace each other.

## Example

FactShipment joins DimDate as Order Date, Dispatch Date and Delivery Date.

## Acceptance check

- Filter order month and delivery month independently and verify the intended intersection.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Role playing dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/role-playing-dimension/). Original implementation guidance and example; not a reproduction of the source text.
