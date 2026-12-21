---
name: kimball-late-arriving-dimensions
description: "Publish facts before complete descriptive context while preserving later corrections. Use when designing, reviewing or implementing late arriving dimensions in a dimensional warehouse or BI semantic model."
---

# Late arriving dimensions

## Procedure

1. Create an inferred dimension member scoped to the unresolved natural identity.
2. Populate safe placeholder attributes and attach arriving facts to the inferred surrogate.
3. Enrich it in place when context arrives, or insert historical versions and restate fact keys for retroactive Type 2 changes.

## Example

A purchase arrives for a new vendor whose master data is delivered tomorrow; create a vendor-specific inferred row, then enrich.

## Acceptance check

- Test multiple unresolved IDs stay distinct and retroactive corrections reassign only affected fact rows.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Late arriving dimensions](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/late-arriving-dimension/). Original implementation guidance and example; not a reproduction of the source text.
