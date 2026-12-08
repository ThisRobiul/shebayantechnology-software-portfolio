# Deployment · Learning Management System

## Proposed deployment


```mermaid
flowchart TD
    P["Browser or client"] --> E["Public edge and TLS"]
    E --> A["Enrollment and progress service runtime"]
    A --> D["Private data store"]
    A --> W["Restricted worker"]
    D --> S["Encrypted backup"]
```

Use local fixtures in development and a separate synthetic staging environment. In CI validate contracts and migrations, then build a versioned artifact and promote it after product checks. Containerize where appropriate to the runtime. Use a controlled migration window, rollback artifact and verified backup. Track the age of queued work, rejected commands and state conflicts for the primary workflow. Verify permission boundaries and record reconciliation before enabling full traffic.

**Environment boundary:** This reference design draws on a related public project. The related project does not verify this design’s complete scope.
