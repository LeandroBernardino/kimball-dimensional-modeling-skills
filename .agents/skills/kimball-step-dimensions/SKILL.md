---
name: kimball-step-dimensions
description: "Describe an event's ordinal position within a session or flow. Use when designing, reviewing or implementing step dimensions in a dimensional warehouse or BI semantic model."
---

# Step dimensions

## Procedure

1. Identify session identity and deterministic event ordering.
2. Derive step number, session size and remaining steps where completion is known.
3. Handle partial sessions and late events without presenting incorrect completed-sequence data.

## Example

An onboarding session contains verification, consent and submission events, with position 1 through 3 and remaining counts 2 through 0.

## Acceptance check

- Test tied timestamps, out-of-order arrivals and whether unfinished sessions are distinguishable.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Step dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/step-dimension/). Original implementation guidance and example; not a reproduction of the source text.
