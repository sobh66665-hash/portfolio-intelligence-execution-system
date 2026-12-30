# PIES — Current Status (single source of truth)

> Other documents link here instead of repeating the connection state. Update **only this file** when the state changes.

**Last updated:** 2026-12-30

## Governance and autonomy
- Bounded-autonomy Profiles A–D and the owner-approved work-order model are documented and merged.
- Hub advisor skills remain read-only; execution-capable agents will be separate roles governed by PIES.
- Implementation plan: [AUTONOMY-IMPLEMENTATION-PLAN.md](docs/AUTONOMY-IMPLEMENTATION-PLAN.md).
- Repository-level governance automation is merged to `main`: change-triggered registry/policy validation plus a daily 10:00 Asia/Riyadh health check. It does not dispatch agents.
- Runtime MVP hardening is proposed in Draft PR #6; PR remains unmerged and no runtime code is merged to `main`.

## Runtime
- Local SQLite control-plane MVP supports bounded work orders, queued tasks, idempotency, agent-bound leases, bounded retries, dead-letter handling, schedule ticks and append-only application-level audit events.
- Task-level authorized paths and operation are persisted and returned in the claim envelope; malformed, non-canonical, empty and traversal paths are rejected. The local worker refuses non-read operations and queue/schedule APIs require object payloads.
- Latest rebased runtime CI run `52802556334` passed all 30 tests; governance CI run `52802276363` passed the registry and automation checks. These results apply to the Draft PR branch, not to `main`.
- No authenticated owner approval service or authenticated worker identity exists. Approval fields and agent IDs are not proof of identity.
- No hosted runtime, persistent worker/daemon, webhook, live agent executor or per-tool enforcement is connected. Scheduler ticks enqueue only when explicitly invoked.
- Ruflo is **not** installed or activated. It remains an evaluation candidate only.

## GitHub connection
- GitHub operations in this workspace are manually initiated through the connected account; this is not a persistent PIES connection.
- No GitHub App, webhook, OAuth scope change, deploy key, PAT or new credential was created.
- Repository registry entries remain read-only by default; no persistent write authorization or runtime connection is granted by this inventory.

## Lovable
- Brand Memory Hub is a browser-local prototype (`localStorage`), not a PIES source of truth. Read-only; no integration approved.

## Spending
- Ceiling: USD 200/month in total. Baseline of current costs: see `costs/cost_ledger.csv` (**to be filled by the owner**).

## Open decisions
See `decisions/`. Council roster question: hub `decisions/D-001-council-roster.md` (PENDING).
