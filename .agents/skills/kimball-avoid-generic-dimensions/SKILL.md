---
name: kimball-avoid-generic-dimensions
description: "Avoid broad entity abstractions that obscure business context. Use when designing, reviewing or implementing abstract generic dimensions in a dimensional warehouse or BI semantic model."
---

# Abstract generic dimensions

## Procedure

1. Compare attribute applicability and query language across entity types.
2. Model distinct purpose-specific dimensions when semantics differ.
3. Reuse conformed attributes or governed mappings only where definitions genuinely align.

## Example

Separate DimEmployee, DimCustomer and DimSupplierContact rather than combine them into an ambiguous person dimension.

## Acceptance check

- Check attributes are meaningful for nearly all rows and filters are labeled by the business role.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Abstract generic dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/abstract-generic-dimension/). Original implementation guidance and example; not a reproduction of the source text.
