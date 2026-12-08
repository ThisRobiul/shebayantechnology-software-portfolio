# System Architecture · CRM Software

## Component boundary


```mermaid
flowchart LR
    A["Sales workspace"] --> B["Pipeline transition service"]
    B --> C["Deals and activity ledger"]
    B --> D["Reminder queue"]
```

| Component | Ownership |
| --- | --- |
| Sales workspace | Collects role-scoped inputs and presents the result. |
| Pipeline transition service | Authorizes the operation, validates state and coordinates the write. |
| Deals and activity ledger | Owns transactions and canonical records for this case study. |
| Reminder queue | Receives scoped work or reads committed records, with independent retries when necessary. |

**Technology decision:** PostgreSQL, configurable pipelines and a worker for due reminders.

**Write path:** Validate stage transitions against pipeline configuration visible to the deal. Store actor, reason and version for each change. Reject a stale drag from an old browser tab and reload that deal. Lead conversion keeps the original acquisition attribution.

**Scale:** Keep the authoritative domain store in one transaction boundary. Optimize read-heavy reporting with a scoped projection and add background capacity for external work when measured load warrants it.
