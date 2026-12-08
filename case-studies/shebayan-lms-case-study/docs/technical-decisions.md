# Technical Decisions · Learning Management System

## Decision record

**Workflow:** Evaluate completion against a course version.

Authorize all content against enrollment and bind published rules to a version. Evaluate required lessons and passing assessment server-side. Enforce one certificate per eligible enrollment and version. The verification view exposes minimum identity data with consent policy.

**Trade-off:** Course versioning preserves issued outcomes when content changes. Deliberately migrate unfinished learners only with visible policy and audit history.

**Technology:** Relational progress and enrollment store, object media storage and background issuance.

**Revisit trigger:** Reconsider the design when acceptance shows that it cannot eligible learners receive one verifiable certificate for the right course version, or when measured throughput or regulatory requirements justify a different model.
