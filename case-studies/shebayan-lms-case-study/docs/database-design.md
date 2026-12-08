# Database Design · Learning Management System

## Reference relational model


```mermaid
erDiagram
    ENROLLMENT ||--o{ MODULE_COMPLETION : relates_to
    ENROLLMENT ||--o{ ASSESSMENT_ATTEMPT : relates_to
    ENROLLMENT ||--o{ COURSE_CERTIFICATE : relates_to
    ENROLLMENT {
        uuid id PK
        string learner_id
        string course_id
        int course_version
        string state
    }
    MODULE_COMPLETION {
        uuid id PK
        string enrollment_id
        string module_id
        string completed_at
        string evidence_type
    }
    ASSESSMENT_ATTEMPT {
        uuid id PK
        string enrollment_id
        string assessment_id
        string attempt_no
        int score
    }
    COURSE_CERTIFICATE {
        uuid id PK
        string enrollment_id
        int course_version
        string certificate_id
        string issued_at
    }
```

| Table | Primary key | Domain fields |
| --- | --- | --- |
| `enrollment` | `id` | learner_id, course_id, course_version, state |
| `module_completion` | `id` | enrollment_id, module_id, completed_at, evidence_type |
| `assessment_attempt` | `id` | enrollment_id, assessment_id, attempt_no, score |
| `course_certificate` | `id` | enrollment_id, course_version, certificate_id, issued_at |

**Constraints and indexes:** unique enrollment/module; attempt number unique per assessment; one active issuance per enrollment/version. Reject content and completion writes for a missing enrollment. Persist the course version and assessment grade at assessment closure. Process certificate issuance with a unique enrollment/version key and an auditable revocation decision.

Use a stable primary key for each row and foreign keys for the modeled parent relationships. Materialize foreign key columns from the child reference fields where the business association is direct. Canonical rule, period, device and deployment metadata may be independently owned in a full model. Prevent cross-tenant foreign references with scope-aware keys or equivalent constraints. Use staged additive migrations, backfill fixtures, validate constraints and deploy readers before removing any legacy fields.
