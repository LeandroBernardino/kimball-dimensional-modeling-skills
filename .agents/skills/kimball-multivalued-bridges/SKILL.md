---
name: kimball-multivalued-bridges
description: "Model legitimately multiple dimension memberships per event without corrupting totals. Use when designing, reviewing or implementing multivalued dimensions and bridge tables in a dimensional warehouse or BI semantic model."
---

# Multivalued dimensions and bridge tables

## Procedure

1. Assign a group identifier to the set of simultaneous members and create a bridge row per membership.
2. Define weighting, distinct counting and duplication semantics before exposing measures.
3. Apply effective-date constraints when relationships or member contexts vary.

## Example

A course offering has multiple instructors; bridge InstructorGroupKey to InstructorKey and split teaching credit by approved shares.

## Acceptance check

- Assert group/member uniqueness, consistent validity and sum of weights equals one if additive allocation is intended.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Multivalued dimensions and bridge tables](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multivalued-dimension-bridge-table/). Original implementation guidance and example; not a reproduction of the source text.
