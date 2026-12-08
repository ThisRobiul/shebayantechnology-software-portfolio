# Interview walkthrough

Open with the user handoff: instructor → learner → issuer. Explain the consequence of failure using this scenario: A skipped lesson or repeated completion event can issue a certificate before the course requirements are met.

Describe how the service and datastore protect the primary write. Authorize all content against enrollment and bind published rules to a version. Evaluate required lessons and passing assessment server-side. Enforce one certificate per eligible enrollment and version. The verification view exposes minimum identity data with consent policy.

Explain the trade-off. Course versioning preserves issued outcomes when content changes. Deliberately migrate unfinished learners only with visible policy and audit history.

Close with the acceptance criteria and the evidence boundary. Learning admin can explain why a certificate was issued from its enrolled version and eligible attempts. This reference design draws on a related public project. The related project does not verify this design’s complete scope.
