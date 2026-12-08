# Requirements · Booking & Reservation System

## Functional requirements

| ID | Module | Primary role | Preconditions | Behaviour and acceptance |
| --- | --- | --- | --- | --- |
| BOOKING-01 | Resource calendars | Guest | Scope and state must be valid | Configure the scoped record; unauthorized or invalid transitions return an actionable error. |
| BOOKING-02 | Temporary holds | Scheduler | Scope and state must be valid | Operate the scoped record; unauthorized or invalid transitions return an actionable error. |
| BOOKING-03 | Confirmation | Scheduler | Scope and state must be valid | Review the scoped record; unauthorized or invalid transitions return an actionable error. |
| BOOKING-04 | Reschedule/cancellation | Scheduler | Scope and state must be valid | Control the scoped record; unauthorized or invalid transitions return an actionable error. |
| BOOKING-05 | Reminders | Scheduler | Scope and state must be valid | Reconcile the scoped record; unauthorized or invalid transitions return an actionable error. |

Primary operation requires a scoped actor, valid fields (`resource`, `start`, `end`) and a valid state. The service shall reject an invalid payload, a stale version or missing permissions without committing business effects. Repeat the command with its original request key to retrieve its result where replay is supported.

### Feature acceptance scenarios

- Race two guests for one slot.
- Confirm at expiry boundary.
- Reschedule to an occupied slot.
- Verify daylight-saving gap and ambiguous time handling.

### Scope inventory

- Hotels
- Clinics
- Consulting Services
- Event Venues
- Appointment-based Businesses
- Booking Calendar
- Resource Management
- Availability Checking
- Time Slot Management
- Online Reservations
- Booking Confirmation
- Customer Management
- Payments
- Cancellation and Rescheduling
- Reminder Notifications
- Booking Reports
- Double booking prevention
- Database locking and transactions
- Concurrent booking
- Timezone management
- Availability algorithms
- Booking expiration
- Cancellation policies

## Non-functional requirements

- **Performance:** Index the operator’s scoped search path and measure list and posting latency using a representative test fixture. Establish numeric budgets during discovery.
- **Reliability:** Persist domain writes atomically. Introduce a durable outbox for job delivery that crosses the transaction boundary.
- **Availability and recovery:** Carry out a staged backup restore and verify persisted records and authorization before approving production cutover.
- **Accessibility and localization:** Support keyboard-only navigation, accessible names and status announcements. Format locale-specific amounts and dates according to the operator’s configured locale.
- **Maintainability:** Keep domain transitions behind a service interface with targeted input contracts and versioned migrations.
- **Observability:** Record operation outcomes and latency with correlation IDs and alert on failed jobs or inconsistent projections. Apply purpose-specific retention.
