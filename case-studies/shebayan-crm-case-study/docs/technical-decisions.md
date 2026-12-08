# Technical Decisions · CRM Software

## Decision record

**Workflow:** Record every stage decision.

Validate stage transitions against pipeline configuration visible to the deal. Store actor, reason and version for each change. Reject a stale drag from an old browser tab and reload that deal. Lead conversion keeps the original acquisition attribution.

**Trade-off:** An append-only transition timeline gives traceability alongside a materialized current stage for fast board filtering. Archive retired stages used by old records.

**Technology:** PostgreSQL, configurable pipelines and a worker for due reminders.

**Revisit trigger:** Reconsider the design when acceptance shows that it cannot stage history stays complete after ownership changes, or when measured throughput or regulatory requirements justify a different model.
