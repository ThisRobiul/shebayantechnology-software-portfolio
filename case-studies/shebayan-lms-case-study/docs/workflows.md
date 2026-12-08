# Workflows · Learning Management System

## Primary flow

1. Enroll in a published course.
2. Complete modules and submit attempt.
3. Evaluate eligibility against version.
4. Issue a certificate or display remaining requirements.

### Business process

```mermaid
flowchart TD
    S0["Enroll in a published course"] --> S1
    S1["Complete modules and submit attempt"] --> S2
    S2["Evaluate eligibility against version"] --> S3
    S3["Issue a certificate or display remaining requirements"]
```

### Request and retry

```mermaid
sequenceDiagram
    actor U as Learner
    participant A as Enrollment and progress service
    participant S as Course and attempt store
    U->>A: POST /v1/module-completions
    A->>S: Check scope, key and current state
    alt First valid write
        S-->>A: Commit and return RECORDED
    else Same key and payload
        S-->>A: Return recorded result
    else Version or payload conflict
        S-->>A: Reject update
    end
    A-->>U: Record, replay or conflict
```

### Domain lifecycle

```mermaid
stateDiagram-v2
    [*] --> Enrolled
    Enrolled --> InProgress
    InProgress --> Eligible
    Eligible --> Certified
    InProgress --> Suspended
    Certified --> Revoked
```

Issuance references enrollment and course version, and an assessment attempt contributes only after its grade has been finalized.
