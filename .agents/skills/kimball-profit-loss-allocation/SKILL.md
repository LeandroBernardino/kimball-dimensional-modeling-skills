---
name: kimball-profit-loss-allocation
description: "Enable granular profitability using governed revenue and cost allocations. Use when designing, reviewing or implementing profit and loss fact tables using allocations in a dimensional warehouse or BI semantic model."
---

# Profit and loss fact tables using allocations

## Procedure

1. Define revenue and cost components, accounting period and atomic revenue grain.
2. Use approved allocation pools and drivers with traceable versions.
3. Calculate profit from additive components and document unallocated exceptions.

## Example

Allocate monthly fulfillment cost to shipped order lines by handling minutes when finance approves that driver.

## Acceptance check

- Reconcile allocated cost pools and net profit to accounting controls by period and currency.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Profit and loss fact tables using allocations](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/profit-loss-fact-table/). Original implementation guidance and example; not a reproduction of the source text.
