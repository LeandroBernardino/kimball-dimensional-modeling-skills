---
name: kimball-descriptive-dimensions
description: "Choose dimensions to make facts interpretable and sliceable. Use when designing, reviewing or implementing dimensions for descriptive context in a dimensional warehouse or BI semantic model."
---

# Dimensions for descriptive context

## Procedure

1. Ask analysts which descriptors explain, group and filter a specific event.
2. Identify the entity and attributes and check that each fact has a single valid member.
3. Define ownership and shared vocabulary before adding foreign keys.

## Example

For a support interaction, customer, channel, agent, issue category and interaction date are context rather than amounts.

## Acceptance check

- Check each proposed single-valued dimension maps to at most one valid row at event time.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Dimensions for descriptive context](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimensions-for-context/). Original implementation guidance and example; not a reproduction of the source text.
