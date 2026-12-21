---
name: kimball-scd-type-6
description: "Support historical and current attributes together on Type 2 dimension rows. Use when designing, reviewing or implementing type 6: add type 1 attributes to type 2 dimension in a dimensional warehouse or BI semantic model."
---

# Type 6: Add Type 1 attributes to Type 2 dimension

## Procedure

1. Maintain Type 2 versions and distinguish event-time columns from current columns.
2. On change insert the new historical row and update current attribute values across rows of the same durable member.
3. Publish unambiguous current versus historical names.

## Example

DimAccount versions contain HistoricalSegment and CurrentSegment; historical fact keys are not replaced.

## Acceptance check

- For a member with several versions, check all current segment values agree and prior historical values remain intact.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Type 6: Add Type 1 attributes to Type 2 dimension](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-6/). Original implementation guidance and example; not a reproduction of the source text.
