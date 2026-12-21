---
name: kimball-scd-type-2
description: "Maintain full dimension attribute version history. Use when designing, reviewing or implementing type 2: add new row in a dimensional warehouse or BI semantic model."
---

# Type 2: Add new row

## Procedure

1. Detect actual Type 2 changes by durable identity.
2. Close prior row and insert a new surrogate version with half-open validity boundaries and current flag.
3. Resolve facts against effective event time, including out-of-order arrivals.

## Example

Customer moves from Gold to Platinum on 2027-02-01; earlier receipts retain the Gold version.

## Acceptance check

- Assert non-overlapping intervals, one current row per member and exactly one valid as-of match.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Type 2: Add new row](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-2/). Original implementation guidance and example; not a reproduction of the source text.
