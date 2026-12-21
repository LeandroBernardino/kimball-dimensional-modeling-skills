# Kimball Dimensional Modeling Skills

An independent, agent-oriented collection of 81 skills mapped one-to-one to the Kimball Group's published dimensional modeling techniques. Each skill provides an original action-oriented procedure, a practical example and an acceptance check with its primary source link. No source article is reproduced.

## Usage

- Start with [AGENTS.md](AGENTS.md) for the end-to-end workflow.
- Browse the [skill catalog](#catalog), then load only the relevant SKILL.md files from `.agents/skills/` into your coding agent or copy individual directories into that agent's supported skills directory.
- Use [manifest.json](manifest.json) for automated discovery and coverage checks.
- Apply the techniques to relational SQL warehouses, Microsoft Fabric Lakehouse/Warehouse, and Power BI semantic models; adapt implementation syntax to the selected platform.
- Run `python3 scripts/validate_catalog.py` to check coverage, paths, unique names and frontmatter. This is structural validation, not a substitute for data-specific testing.

## Catalog

### Fundamental Concepts

- [Gather business requirements and data realities](.agents/skills/kimball-requirements-discovery/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/business-requirements-data-realities/))
- [Collaborative dimensional modeling workshops](.agents/skills/kimball-modeling-workshops/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/collaborative-modeling-workshop/))
- [Four step dimensional design process](.agents/skills/kimball-four-step-design/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/four-4-step-design-process/))
- [Business processes](.agents/skills/kimball-business-processes/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/business-process/))
- [Grain](.agents/skills/kimball-declare-grain/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/grain/))
- [Dimensions for descriptive context](.agents/skills/kimball-descriptive-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimensions-for-context/))
- [Facts for measurements](.agents/skills/kimball-measurement-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/facts-for-measurement/))
- [Star schemas and OLAP cubes](.agents/skills/kimball-star-schema-olap/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/star-schema-olap-cube/))
- [Graceful extensions to dimensional models](.agents/skills/kimball-extend-model/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/extensions/))

### Basic Fact Table Techniques

- [Fact table structure](.agents/skills/kimball-fact-table-structure/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/fact-table-structure/))
- [Additive, semi-additive, and non-additive facts](.agents/skills/kimball-fact-additivity/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/additive-semi-additive-non-additive-fact/))
- [Nulls in fact tables](.agents/skills/kimball-fact-nulls/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/fact-table-null/))
- [Conformed facts](.agents/skills/kimball-conformed-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/conformed-fact/))
- [Transaction fact tables](.agents/skills/kimball-transaction-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/transaction-fact-table/))
- [Periodic snapshot fact tables](.agents/skills/kimball-periodic-snapshot/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/periodic-snapshot-fact-table/))
- [Accumulating snapshot fact tables](.agents/skills/kimball-accumulating-snapshot/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/accumulating-snapshot-fact-table/))
- [Factless fact tables](.agents/skills/kimball-factless-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/factless-fact-table/))
- [Aggregated fact tables or cubes](.agents/skills/kimball-aggregate-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/aggregate-fact-table-cube/))
- [Consolidated fact tables](.agents/skills/kimball-consolidated-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/consolidated-fact-table/))

### Basic Dimension Table Techniques

- [Dimension table structure](.agents/skills/kimball-dimension-table-structure/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimension-table-structure/))
- [Dimension surrogate keys](.agents/skills/kimball-dimension-surrogate-keys/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimension-surrogate-key/))
- [Natural, durable and supernatural keys](.agents/skills/kimball-natural-durable-keys/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/natural-durable-supernatural-key/))
- [Drilling down](.agents/skills/kimball-drill-down/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/drilling-down/))
- [Degenerate dimensions](.agents/skills/kimball-degenerate-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/degenerate-dimension/))
- [Denormalized flattened dimensions](.agents/skills/kimball-flatten-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/denormalized-flattened-dimension/))
- [Multiple hierarchies in dimensions](.agents/skills/kimball-multiple-hierarchies/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multiple-hierarchies/))
- [Flags and indicators as dimension attributes](.agents/skills/kimball-descriptive-flags/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/flag-indicator-attribute/))
- [Null attributes in dimensions](.agents/skills/kimball-dimension-null-attributes/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/null-dimension-attribute/))
- [Calendar date dimension](.agents/skills/kimball-calendar-date-dimension/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/calendar-date-dimension/))
- [Role playing dimensions](.agents/skills/kimball-role-playing-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/role-playing-dimension/))
- [Junk dimensions](.agents/skills/kimball-junk-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/junk-dimension/))
- [Snowflaked dimensions](.agents/skills/kimball-avoid-snowflakes/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/snowflake-dimension/))
- [Outrigger dimensions](.agents/skills/kimball-outrigger-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/outrigger-dimension/))

### Integration via Conformed Dimensions

- [Conformed dimensions](.agents/skills/kimball-conformed-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/conformed-dimension/))
- [Shrunken rollup dimensions](.agents/skills/kimball-shrunken-rollup-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/shrunken-rollup-dimension/))
- [Drilling across](.agents/skills/kimball-drill-across/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/drilling-across/))
- [Value chain](.agents/skills/kimball-value-chain/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/value-chain/))
- [Enterprise data warehouse bus architecture](.agents/skills/kimball-enterprise-bus-architecture/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/enterprise-data-warehouse-bus-architecture/))
- [Enterprise data warehouse bus matrix](.agents/skills/kimball-enterprise-bus-matrix/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/enterprise-data-warehouse-bus-matrix/))
- [Opportunity/stakeholder matrix](.agents/skills/kimball-stakeholder-matrix/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/opportunity-stakeholder-matrix/))

### Slowly Changing Dimension Techniques

- [Type 0: Retain original](.agents/skills/kimball-scd-type-0/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-0/))
- [Type 1: Overwrite](.agents/skills/kimball-scd-type-1/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-1/))
- [Type 2: Add new row](.agents/skills/kimball-scd-type-2/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-2/))
- [Type 3: Add new attribute](.agents/skills/kimball-scd-type-3/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-3/))
- [Type 4: Add mini-dimension](.agents/skills/kimball-scd-type-4/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-4-mini-dimension/))
- [Type 5: Add mini-dimension and Type 1 outrigger](.agents/skills/kimball-scd-type-5/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-5/))
- [Type 6: Add Type 1 attributes to Type 2 dimension](.agents/skills/kimball-scd-type-6/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-6/))
- [Type 7: Dual Type 1 and Type 2 dimensions](.agents/skills/kimball-scd-type-7/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-7/))

### Dimension Hierarchy Techniques

- [Fixed depth positional hierarchies](.agents/skills/kimball-fixed-depth-hierarchies/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/fixed-depth-hierarchy/))
- [Slightly ragged/variable depth hierarchies](.agents/skills/kimball-slightly-ragged-hierarchies/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/slightly-ragged-variable-depth-hierarchy/))
- [Ragged/variable depth hierarchies](.agents/skills/kimball-ragged-hierarchies/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/ragged-variable-depth-hierarchy/))

### Advanced Fact Table Techniques

- [Fact table surrogate key](.agents/skills/kimball-fact-surrogate-key/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/fact-surrogate-key/))
- [Centipede fact table](.agents/skills/kimball-avoid-centipede-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/centipede-fact-table/))
- [Numeric values as attributes or facts](.agents/skills/kimball-numeric-fact-or-attribute/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/numeric/))
- [Lag/duration facts](.agents/skills/kimball-lag-duration-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/lag-duration-fact/))
- [Header/line fact tables](.agents/skills/kimball-header-line-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/header-line-fact-table/))
- [Allocated facts](.agents/skills/kimball-allocated-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/allocated-fact/))
- [Profit and loss fact tables using allocations](.agents/skills/kimball-profit-loss-allocation/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/profit-loss-fact-table/))
- [Multiple currency facts](.agents/skills/kimball-multiple-currencies/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multiple-currencies/))
- [Multiple units of measure](.agents/skills/kimball-multiple-units-of-measure/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multiple-units-of-measure/))
- [Year-to-date facts](.agents/skills/kimball-year-to-date-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/year-to-date-fact/))
- [Multipass SQL to avoid fact-to-fact table joins](.agents/skills/kimball-multipass-fact-queries/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multipass-sql/))
- [Timespan tracking in fact tables](.agents/skills/kimball-fact-timespan-tracking/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/timespan-fact-table/))
- [Late arriving facts](.agents/skills/kimball-late-arriving-facts/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/late-arriving-fact/))

### Advanced Dimension Table Techniques

- [Dimension-to-dimension table joins](.agents/skills/kimball-dimension-to-dimension-joins/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dimension-to-dimension-join/))
- [Multivalued dimensions and bridge tables](.agents/skills/kimball-multivalued-bridges/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multivalued-dimension-bridge-table/))
- [Behavior tag time series](.agents/skills/kimball-behavior-tag-series/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/behavior-tag-series-attribute/))
- [Behavior study group](.agents/skills/kimball-behavior-study-groups/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/behavior-study-group/))
- [Aggregated facts as dimension attributes](.agents/skills/kimball-aggregated-facts-as-attributes/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/aggregated-fact-attribute/))
- [Dynamic value banding](.agents/skills/kimball-dynamic-value-banding/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/dynamic-value-banding/))
- [Text comments](.agents/skills/kimball-text-comments/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/text-comment/))
- [Multiple time zones](.agents/skills/kimball-multiple-time-zones/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/multiple-time-zones/))
- [Measure type dimensions](.agents/skills/kimball-measure-type-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/measure-type-dimension/))
- [Step dimensions](.agents/skills/kimball-step-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/step-dimension/))
- [Hot swappable dimensions](.agents/skills/kimball-hot-swappable-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/hot-swappable-dimension/))
- [Abstract generic dimensions](.agents/skills/kimball-avoid-generic-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/abstract-generic-dimension/))
- [Audit dimensions](.agents/skills/kimball-audit-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/audit-dimension/))
- [Late arriving dimensions](.agents/skills/kimball-late-arriving-dimensions/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/late-arriving-dimension/))

### Special Purpose Schemas

- [Supertype and subtype schemas for heterogeneous products](.agents/skills/kimball-supertype-subtype-schemas/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/supertype-subtype-heterogeneous/))
- [Real-time fact tables](.agents/skills/kimball-real-time-fact-tables/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/realtime-fact-table/))
- [Error event schemas](.agents/skills/kimball-error-event-schemas/SKILL.md) ([source](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/error-event-schema/))

## Attribution

The technique names and underlying concepts are attributed to Ralph Kimball and the Kimball Group: [official technique index](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/), reviewed 2026-12-21. This repository is independent and not endorsed by the Kimball Group. Example schemas, workflows and checks are original educational adaptations. The Dynamic Value Banding page was accessible through its indexed result, rather than a direct open. No affiliation or ownership of the original material is claimed.
