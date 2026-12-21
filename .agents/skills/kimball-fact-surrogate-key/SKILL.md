---
name: kimball-fact-surrogate-key
description: "Introduce a technical fact identifier where it simplifies warehouse operations. Use when designing, reviewing or implementing fact table surrogate key in a dimensional warehouse or BI semantic model."
---

# Fact table surrogate key

## Procedure

1. Retain the business-grain uniqueness contract separately.
2. Assign a unique technical row ID during load.
3. Use the ID for precise repair, restart or row replacement rather than as a dimension key.

## Example

FactSensorReading has ReadingKey for maintenance and still deduplicates by device ID and source event ID.

## Acceptance check

- Replay interrupted ingestion and confirm the technical key does not conceal duplicate real-world events.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Fact table surrogate key](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/fact-surrogate-key/). Original implementation guidance and example; not a reproduction of the source text.
