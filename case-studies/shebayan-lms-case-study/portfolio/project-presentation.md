# Architecture presentation

1. Introduce training providers, instructors and enrolled learners and the workflow issue. A skipped lesson or repeated completion event can issue a certificate before the course requirements are met.
2. Show the workflow: Enroll in a published course → Complete modules and submit attempt → Evaluate eligibility against version → Issue a certificate or display remaining requirements.
3. Walk through [the component boundary](../docs/system-architecture.md) and [the data model](../docs/database-design.md).
4. Discuss the main trade-off. Course versioning preserves issued outcomes when content changes. Deliberately migrate unfinished learners only with visible policy and audit history.
5. Demonstrate a failure scenario: Learner replays completion after reload.
6. Close with the current status and [roadmap](../docs/roadmap.md).
