---
name: kimball-accumulating-snapshot
description: "Track a repeatable workflow with milestone dates and evolving status. Use when designing, reviewing or implementing accumulating snapshot fact tables in a dimensional warehouse or BI semantic model."
---

# Accumulating snapshot fact tables

## Procedure

1. Identify stable process-instance key and ordered milestone roles.
2. Insert at entry and update the same row as milestones become known.
3. Add process durations and milestone indicators, using not-yet-known dates until completion.

## Example

FactLoanApplication stores application, underwriting, decision and funding date keys per application.

## Acceptance check

- Check one row per instance, valid milestone chronology and replay-safe updates.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Accumulating snapshot fact tables](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/accumulating-snapshot-fact-table/). Original implementation guidance and example; not a reproduction of the source text.
