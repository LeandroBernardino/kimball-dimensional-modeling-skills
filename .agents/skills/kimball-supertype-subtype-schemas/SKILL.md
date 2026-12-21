---
name: kimball-supertype-subtype-schemas
description: "Support heterogeneous offerings with common and specialized facts and dimensions. Use when designing, reviewing or implementing supertype and subtype schemas for heterogeneous products in a dimensional warehouse or BI semantic model."
---

# Supertype and subtype schemas for heterogeneous products

## Procedure

1. Find the common subset of compatible metrics, descriptors and grain.
2. Create common core facts and dimensions and separate subtype stars for specialized attributes and measurements.
3. Reconcile subtype coverage to the core without joining incompatible atomic grains.

## Example

A utility models common customer contracts and separate electricity, gas and broadband service details.

## Acceptance check

- Check shared control totals and that every subtype record maps to an appropriate core entity when required.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Supertype and subtype schemas for heterogeneous products](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/supertype-subtype-heterogeneous/). Original implementation guidance and example; not a reproduction of the source text.
