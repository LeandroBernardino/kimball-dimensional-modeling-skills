---
name: kimball-business-processes
description: "Choose business events rather than departments or reports as the scope of facts. Use when designing, reviewing or implementing business processes in a dimensional warehouse or BI semantic model."
---

# Business processes

## Procedure

1. Map activities to observable events, their source and metrics.
2. Separate activities with differing event lifecycles or granularity.
3. Register the selected processes in the bus matrix.

## Example

Warehouse receipt and supplier payment are separate processes although procurement owns both.

## Acceptance check

- Name each process as an operational action and identify evidence that it occurs.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Business processes](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/business-process/). Original implementation guidance and example; not a reproduction of the source text.
