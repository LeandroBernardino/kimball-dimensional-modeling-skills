---
name: kimball-multiple-time-zones
description: "Keep global and local calendar analysis correct. Use when designing, reviewing or implementing multiple time zones in a dimensional warehouse or BI semantic model."
---

# Multiple time zones

## Procedure

1. Store an unambiguous UTC event timestamp and relevant source time-zone identity.
2. Derive UTC and local date/time keys using applicable historical zone rules.
3. Expose separate time roles and define which clock drives KPIs.

## Example

A transaction made at 00:15 local time can have a UTC date belonging to the preceding day.

## Acceptance check

- Test daylight-saving repeat/gap cases, midnight crossing and UTC-to-local round trips.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Multiple time zones](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multiple-time-zones/). Original implementation guidance and example; not a reproduction of the source text.
