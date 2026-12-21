---
name: kimball-outrigger-dimensions
description: "Use secondary dimension relationships sparingly and deliberately. Use when designing, reviewing or implementing outrigger dimensions in a dimensional warehouse or BI semantic model."
---

# Outrigger dimensions

## Procedure

1. Identify a dimension attribute that references another governed entity.
2. Prefer fact-level correlation when both keys belong to the event.
3. Keep an outrigger only where its relationship is truly a stable descriptor and history impact is acceptable.

## Example

DimPolicy can reference a policy inception date role, but transaction date remains a key on FactPremium.

## Acceptance check

- Check no circular relationships, unexpected Type 2 cascades or ambiguous filters.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Outrigger dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/outrigger-dimension/). Original implementation guidance and example; not a reproduction of the source text.
