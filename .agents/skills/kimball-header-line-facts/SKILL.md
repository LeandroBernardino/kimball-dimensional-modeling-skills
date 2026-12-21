---
name: kimball-header-line-facts
description: "Model transaction lines with appropriate document-header context. Use when designing, reviewing or implementing header/line fact tables in a dimensional warehouse or BI semantic model."
---

# Header/line fact tables

## Procedure

1. Declare line-level event identity and propagate header dimension roles and reference numbers.
2. Keep header-only measures separate or allocate by an approved rule.
3. Retain header fact only for meaningful independent grain or performance.

## Example

InvoiceLine holds BillingCustomerKey, InvoiceDateKey and InvoiceNumber but not repeated invoice totals.

## Acceptance check

- Sum line amounts and reconcile to invoice totals while checking no header amount is multiplied by line count.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Header/line fact tables](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/header-line-fact-table/). Original implementation guidance and example; not a reproduction of the source text.
