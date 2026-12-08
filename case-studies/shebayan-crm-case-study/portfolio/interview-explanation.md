# Interview walkthrough

Open with the user handoff: sales rep → sales manager. Explain the consequence of failure using this scenario: Reassignments and edits leave teams unable to explain why a deal changed stage.

Describe how the service and datastore protect the primary write. Validate stage transitions against pipeline configuration visible to the deal. Store actor, reason and version for each change. Reject a stale drag from an old browser tab and reload that deal. Lead conversion keeps the original acquisition attribution.

Explain the trade-off. An append-only transition timeline gives traceability alongside a materialized current stage for fast board filtering. Archive retired stages used by old records.

Close with the acceptance criteria and the evidence boundary. The manager can follow every deal stage, owner and closing reason from first inquiry. This is a design proposal. Screens and records are illustrative. Product integration, load and user acceptance tests are pending implementation.
