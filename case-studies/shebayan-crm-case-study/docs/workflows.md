# Workflows · CRM Software

## Primary flow

1. Capture and deduplicate lead.
2. Assign an owner and qualify.
3. Link quotation and log stage transitions.
4. Close with outcome or loss reason.

### Business process

```mermaid
flowchart TD
    S0["Capture and deduplicate lead"] --> S1
    S1["Assign an owner and qualify"] --> S2
    S2["Link quotation and log stage transitions"] --> S3
    S3["Close with outcome or loss reason"]
```

### Request and retry

```mermaid
sequenceDiagram
    actor U as Sales Rep
    participant A as Pipeline transition service
    participant S as Deals and activity ledger
    U->>A: POST /v1/deals
    A->>S: Check scope, key and current state
    alt First valid write
        S-->>A: Commit and return QUALIFIED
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
    [*] --> New
    New --> Qualified
    Qualified --> Proposal
    Proposal --> Won
    Qualified --> Lost
    Proposal --> Lost
```

Deal state is scoped to the configured pipeline and closing a won deal records attribution and the accepted quote revision.
