---
name: kimball-aggregate-facts
description: "Accelerate common queries without discarding atomic detail. Use when designing, reviewing or implementing aggregated fact tables or cubes in a dimensional warehouse or BI semantic model."
---

# Aggregated fact tables or cubes

## Procedure

1. Identify expensive aggregations and their precise summary grain.
2. Build rollups with conformed higher-level keys and additive components.
3. Configure and test transparent aggregate selection in the consuming engine.

## Example

Daily sales by branch and category accelerates dashboards while invoice lines remain available.

## Acceptance check

- Compare every common-grain total against atomic queries, including filters and refreshes.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Aggregated fact tables or cubes](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/aggregate-fact-table-cube/). Original implementation guidance and example; not a reproduction of the source text.
