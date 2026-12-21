---
name: kimball-multiple-units-of-measure
description: "Represent quantities consistently across pack sizes and reporting units. Use when designing, reviewing or implementing multiple units of measure in a dimensional warehouse or BI semantic model."
---

# Multiple units of measure

## Procedure

1. Choose the standard physical unit and capture event-specific conversion factors.
2. Expose named views or semantic measures for alternate units.
3. Version factors and handle nonconvertible units explicitly.

## Example

FactShipment stores base eaches, eaches per case and eaches per pallet for the product at shipment time.

## Acceptance check

- Verify quantity conversion on mixed pack sizes and ensure incompatible unit families cannot be summed.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Multiple units of measure](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multiple-units-of-measure/). Original implementation guidance and example; not a reproduction of the source text.
