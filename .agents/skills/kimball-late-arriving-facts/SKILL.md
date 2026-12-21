---
name: kimball-late-arriving-facts
description: "Resolve delayed measurement events using event-time context. Use when designing, reviewing or implementing late arriving facts in a dimensional warehouse or BI semantic model."
---

# Late arriving facts

## Procedure

1. Distinguish event timestamp from arrival timestamp.
2. Look up each applicable Type 2 dimension version using event time.
3. Apply an idempotent load and refresh affected historical partitions or aggregates.

## Example

A March shipment arrives in April after customer segment changed; select the March customer version.

## Acceptance check

- Test delayed events on validity boundaries and validate counts in the original event period.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Late arriving facts](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/late-arriving-fact/). Original implementation guidance and example; not a reproduction of the source text.
