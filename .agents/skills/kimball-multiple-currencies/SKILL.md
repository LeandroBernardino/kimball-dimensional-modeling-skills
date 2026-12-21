---
name: kimball-multiple-currencies
description: "Preserve transaction amounts and comparable reporting-currency amounts. Use when designing, reviewing or implementing multiple currency facts in a dimensional warehouse or BI semantic model."
---

# Multiple currency facts

## Procedure

1. Store each financial measure in original and standard currency columns.
2. Attach transaction currency, rate source, rate effective time and conversion rule lineage.
3. Never aggregate unlike original currencies as a single monetary total.

## Example

A CAD payment stores amount in CAD and booked EUR equivalent according to treasury's approved transaction-date rate.

## Acceptance check

- Recalculate a sample from recorded rates and reconcile booked reporting amounts across the fact.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Multiple currency facts](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multiple-currencies/). Original implementation guidance and example; not a reproduction of the source text.
