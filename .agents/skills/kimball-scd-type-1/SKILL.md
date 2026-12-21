---
name: kimball-scd-type-1
description: "Update attributes in place when prior assignments need not be reported. Use when designing, reviewing or implementing type 1: overwrite in a dimensional warehouse or BI semantic model."
---

# Type 1: Overwrite

## Procedure

1. Identify the attribute as correction or current-state only.
2. Overwrite all relevant records for the member when mixed with historical dimensions.
3. Refresh dependent aggregates, extracts and semantic caches.

## Example

Correct a misspelled supplier label across its dimension versions without changing its fact keys.

## Acceptance check

- Confirm row counts and keys remain stable and historical reports use the corrected label.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Type 1: Overwrite](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-1/). Original implementation guidance and example; not a reproduction of the source text.
