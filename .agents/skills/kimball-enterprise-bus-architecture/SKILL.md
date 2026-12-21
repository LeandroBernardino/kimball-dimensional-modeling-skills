---
name: kimball-enterprise-bus-architecture
description: "Plan incremental enterprise integration through common dimensions. Use when designing, reviewing or implementing enterprise data warehouse bus architecture in a dimensional warehouse or BI semantic model."
---

# Enterprise data warehouse bus architecture

## Procedure

1. Inventory processes and reusable dimension entities.
2. Define shared dimension stewardship and conformance rules.
3. Deliver one prioritized process at a time while preserving future integration contract.

## Example

Start with invoice facts and a governed customer dimension, then reuse it in support and collections.

## Acceptance check

- Review each release for conformance and independent usefulness, regardless of storage platform.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Enterprise data warehouse bus architecture](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/enterprise-data-warehouse-bus-architecture/). Original implementation guidance and example; not a reproduction of the source text.
