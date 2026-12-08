# Architecture presentation

1. Introduce appointment desks, venues and resource-based businesses and the workflow issue. Two visitors see an open slot and try to book it at the same time.
2. Show the workflow: Find availability in venue time → Create expiring hold → Confirm against the active hold → Notify, reschedule or release.
3. Walk through [the component boundary](../docs/system-architecture.md) and [the data model](../docs/database-design.md).
4. Discuss the main trade-off. Fixed slots simplify configuration, while interval exclusion handles variable durations. Rescheduling holds the replacement before releasing the original.
5. Demonstrate a failure scenario: Guest confirms at hold expiry.
6. Close with the current status and [roadmap](../docs/roadmap.md).
