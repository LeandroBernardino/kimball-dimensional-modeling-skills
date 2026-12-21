---
name: kimball-value-chain
description: "Map interconnected operations to process-oriented analytical models. Use when designing, reviewing or implementing value chain in a dimensional warehouse or BI semantic model."
---

# Value chain

## Procedure

1. Diagram the sequence of major business activities and their dependencies.
2. Identify distinct measurable events and grain at each stage.
3. Prioritize facts and conformed dimensions that enable end-to-end comparisons.

## Example

Lead generation, opportunity creation, contract signing and invoicing are separate steps of a sales value chain.

## Acceptance check

- Check each process has a source event and explicit business owner; do not force all stages into one grain.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Value chain](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/value-chain/). Original implementation guidance and example; not a reproduction of the source text.
