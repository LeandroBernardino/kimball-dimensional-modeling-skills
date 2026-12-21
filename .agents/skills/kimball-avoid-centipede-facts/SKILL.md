---
name: kimball-avoid-centipede-facts
description: "Reduce repetitive hierarchically dependent or tiny dimensions in fact tables. Use when designing, reviewing or implementing centipede fact table in a dimensional warehouse or BI semantic model."
---

# Centipede fact table

## Procedure

1. Review fact foreign keys for functional dependency and flag-like attributes.
2. Collapse redundant hierarchy levels into their leaf dimension.
3. Combine unrelated low-cardinality flags into a junk dimension where appropriate.

## Example

Replace separate MonthKey, QuarterKey and YearKey on FactInvoice with one DateKey.

## Acceptance check

- Check there are no lost grouping attributes and facts retain their original grain.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Centipede fact table](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/centipede-fact-table/). Original implementation guidance and example; not a reproduction of the source text.
