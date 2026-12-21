---
name: kimball-numeric-fact-or-attribute
description: "Choose modeling location based on calculation versus filtering needs. Use when designing, reviewing or implementing numeric values as attributes or facts in a dimensional warehouse or BI semantic model."
---

# Numeric values as attributes or facts

## Procedure

1. Determine whether the value describes an entity or measures an event.
2. Use fact storage for event arithmetic and dimension attributes for stable filter labels or bands.
3. Model both perspectives only when semantics differ clearly.

## Example

Invoice line sale price is an event fact, while product weight class is a descriptive attribute.

## Acceptance check

- Check every numeric column has a declared unit, grain and aggregation policy or labeled descriptive purpose.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Numeric values as attributes or facts](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/numeric/). Original implementation guidance and example; not a reproduction of the source text.
