---
name: kimball-behavior-study-groups
description: "Reuse expensive cohort definitions across multiple facts. Use when designing, reviewing or implementing behavior study group in a dimensional warehouse or BI semantic model."
---

# Behavior study group

## Procedure

1. Define a reproducible qualification rule, time cutoff and cohort version.
2. Store membership by persistent entity identity rather than version-specific surrogate.
3. Filter eligible facts through the cohort and support explicit set operations.

## Example

Define subscribers who renewed after two failed payments and apply the saved cohort to support and revenue facts.

## Acceptance check

- Check membership distinctness, reproducibility and no row multiplication when joining multiple versions.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Behavior study group](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/behavior-study-group/). Original implementation guidance and example; not a reproduction of the source text.
