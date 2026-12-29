# DynamoDB access patterns

The proposed initial model uses explicit partition keys and bounded Query operations. The table name is an installation input. All resource IDs use opaque generated identifiers and are checked against the authorized tenant.

| Entity | PK | SK | Operation |
| --- | --- | --- | --- |
| Tenant | TENANT#tenant_id | META | GetItem for active lifecycle |
| Membership | TENANT#tenant_id | MEMBER#subject | Strongly consistent GetItem for authorization |
| Resource | TENANT#tenant_id | RESOURCE#resource_id | GetItem, Query prefix, conditional writes |
| Job | TENANT#tenant_id | JOB#job_id | Conditional creation and state transitions |
| Idempotency | TENANT#tenant_id | IDEMPOTENCY#operation_id | Conditional acquisition and stored result |
| User directory | USER#subject | TENANT#tenant_id | Query tenants visible to the subject |
| Outbox | TENANT#tenant_id | EVENT#event_id | Atomic creation with a job |

The [first slice](../first-slice/README.md) authorizes with a consistent read of the user-directory record, because that keeps the function's own role inside `USER#` partitions. It does not implement the canonical `MEMBER#` record yet.

User-directory records are updated transactionally with canonical memberships. Discovery results must be reauthorized before use. No user-selectable global index query is exposed.

The outbox recovery index uses a bounded shard identifier and pending state as its partition key and an event creation time plus event ID as sort key. Shards are deterministic from event ID. Only the outbox publisher has index read permission. Publication can duplicate events after a crash, so the consumer commits its effect and idempotency result in a transaction.

Pagination carries the last evaluated key and validates the expected partition, sort-key prefix and index before the next query. A configurable page-size ceiling bounds work. Cursor integrity protection can be added with a managed signing key, but tenant validation remains mandatory.

Resource updates require an expected version and increment it atomically. Deletes check both membership and expected version. Return conflict on stale versions. Tenant suspension must be checked on every operation. Prevent deleting the final administrator with a transactional admin-count invariant.

TTL applies to selected ephemeral records. Application code checks expiration because TTL deletion is asynchronous. Keep idempotency records for the supported replay window. TTL is not a data-recovery strategy. Hot tenants may require multiple resource partitions and a revised pagination contract.
