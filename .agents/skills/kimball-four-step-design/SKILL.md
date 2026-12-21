---
name: kimball-four-step-design
description: "Design a process-centric dimensional model in the correct dependency order. Use when designing, reviewing or implementing four step dimensional design process in a dimensional warehouse or BI semantic model."
---

# Four step dimensional design process

## Procedure

1. Choose one measurable operational activity.
2. State in plain language what one fact row represents.
3. Identify the descriptive axes then identify measurements available at that row.
4. Specify names, domains, keys and lineage only after those choices.

## Example

For subscription renewals, a row is one renewal attempt, with customer, plan and date dimensions and attempted amount.

## Acceptance check

- Reject any column that cannot be assigned an unambiguous value at the declared row grain.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Four step dimensional design process](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/four-4-step-design-process/). Original implementation guidance and example; not a reproduction of the source text.
