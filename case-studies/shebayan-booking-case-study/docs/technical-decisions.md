# Technical Decisions · Booking & Reservation System

## Decision record

**Workflow:** Hold the slot before confirmation.

Use PostgreSQL exclusion constraints on active time ranges for exclusive resources and store intervals in UTC with the venue timezone separately. Release expired holds transactionally. During expiry versus confirmation, lock the hold and allow one valid transition. Use a distinct capacity model for seats.

**Trade-off:** Fixed slots simplify configuration, while interval exclusion handles variable durations. Rescheduling holds the replacement before releasing the original.

**Technology:** PostgreSQL range exclusions, transactional confirmation and asynchronous notifications.

**Revisit trigger:** Reconsider the design when acceptance shows that it cannot exclusive capacity is never exceeded by simultaneous holds, or when measured throughput or regulatory requirements justify a different model.
