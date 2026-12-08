# Testing · Booking & Reservation System

## Proposed acceptance matrix

| Layer | Scenario | Expected outcome |
| --- | --- | --- |
| Unit | Apply domain rule at valid, minimum and invalid values | An operator can explain a confirmed booking and release its earlier hold without exposing guest information. |
| Integration | Guest confirms at hold expiry | Denied. No protected state changes. |
| API | exclude overlapping active intervals for each resource; unique provider payment key; active time ranges always end after start | Guest requests another guest's reminder history |
| UI | Navigate the primary flow at 390px with keyboard and visible feedback | Controls remain reachable and outcomes are announced. |
| E2E | Find availability in venue time → Create expiring hold → Confirm against the active hold → Notify, reschedule or release | Exactly one transition wins |
| Concurrency | Confirm at expiry boundary | The domain constraint remains true and the rejected operation leaves no partial state. |
| Recovery | Stop the worker after commit and replay after restart | Effects are retried without duplicate records. |
| UAT | Operator reviews final record and history | Business owner signs off against acceptance statement. |

### Domain checks

- Race two guests for one slot.
- Confirm at expiry boundary.
- Reschedule to an occupied slot.
- Verify daylight-saving gap and ambiguous time handling.

### Evidence

This is a design proposal. Screens and records are illustrative. Product integration, load and user acceptance tests are pending implementation. The portfolio audit covers documentation and the portfolio website. The matrix above is a plan for product acceptance.
