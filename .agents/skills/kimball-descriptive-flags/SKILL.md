---
name: kimball-descriptive-flags
description: "Turn opaque source flags into business-readable dimension values. Use when designing, reviewing or implementing flags and indicators as dimension attributes in a dimensional warehouse or BI semantic model."
---

# Flags and indicators as dimension attributes

## Procedure

1. Enumerate code domains and obtain definitions.
2. Map codes and combinations to meaningful textual attributes with explicit unknown handling.
3. Keep raw codes for lineage if useful but favor descriptive filtering.

## Example

Map R, S and X to Regular, Same-day and Cancelled fulfillment status.

## Acceptance check

- Validate every observed code has a business-approved display label.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Flags and indicators as dimension attributes](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/flag-indicator-attribute/). Original implementation guidance and example; not a reproduction of the source text.
