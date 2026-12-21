---
name: kimball-transaction-facts
description: "Model atomic point-in-time measurement events. Use when designing, reviewing or implementing transaction fact tables in a dimensional warehouse or BI semantic model."
---

# Transaction fact tables

## Procedure

1. Choose the event identifier and timestamp.
2. Resolve dimension keys for event-effective context.
3. Load one idempotent record per event and retain compatible quantities.

## Example

FactPayment has one row per payment authorization with amount, issuer and merchant keys.

## Acceptance check

- Replay the same source batch without duplicating rows and verify event counts.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Transaction fact tables](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/transaction-fact-table/). Original implementation guidance and example; not a reproduction of the source text.
