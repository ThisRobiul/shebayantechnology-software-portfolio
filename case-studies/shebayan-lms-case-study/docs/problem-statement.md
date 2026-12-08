# Problem Statement · Learning Management System

## Workflow constraint

A skipped lesson or repeated completion event can issue a certificate before the course requirements are met.

The key handoff is **instructor → learner → issuer**. The system must preserve enough context after each transition for the next operator to validate what happened.

## Where failure matters

Premature certificate, course version drift, exposed assessment answer, duplicate issue can affect authoritative records or operator trust. In a role play, ask users to perform a recovery scenario before approving the interaction design.

## Acceptance outcome

Learning admin can explain why a certificate was issued from its enrolled version and eligible attempts.
