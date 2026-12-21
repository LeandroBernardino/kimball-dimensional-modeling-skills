# Agent instructions: dimensional modeling

Use the catalog in README.md and load the minimum applicable skill files under `.agents/skills/`. Each skill includes a primary source, procedure, example and acceptance check. Treat examples as illustrations, never facts about the user's systems.

## Workflow

1. Clarify measurable decisions, KPI definitions, business owners, source evidence and known limitations. Profile source grain, duplicates, keys, cardinalities, time semantics and data quality.
2. Identify operational business processes; create a bus matrix with shared dimension entities and stakeholder responsibility. Start with one process at a time.
3. Declare one plain-language grain for each fact. Classify it as transaction, periodic snapshot, accumulating snapshot or factless, unless a special pattern is justified.
4. Identify descriptive dimensions; decide conformance, keys, hierarchy, role-playing, unknown members and attribute-level history semantics.
5. Identify measure inputs and their grain, units, currency, aggregation behavior, missing values and calculation rules. Prefer additive components to precalculated ratios.
6. Design relationships, as-of lookup, idempotent ETL/ELT, incremental loads, late arrivals, quality checks and audit lineage. Avoid raw fact-to-fact joins and unnecessary snowflakes or centipede facts.
7. Deliver a bus matrix, grain statement per fact, conceptual star diagram, dimensional dictionary, source mappings, measure specifications, history policy, loading strategy, validation SQL/test cases and unresolved decisions.
8. Verify fact uniqueness, dimension-key uniqueness, orphan prevention, as-of lookup, reconciliation, additivity, fanout prevention and representative semantic-model totals. Report which checks were actually run.

## Platform guidance

- Fabric: implement the dimensional presentation layer in the selected Lakehouse or Warehouse; choose supported pipeline, notebook or SQL transformations. Do not assume that every storage-engine feature is available.
- Power BI: expose business-readable dimension attributes and explicit measures; use relationships consistent with the fact grain and validate filter behavior. Use dedicated role-playing dimension tables when independent filtering is required. Calculate ratios from aggregated components.
- SQL: use set-based tests and engine-specific syntax. Validate transactional merge/upsert and key-generation behavior before deploying.

Use primary sources for clarification. Do not claim that any technique is universally appropriate; record why it was selected and any trade-offs. Do not expose confidential data in examples or diagnostics.
