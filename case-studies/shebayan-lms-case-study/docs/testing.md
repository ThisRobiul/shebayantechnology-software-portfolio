# Testing · Learning Management System

## Proposed acceptance matrix

| Layer | Scenario | Expected outcome |
| --- | --- | --- |
| Unit | Apply domain rule at valid, minimum and invalid values | Learning admin can explain why a certificate was issued from its enrolled version and eligible attempts. |
| Integration | Learner replays completion after reload | Denied. No protected state changes. |
| API | unique enrollment/module; attempt number unique per assessment; one active issuance per enrollment/version | Learner requests unenrolled assessment |
| UI | Navigate the primary flow at 390px with keyboard and visible feedback | Controls remain reachable and outcomes are announced. |
| E2E | Enroll in a published course → Complete modules and submit attempt → Evaluate eligibility against version → Issue a certificate or display remaining requirements | Prior completion and one eligibility decision |
| Concurrency | Reject a failed assessment | The domain constraint remains true and the rejected operation leaves no partial state. |
| Recovery | Stop the worker after commit and replay after restart | Effects are retried without duplicate records. |
| UAT | Operator reviews final record and history | Business owner signs off against acceptance statement. |

### Domain checks

- Replay lesson completion.
- Reject a failed assessment.
- Publish new course version mid-enrollment.
- Issue only one certificate on concurrent retries.

### Evidence

This reference design draws on a related public project. The related project does not verify this design’s complete scope. The portfolio audit covers documentation and the portfolio website. The matrix above is a plan for product acceptance.
