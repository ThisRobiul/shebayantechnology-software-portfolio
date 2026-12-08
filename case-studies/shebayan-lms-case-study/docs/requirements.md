# Requirements · Learning Management System

## Functional requirements

| ID | Module | Primary role | Preconditions | Behaviour and acceptance |
| --- | --- | --- | --- | --- |
| LMS-01 | Course builder and publication | Instructor | Scope and state must be valid | Configure the scoped record; unauthorized or invalid transitions return an actionable error. |
| LMS-02 | Enrollment | Learner | Scope and state must be valid | Operate the scoped record; unauthorized or invalid transitions return an actionable error. |
| LMS-03 | Content delivery | Issuer | Scope and state must be valid | Review the scoped record; unauthorized or invalid transitions return an actionable error. |
| LMS-04 | Assignments and exams | Issuer | Scope and state must be valid | Control the scoped record; unauthorized or invalid transitions return an actionable error. |
| LMS-05 | Progress | Issuer | Scope and state must be valid | Reconcile the scoped record; unauthorized or invalid transitions return an actionable error. |
| LMS-06 | Certificate verification | Issuer | Scope and state must be valid | Audit the scoped record; unauthorized or invalid transitions return an actionable error. |

Primary operation requires a scoped actor, valid fields (`enrollment`, `module`, `course_version`) and a valid state. The service shall reject an invalid payload, a stale version or missing permissions without committing business effects. Repeat the command with its original request key to retrieve its result where replay is supported.

### Feature acceptance scenarios

- Replay lesson completion.
- Reject a failed assessment.
- Publish new course version mid-enrollment.
- Issue only one certificate on concurrent retries.

### Scope inventory

- Course builder and publication
- Enrollment
- Content delivery
- Assignments and exams
- Progress
- Certificate verification

## Non-functional requirements

- **Performance:** Index the operator’s scoped search path and measure list and posting latency using a representative test fixture. Establish numeric budgets during discovery.
- **Reliability:** Persist domain writes atomically. Introduce a durable outbox for job delivery that crosses the transaction boundary.
- **Availability and recovery:** Carry out a staged backup restore and verify persisted records and authorization before approving production cutover.
- **Accessibility and localization:** Support keyboard-only navigation, accessible names and status announcements. Format locale-specific amounts and dates according to the operator’s configured locale.
- **Maintainability:** Keep domain transitions behind a service interface with targeted input contracts and versioned migrations.
- **Observability:** Record operation outcomes and latency with correlation IDs and alert on failed jobs or inconsistent projections. Apply purpose-specific retention.
