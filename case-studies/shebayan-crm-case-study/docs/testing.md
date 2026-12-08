# Testing · CRM Software

## Proposed acceptance matrix

| Layer | Scenario | Expected outcome |
| --- | --- | --- |
| Unit | Apply domain rule at valid, minimum and invalid values | The manager can follow every deal stage, owner and closing reason from first inquiry. |
| Integration | Rep drags deal with stale version | Denied. No protected state changes. |
| API | index team and current stage; unique deal/version transition; deduplicate notifications by task/due window | Rep exports leads outside their team |
| UI | Navigate the primary flow at 390px with keyboard and visible feedback | Controls remain reachable and outcomes are announced. |
| E2E | Capture and deduplicate lead → Assign an owner and qualify → Link quotation and log stage transitions → Close with outcome or loss reason | Board reloads the authoritative stage |
| Concurrency | Reject invalid stage jump | The domain constraint remains true and the rejected operation leaves no partial state. |
| Recovery | Stop the worker after commit and replay after restart | Effects are retried without duplicate records. |
| UAT | Operator reviews final record and history | Business owner signs off against acceptance statement. |

### Domain checks

- Merge duplicate lead suggestions.
- Reject invalid stage jump.
- Reject stale version.
- Verify reminders never duplicate on job retry.

### Evidence

This is a design proposal. Screens and records are illustrative. Product integration, load and user acceptance tests are pending implementation. The portfolio audit covers documentation and the portfolio website. The matrix above is a plan for product acceptance.
