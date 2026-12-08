# CRM Software

**Concept / Architecture Study** · Shebayan technology

Reassignments and edits leave teams unable to explain why a deal changed stage. **Record every stage decision.**

[Portfolio hub](https://thisrobiul.github.io/shebayantechnology-software-portfolio/)

![CRM Software cover showing sales pipeline and deal history.](assets/cover.png)

## Product and scope

For sales teams managing shared leads and customer accounts. This is a design proposal. Screens and records are illustrative. Product integration, load and user acceptance tests are pending implementation.

লিড সংগ্রহ থেকে ডিল সম্পন্ন হওয়া পর্যন্ত দায়িত্ব ও স্টেজ পরিবর্তনের ইতিহাস কীভাবে রাখা যায়, তার নকশা।



## Engineering decisions

- **Architecture:** Sales workspace → Pipeline transition service → Deals and activity ledger. PostgreSQL, configurable pipelines and a worker for due reminders.
- **Consistency:** Lead identity is keyed by normalized contact and team, with explicit merge review when ownership differs. Read/write filters apply to team and owner. Database versions protect simultaneous stage transitions.
- **Trade-off:** An append-only transition timeline gives traceability alongside a materialized current stage for fast board filtering. Archive retired stages used by old records.

![Reference architecture for CRM Software](assets/diagrams/architecture.png)

## Follow the workflow

1. Capture and deduplicate lead.
2. Assign an owner and qualify.
3. Link quotation and log stage transitions.
4. Close with outcome or loss reason.

Intended outcome: The manager can follow every deal stage, owner and closing reason from first inquiry.

## Features and operating roles

- Lead capture and import
- Company contacts
- Pipeline
- Reminder scheduler
- Quotation and reporting

Sales rep works owned leads. Manager manages pipeline rules and team tasks. Admin handles imports and field permissions.

## Data, API and security

The core model covers `deal` and related records. The reference write route is `POST /v1/deals` with a scoped sales rep. Validate stage transitions against pipeline configuration visible to the deal. Store actor, reason and version for each change. Reject a stale drag from an old browser tab and reload that deal. Lead conversion keeps the original acquisition attribution.

## UI, test strategy and deployment

[Workflow preview](docs/ui-ux-design.md) · [Proposed acceptance matrix](docs/testing.md) · [Deployment boundary](docs/deployment.md)

## Roadmap and limitations

This is a design proposal. Screens and records are illustrative. Product integration, load and user acceptance tests are pending implementation. Review prerequisites and next scope in the [roadmap](docs/roadmap.md).

## Technical documentation

[Overview](docs/overview.md) · [Problem Statement](docs/problem-statement.md) · [Requirements](docs/requirements.md) · [System Architecture](docs/system-architecture.md) · [Database Design](docs/database-design.md) · [Api Design](docs/api-design.md) · [Ui Ux Design](docs/ui-ux-design.md) · [User Roles](docs/user-roles.md) · [Workflows](docs/workflows.md) · [Security](docs/security.md) · [Testing](docs/testing.md) · [Deployment](docs/deployment.md) · [Technical Decisions](docs/technical-decisions.md) · [Roadmap](docs/roadmap.md) · [Limitations](docs/limitations.md)

## Portfolio and examples

[Examples](examples/sample-workflow.md) · [Reference OpenAPI](examples/openapi.json) · [Interview walkthrough](portfolio/interview-explanation.md) · [Architecture presentation](portfolio/project-presentation.md) · [LinkedIn post](portfolio/linkedin-post.md)

[Shebayan technology](https://shebayantechnology.com/) · [Robiul Islam](https://github.com/ThisRobiul)
