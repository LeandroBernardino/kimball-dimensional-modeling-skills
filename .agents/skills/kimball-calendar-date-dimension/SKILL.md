---
name: kimball-calendar-date-dimension
description: "Provide governed calendar and fiscal reporting context. Use when designing, reviewing or implementing calendar date dimension in a dimensional warehouse or BI semantic model."
---

# Calendar date dimension

## Procedure

1. Generate all required dates and attributes for calendar, fiscal and holiday logic.
2. Assign a stable key and separate placeholder records for unknown or pending dates.
3. Keep detailed event timestamps on facts and use a separate time-of-day dimension if required.

## Example

DimDate includes DateKey 20270115, Date, ISOWeekYear, FiscalPeriod and IsBusinessDay.

## Acceptance check

- Test leap day, week-year boundaries, fiscal year transitions and full fact date coverage.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Calendar date dimension](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/calendar-date-dimension/). Original implementation guidance and example; not a reproduction of the source text.
