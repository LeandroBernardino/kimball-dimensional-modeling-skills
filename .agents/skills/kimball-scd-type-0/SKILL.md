---
name: kimball-scd-type-0
description: "Keep original attribute values immutable. Use when designing, reviewing or implementing type 0: retain original in a dimensional warehouse or BI semantic model."
---

# Type 0: Retain original

## Procedure

1. Identify initial or inherently stable attributes and store their first governed value.
2. Reject later updates except authorized correction procedures.
3. Document immutable attribute semantics for consumers.

## Example

Customer first acquisition channel remains Paid Search even after later purchases through Direct.

## Acceptance check

- Test that repeated loads with changed source channel leave original acquisition unchanged.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Type 0: Retain original](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-0/). Original implementation guidance and example; not a reproduction of the source text.
