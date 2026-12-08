# Database Design · Booking & Reservation System

## Reference relational model


```mermaid
erDiagram
    RESERVATION ||--o{ RESERVED_INTERVAL : relates_to
    RESERVATION ||--o{ BOOKING_PAYMENT : relates_to
    RESERVATION ||--o{ BOOKING_EVENT : relates_to
    RESERVATION {
        uuid id PK
        string tenant_id
        string resource_id
        string venue_zone
        string status
    }
    RESERVED_INTERVAL {
        uuid id PK
        string reservation_id
        string start_at
        string end_at
        string expires_at
    }
    BOOKING_PAYMENT {
        uuid id PK
        string reservation_id
        string payment_key
        string state
        int amount_paisa
    }
    BOOKING_EVENT {
        uuid id PK
        string reservation_id
        string actor_id
        string event_kind
        string created_at
    }
```

| Table | Primary key | Domain fields |
| --- | --- | --- |
| `reservation` | `id` | tenant_id, resource_id, venue_zone, status |
| `reserved_interval` | `id` | reservation_id, start_at, end_at, expires_at |
| `booking_payment` | `id` | reservation_id, payment_key, state, amount_paisa |
| `booking_event` | `id` | reservation_id, actor_id, event_kind, created_at |

**Constraints and indexes:** exclude overlapping active intervals for each resource; unique provider payment key; active time ranges always end after start. Persist the start/end range and state transition together. Expired holds should be released opportunistically under the same lock as confirmation. Refund and rescheduling rules are explicit snapshots.

Use a stable primary key for each row and foreign keys for the modeled parent relationships. Materialize foreign key columns from the child reference fields where the business association is direct. Canonical rule, period, device and deployment metadata may be independently owned in a full model. Prevent cross-tenant foreign references with scope-aware keys or equivalent constraints. Use staged additive migrations, backfill fixtures, validate constraints and deploy readers before removing any legacy fields.
