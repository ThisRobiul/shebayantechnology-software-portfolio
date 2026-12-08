# Interview walkthrough

Open with the user handoff: guest → scheduler. Explain the consequence of failure using this scenario: Two visitors see an open slot and try to book it at the same time.

Describe how the service and datastore protect the primary write. Use PostgreSQL exclusion constraints on active time ranges for exclusive resources and store intervals in UTC with the venue timezone separately. Release expired holds transactionally. During expiry versus confirmation, lock the hold and allow one valid transition. Use a distinct capacity model for seats.

Explain the trade-off. Fixed slots simplify configuration, while interval exclusion handles variable durations. Rescheduling holds the replacement before releasing the original.

Close with the acceptance criteria and the evidence boundary. An operator can explain a confirmed booking and release its earlier hold without exposing guest information. This is a design proposal. Screens and records are illustrative. Product integration, load and user acceptance tests are pending implementation.
