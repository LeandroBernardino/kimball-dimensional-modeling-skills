---
name: kimball-scd-type-4
description: "Move volatile or high-use profile attributes into a mini-dimension. Use when designing, reviewing or implementing type 4: add mini-dimension in a dimensional warehouse or BI semantic model."
---

# Type 4: Add mini-dimension

## Procedure

1. Group selected profile attributes and decide valid combinations or bands.
2. Create separate mini-dimension keys and resolve profiles at event time.
3. Store both base entity and profile keys on the fact.

## Example

CreditRiskProfile contains risk band and tenure band, linked alongside CustomerKey on FactLoanEvent.

## Acceptance check

- Verify distinct profile tuples and that historical events retain their then-effective profiles.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Type 4: Add mini-dimension](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-4-mini-dimension/). Original implementation guidance and example; not a reproduction of the source text.
