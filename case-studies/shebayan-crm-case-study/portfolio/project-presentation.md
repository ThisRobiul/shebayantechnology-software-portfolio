# Architecture presentation

1. Introduce sales teams managing shared leads and customer accounts and the workflow issue. Reassignments and edits leave teams unable to explain why a deal changed stage.
2. Show the workflow: Capture and deduplicate lead → Assign an owner and qualify → Link quotation and log stage transitions → Close with outcome or loss reason.
3. Walk through [the component boundary](../docs/system-architecture.md) and [the data model](../docs/database-design.md).
4. Discuss the main trade-off. An append-only transition timeline gives traceability alongside a materialized current stage for fast board filtering. Archive retired stages used by old records.
5. Demonstrate a failure scenario: Rep drags deal with stale version.
6. Close with the current status and [roadmap](../docs/roadmap.md).
