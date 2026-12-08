# Api Design · CRM Software

## Proposed API contract

| Method | Path | Purpose | Authorization |
| --- | --- | --- | --- |
| POST | `/v1/deals` | Submit the primary domain operation | Scoped sales rep role |
| GET | `/v1/deals/{id}` | Read one domain result | Record ownership or assigned access |
| GET | `/v1/deals?cursor={cursor}` | List accessible records | Scoped collection access |

Send JSON and an application-scoped `Idempotency-Key` on retryable POST requests. Validate `next_stage`, `version`, `note` and expected state under the authorized scope. Persist the operation key and result within the business transaction where applicable. For collection routes, use an opaque cursor over a stable ordering key and return at most 50 rows by default. Apply limits per principal and tenant. Return 429 with a retry delay when throttled.

| HTTP status | Meaning |
| --- | --- |
| 201 | New record committed |
| 200 | Authorized read or replay of the same completed request |
| 401 | No valid session |
| 403 | Principal lacks operation permission |
| 404 | Record unavailable within the caller’s scope |
| 409 | State conflict or reused key with different input |
| 422 | Syntactically valid JSON with a rejected domain value |

### Synthetic request

```json
{
  "next_stage": "qualified",
  "version": 3,
  "note": "Intro booked"
}
```

### Synthetic response

```json
{
  "id": "synthetic-101",
  "state": "QUALIFIED",
  "version": 1
}
```
