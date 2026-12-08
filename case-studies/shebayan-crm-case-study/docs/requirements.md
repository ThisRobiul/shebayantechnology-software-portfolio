# Requirements · CRM Software

## Functional requirements

| ID | Module | Primary role | Preconditions | Behaviour and acceptance |
| --- | --- | --- | --- | --- |
| CRM-01 | Lead capture and import | Sales Rep | Scope and state must be valid | Configure the scoped record; unauthorized or invalid transitions return an actionable error. |
| CRM-02 | Company contacts | Sales Manager | Scope and state must be valid | Operate the scoped record; unauthorized or invalid transitions return an actionable error. |
| CRM-03 | Pipeline | Sales Manager | Scope and state must be valid | Review the scoped record; unauthorized or invalid transitions return an actionable error. |
| CRM-04 | Reminder scheduler | Sales Manager | Scope and state must be valid | Control the scoped record; unauthorized or invalid transitions return an actionable error. |
| CRM-05 | Quotation and reporting | Sales Manager | Scope and state must be valid | Reconcile the scoped record; unauthorized or invalid transitions return an actionable error. |

Primary operation requires a scoped actor, valid fields (`next_stage`, `version`, `note`) and a valid state. The service shall reject an invalid payload, a stale version or missing permissions without committing business effects. Repeat the command with its original request key to retrieve its result where replay is supported.

### Feature acceptance scenarios

- Merge duplicate lead suggestions.
- Reject invalid stage jump.
- Reject stale version.
- Verify reminders never duplicate on job retry.

### Scope inventory

- Lead Management
- Contact Management
- Company Profiles
- Customer Database
- Sales Pipeline
- Deal Management
- Task Assignment
- Follow-up Reminders
- Activity Timeline
- Sales Reports
- Team Performance
- Communication History
- Quotation Management
- Workflow Automation
- Lead Scoring Design
- Email Integration
- Role Permissions
- Automated Notifications
- Sales Forecasting
- Custom Pipeline Configuration

## Non-functional requirements

- **Performance:** Index the operator’s scoped search path and measure list and posting latency using a representative test fixture. Establish numeric budgets during discovery.
- **Reliability:** Persist domain writes atomically. Introduce a durable outbox for job delivery that crosses the transaction boundary.
- **Availability and recovery:** Carry out a staged backup restore and verify persisted records and authorization before approving production cutover.
- **Accessibility and localization:** Support keyboard-only navigation, accessible names and status announcements. Format locale-specific amounts and dates according to the operator’s configured locale.
- **Maintainability:** Keep domain transitions behind a service interface with targeted input contracts and versioned migrations.
- **Observability:** Record operation outcomes and latency with correlation IDs and alert on failed jobs or inconsistent projections. Apply purpose-specific retention.
