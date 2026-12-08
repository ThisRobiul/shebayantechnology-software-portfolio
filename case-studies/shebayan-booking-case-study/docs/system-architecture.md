# System Architecture · Booking & Reservation System

## Component boundary


```mermaid
flowchart LR
    A["Availability gateway"] --> B["Hold and confirmation service"]
    B --> C["Resource calendar store"]
    B --> D["Expiry and reminder worker"]
```

| Component | Ownership |
| --- | --- |
| Availability gateway | Collects role-scoped inputs and presents the result. |
| Hold and confirmation service | Authorizes the operation, validates state and coordinates the write. |
| Resource calendar store | Owns transactions and canonical records for this case study. |
| Expiry and reminder worker | Receives scoped work or reads committed records, with independent retries when necessary. |

**Technology decision:** PostgreSQL range exclusions, transactional confirmation and asynchronous notifications.

**Write path:** Use PostgreSQL exclusion constraints on active time ranges for exclusive resources and store intervals in UTC with the venue timezone separately. Release expired holds transactionally. During expiry versus confirmation, lock the hold and allow one valid transition. Use a distinct capacity model for seats.

**Scale:** Keep the authoritative domain store in one transaction boundary. Optimize read-heavy reporting with a scoped projection and add background capacity for external work when measured load warrants it.
