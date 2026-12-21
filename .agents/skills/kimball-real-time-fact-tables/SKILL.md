---
name: kimball-real-time-fact-tables
description: "Deliver low-latency facts with consistent and recoverable analytical state. Use when designing, reviewing or implementing real-time fact tables in a dimensional warehouse or BI semantic model."
---

# Real-time fact tables

## Procedure

1. Define latency, freshness and consistency expectations.
2. Separate recent mutable data from stable historical data when the engine benefits and use idempotent event processing.
3. Reconcile late events, partition transitions and aggregate refreshes.

## Example

A live machine alert fact is streamed into recent partitions and compacted into historical storage after a watermark.

## Acceptance check

- Replay events, test concurrent readers, measure freshness and reconcile hot plus historical totals without duplicates.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Real-time fact tables](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/realtime-fact-table/). Original implementation guidance and example; not a reproduction of the source text.
