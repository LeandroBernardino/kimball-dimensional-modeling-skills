---
name: kimball-requirements-discovery
description: "Translate business decisions and source evidence into a credible analytics scope. Use when designing, reviewing or implementing gather business requirements and data realities in a dimensional warehouse or BI semantic model."
---

# Gather business requirements and data realities

## Procedure

1. Interview decision owners for questions, KPI definitions and acceptance thresholds.
2. Profile candidate source tables for event keys, frequency, coverage and quality.
3. Record gaps, owners and unresolved feasibility before committing to a design.

## Example

A subscription renewal KPI requires cancellation date, renewal deadline and plan history; confirm all three actually exist.

## Acceptance check

- Require a KPI-to-source mapping with sample evidence and an agreed decision owner.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Gather business requirements and data realities](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/business-requirements-data-realities/). Original implementation guidance and example; not a reproduction of the source text.
