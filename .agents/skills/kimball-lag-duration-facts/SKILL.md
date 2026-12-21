---
name: kimball-lag-duration-facts
description: "Model elapsed milestones consistently and efficiently. Use when designing, reviewing or implementing lag/duration facts in a dimensional warehouse or BI semantic model."
---

# Lag/duration facts

## Procedure

1. Define start event, elapsed time units and business calendar rules.
2. Persist elapsed-from-start for each completed milestone when useful.
3. Compute pairwise delays by subtraction only when all offsets share the same clock and rules.

## Example

Store minutes from ticket open to triage and to close; subtract to get triage-to-close duration.

## Acceptance check

- Test missing milestones, reopened tickets, and timestamps spanning weekends or daylight changes.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Lag/duration facts](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/lag-duration-fact/). Original implementation guidance and example; not a reproduction of the source text.
