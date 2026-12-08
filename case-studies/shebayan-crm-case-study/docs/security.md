# Security · CRM Software

## Defensive design

- **Authentication:** Use a server-managed session or short-lived access token appropriate for the client and a revocable refresh mechanism.
- **Authorization:** Lead identity is keyed by normalized contact and team, with explicit merge review when ownership differs. Read/write filters apply to team and owner. Database versions protect simultaneous stage transitions.
- **Exposure:** Scope the API and screens to each role. Check this explicit denial scenario: Rep drags deal with stale version.
- **Sensitive data:** Limit payload fields and exports to operational need. Restrict backups, avoid raw payloads in logs and apply authorized retention.
- **Validation:** Validate input size, types, limits and enum values server-side. Use parameterized persistence and controlled rendering of rich text.
- **Transport and secrets:** Enforce HTTPS, use environment-managed secrets, restrict service identities, isolate the data tier and scope deployment access.
- **Audit:** Log business state transitions, changes to access policy and sensitive operations with a correlation ID and scoped actor reference.
- **Review reference:** [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) informs release acceptance. Domain-specific regulatory obligations require separate verification.
