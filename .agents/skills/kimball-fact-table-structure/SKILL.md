---
name: kimball-fact-table-structure
description: "Build fact tables around measurement events. Use when designing, reviewing or implementing fact table structure in a dimensional warehouse or BI semantic model."
---

# Fact table structure

## Procedure

1. Declare the grain and business event key.
2. Add role-specific dimension foreign keys and only compatible measures, degenerate identifiers and timestamps.
3. Specify load behavior, null rules and aggregation contracts.

## Example

FactServiceCall(CallId, DateKey, AgentKey, CustomerKey, BilledMinutes, ChargeAmount).

## Acceptance check

- Assert grain uniqueness, FK integrity and reconciliation to operational totals.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Fact table structure](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/fact-table-structure/). Original implementation guidance and example; not a reproduction of the source text.
