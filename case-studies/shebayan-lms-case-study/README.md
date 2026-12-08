# Learning Management System

**Concept / Architecture Study** · Shebayan technology

A skipped lesson or repeated completion event can issue a certificate before the course requirements are met. **Evaluate completion against a course version.**

[Portfolio hub](https://thisrobiul.github.io/shebayantechnology-software-portfolio/)

![Learning Management System cover showing learner dashboard and certificate view.](assets/cover.png)

## Product and scope

For training providers, instructors and enrolled learners. This reference design draws on a related public project. The related project does not verify this design’s complete scope.

কোর্সে ভর্তি, পাঠ ও মূল্যায়ন সম্পন্ন করা এবং নিয়ম মেনে সার্টিফিকেট দেওয়ার নকশা।

Public reference project: [Tuki learning PWA reference](https://github.com/ThisRobiul/tuki-learns).

## Engineering decisions

- **Architecture:** Learner workspace → Enrollment and progress service → Course and attempt store. Relational progress and enrollment store, object media storage and background issuance.
- **Consistency:** Reject content and completion writes for a missing enrollment. Persist the course version and assessment grade at assessment closure. Process certificate issuance with a unique enrollment/version key and an auditable revocation decision.
- **Trade-off:** Course versioning preserves issued outcomes when content changes. Deliberately migrate unfinished learners only with visible policy and audit history.

![Reference architecture for Learning Management System](assets/diagrams/architecture.png)

## Follow the workflow

1. Enroll in a published course.
2. Complete modules and submit attempt.
3. Evaluate eligibility against version.
4. Issue a certificate or display remaining requirements.

Intended outcome: Learning admin can explain why a certificate was issued from its enrolled version and eligible attempts.

## Features and operating roles

- Course builder and publication
- Enrollment
- Content delivery
- Assignments and exams
- Progress
- Certificate verification

Instructor manages draft modules. Reviewer publishes courses. Learner views enrolled content and attempts. Training admin handles enrollments and revocation policy.

## Data, API and security

The core model covers `enrollment` and related records. The reference write route is `POST /v1/module-completions` with a scoped learner. Authorize all content against enrollment and bind published rules to a version. Evaluate required lessons and passing assessment server-side. Enforce one certificate per eligible enrollment and version. The verification view exposes minimum identity data with consent policy.

## UI, test strategy and deployment

[Workflow preview](docs/ui-ux-design.md) · [Proposed acceptance matrix](docs/testing.md) · [Deployment boundary](docs/deployment.md)

## Roadmap and limitations

This reference design draws on a related public project. The related project does not verify this design’s complete scope. Review prerequisites and next scope in the [roadmap](docs/roadmap.md).

## Technical documentation

[Overview](docs/overview.md) · [Problem Statement](docs/problem-statement.md) · [Requirements](docs/requirements.md) · [System Architecture](docs/system-architecture.md) · [Database Design](docs/database-design.md) · [Api Design](docs/api-design.md) · [Ui Ux Design](docs/ui-ux-design.md) · [User Roles](docs/user-roles.md) · [Workflows](docs/workflows.md) · [Security](docs/security.md) · [Testing](docs/testing.md) · [Deployment](docs/deployment.md) · [Technical Decisions](docs/technical-decisions.md) · [Roadmap](docs/roadmap.md) · [Limitations](docs/limitations.md)

## Portfolio and examples

[Examples](examples/sample-workflow.md) · [Reference OpenAPI](examples/openapi.json) · [Interview walkthrough](portfolio/interview-explanation.md) · [Architecture presentation](portfolio/project-presentation.md) · [LinkedIn post](portfolio/linkedin-post.md)

[Shebayan technology](https://shebayantechnology.com/) · [Robiul Islam](https://github.com/ThisRobiul)
