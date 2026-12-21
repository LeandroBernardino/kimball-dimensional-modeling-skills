---
name: kimball-dimension-surrogate-keys
description: "Maintain durable warehouse-controlled row identity across sources and versions. Use when designing, reviewing or implementing dimension surrogate keys in a dimensional warehouse or BI semantic model."
---

# Dimension surrogate keys

## Procedure

1. Assign a surrogate per distinct dimension version rather than reusing an operational key.
2. Maintain source crosswalks and resolve facts to the appropriate version.
3. Reserve explicit special rows and consider meaningful date keys separately.

## Example

Customer 123 can have keys 105 and 491 for historical profiles, both tied to one durable identity.

## Acceptance check

- Assert key uniqueness and one current version per durable member.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Dimension surrogate keys](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimension-surrogate-key/). Original implementation guidance and example; not a reproduction of the source text.
