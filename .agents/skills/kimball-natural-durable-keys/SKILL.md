---
name: kimball-natural-durable-keys
description: "Distinguish source identifiers, persistent entity identities and version keys. Use when designing, reviewing or implementing natural, durable and supernatural keys in a dimensional warehouse or BI semantic model."
---

# Natural, durable and supernatural keys

## Procedure

1. Profile natural IDs for reuse, changes and source overlap.
2. Assign a stable warehouse identity using a governed crosswalk.
3. Use a separate surrogate identifier for each version of that identity.

## Example

A customer ID changes after a CRM migration; both IDs map to durable CustomerId 72.

## Acceptance check

- Check every mapping for ambiguity, and validate multiple versions retain the same durable key.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Natural, durable and supernatural keys](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/natural-durable-supernatural-key/). Original implementation guidance and example; not a reproduction of the source text.
