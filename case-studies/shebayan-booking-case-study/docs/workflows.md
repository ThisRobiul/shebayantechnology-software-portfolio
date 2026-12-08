# Workflows · Booking & Reservation System

## Primary flow

1. Find availability in venue time.
2. Create expiring hold.
3. Confirm against the active hold.
4. Notify, reschedule or release.

### Business process

```mermaid
flowchart TD
    S0["Find availability in venue time"] --> S1
    S1["Create expiring hold"] --> S2
    S2["Confirm against the active hold"] --> S3
    S3["Notify, reschedule or release"]
```

### Request and retry

```mermaid
sequenceDiagram
    actor U as Guest
    participant A as Hold and confirmation service
    participant S as Resource calendar store
    U->>A: POST /v1/reservations
    A->>S: Check scope, key and current state
    alt First valid write
        S-->>A: Commit and return HELD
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
    [*] --> Available
    Available --> Held
    Held --> Confirmed
    Confirmed --> Completed
    Held --> Expired
    Confirmed --> Cancelled
```

A confirmed reservation retains its actual time range and venue timezone, while rescheduling commits an auditable replacement.
