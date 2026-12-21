---
name: kimball-scd-type-3
description: "Track a bounded alternate attribute perspective without new versions. Use when designing, reviewing or implementing type 3: add new attribute in a dimensional warehouse or BI semantic model."
---

# Type 3: Add new attribute

## Procedure

1. Choose the current and prior or alternate attributes to expose.
2. Shift values according to a defined rule when the change occurs.
3. Label both perspectives explicitly and disclose limited history.

## Example

Keep CurrentSalesTerritory and PreviousSalesTerritory after a regional restructure.

## Acceptance check

- Check change updates the expected columns while a second change replaces only the designated prior perspective.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Type 3: Add new attribute](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-3/). Original implementation guidance and example; not a reproduction of the source text.
