# Ui Ux Design · Learning Management System

## Primary surfaces

Learner dashboard lists enrolled course releases, progress and remaining completion criteria. An attempt review explains the result. Certificates expose a verification reference after eligibility.

![Learner dashboard design concept](../assets/wireframes/workflow.png)

| State | Required interaction |
| --- | --- |
| Empty | Explain what the operator must create or select first. |
| Loading | Keep headings and labels visible and indicate the pending operation. |
| Validation error | Preserve the draft and attach a message to the relevant field. |
| Conflict | Show the current state and an explicit reload or review action. |
| Completion | Show the durable reference and the next authorized action. |

Use compact tables on wide screens, labeled cards on narrow screens, visible focus and headings in a navigable order. Provide a search or filter where operators may have many records. Require confirmation for irreversible business actions with a preview of their effects.
