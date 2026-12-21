---
name: kimball-multipass-fact-queries
description: "Prevent fanout when comparing multiple fact tables. Use when designing, reviewing or implementing multipass sql to avoid fact-to-fact table joins in a dimensional warehouse or BI semantic model."
---

# Multipass SQL to avoid fact-to-fact table joins

## Procedure

1. Determine the common conformed query grain.
2. Group each fact independently and calculate each metric before joining result sets.
3. Align unique grouped keys with an outer or inner join chosen for the question.

## Example

Aggregate invoice lines and credits by customer and month in two CTEs, then full outer join the grouped results.

## Acceptance check

- Check group uniqueness and compare each measure before and after merging; avoid raw fact-to-fact joins.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Multipass SQL to avoid fact-to-fact table joins](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multipass-sql/). Original implementation guidance and example; not a reproduction of the source text.
