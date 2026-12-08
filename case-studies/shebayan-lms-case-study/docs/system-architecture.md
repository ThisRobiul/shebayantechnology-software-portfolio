# System Architecture · Learning Management System

## Component boundary


```mermaid
flowchart LR
    A["Learner workspace"] --> B["Enrollment and progress service"]
    B --> C["Course and attempt store"]
    B --> D["Certificate issuer"]
```

| Component | Ownership |
| --- | --- |
| Learner workspace | Collects role-scoped inputs and presents the result. |
| Enrollment and progress service | Authorizes the operation, validates state and coordinates the write. |
| Course and attempt store | Owns transactions and canonical records for this case study. |
| Certificate issuer | Receives scoped work or reads committed records, with independent retries when necessary. |

**Technology decision:** Relational progress and enrollment store, object media storage and background issuance.

**Write path:** Authorize all content against enrollment and bind published rules to a version. Evaluate required lessons and passing assessment server-side. Enforce one certificate per eligible enrollment and version. The verification view exposes minimum identity data with consent policy.

**Scale:** Keep the authoritative domain store in one transaction boundary. Optimize read-heavy reporting with a scoped projection and add background capacity for external work when measured load warrants it.
