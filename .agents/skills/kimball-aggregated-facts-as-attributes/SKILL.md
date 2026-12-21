---
name: kimball-aggregated-facts-as-attributes
description: "Make stable precomputed entity-level metrics usable as dimension filters. Use when designing, reviewing or implementing aggregated facts as dimension attributes in a dimensional warehouse or BI semantic model."
---

# Aggregated facts as dimension attributes

## Procedure

1. Specify calculation window, qualifying events and refresh schedule.
2. Aggregate to the dimension entity grain and assign clearly defined bands if useful.
3. Distinguish current descriptors from historical as-of classifications.

## Example

DimSubscriber contains Previous12MonthSpendBand and a reference date for segmentation.

## Acceptance check

- Recompute selected bands from underlying facts and test cutoff and threshold boundaries.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Aggregated facts as dimension attributes](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/aggregated-fact-attribute/). Original implementation guidance and example; not a reproduction of the source text.
