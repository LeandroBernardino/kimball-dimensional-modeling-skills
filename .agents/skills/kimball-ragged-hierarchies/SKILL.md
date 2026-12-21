---
name: kimball-ragged-hierarchies
description: "Support unpredictable-depth or shared hierarchy structures. Use when designing, reviewing or implementing ragged/variable depth hierarchies in a dimensional warehouse or BI semantic model."
---

# Ragged/variable depth hierarchies

## Procedure

1. Identify ancestor paths, alternative trees, ownership and effective-date requirements.
2. Build a closure or path bridge with ancestor, descendant, distance and validity where required.
3. Use materialized path strings only when single-path and relabeling tradeoffs are acceptable.

## Example

An organization chart uses ancestor-descendant closure rows to roll employee costs to any manager.

## Acceptance check

- Check cycles, self-path policy, duplicate paths, time slices and double-count risk for shared nodes.
- Document assumptions, affected table grain, and any required business approval. Do not silently invent source rules.

## Source

Kimball Group, [Ragged/variable depth hierarchies](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/ragged-variable-depth-hierarchy/). Original implementation guidance and example; not a reproduction of the source text.
