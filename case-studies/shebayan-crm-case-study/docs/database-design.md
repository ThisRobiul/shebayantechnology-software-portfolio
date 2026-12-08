# Database Design · CRM Software

## Reference relational model


```mermaid
erDiagram
    DEAL ||--o{ STAGE_TRANSITION : relates_to
    DEAL ||--o{ FOLLOW_UP_TASK : relates_to
    DEAL ||--o{ QUOTATION : relates_to
    DEAL {
        uuid id PK
        string owner_id
        string pipeline_id
        int stage_version
    }
    STAGE_TRANSITION {
        uuid id PK
        string deal_id
        string actor_id
        string from_stage
        string to_stage
    }
    FOLLOW_UP_TASK {
        uuid id PK
        string deal_id
        string assignee_id
        string due_at
        string completed_at
    }
    QUOTATION {
        uuid id PK
        string deal_id
        string revision
        int amount_paisa
        string currency
    }
```

| Table | Primary key | Domain fields |
| --- | --- | --- |
| `deal` | `id` | owner_id, pipeline_id, stage_version |
| `stage_transition` | `id` | deal_id, actor_id, from_stage, to_stage |
| `follow_up_task` | `id` | deal_id, assignee_id, due_at, completed_at |
| `quotation` | `id` | deal_id, revision, amount_paisa, currency |

**Constraints and indexes:** index team and current stage; unique deal/version transition; deduplicate notifications by task/due window. Lead identity is keyed by normalized contact and team, with explicit merge review when ownership differs. Read/write filters apply to team and owner. Database versions protect simultaneous stage transitions.

Use a stable primary key for each row and foreign keys for the modeled parent relationships. Materialize foreign key columns from the child reference fields where the business association is direct. Canonical rule, period, device and deployment metadata may be independently owned in a full model. Prevent cross-tenant foreign references with scope-aware keys or equivalent constraints. Use staged additive migrations, backfill fixtures, validate constraints and deploy readers before removing any legacy fields.
