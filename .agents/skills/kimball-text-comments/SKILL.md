---
name: kimball-text-comments
description: "Keep high-cardinality free text out of numerical fact analysis. Use when designing, reviewing or implementing text comments in a dimensional warehouse or BI semantic model."
---

# Text comments

## Procedure

1. Determine comment cardinality and privacy requirements.
2. Place free text in a dedicated referenced entity or appropriately grained descriptive dimension.
3. Filter or redact sensitive fields and avoid grouping by unbounded text by default.

## Example

FactServiceIncident links to DimIncidentNote for a single note, or a separate note event table for many notes.

## Acceptance check

- Verify one-to-one assumptions, access controls and that numeric aggregations do not fan out over notes.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Text comments](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/text-comment/). Original implementation guidance and example; not a reproduction of the source text.
