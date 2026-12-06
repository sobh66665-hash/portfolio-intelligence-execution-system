# PIES — Current Status (single source of truth)

> Other documents link here instead of repeating the connection state. Update **only this file** when the state changes.

**Last updated:** 2026-12-06

## Governance and autonomy
- Bounded-autonomy Profiles A–D and the owner-approved work-order model are documented and merged.
- Hub advisor skills remain read-only; execution-capable agents will be separate roles governed by PIES.
- Implementation plan: [AUTONOMY-IMPLEMENTATION-PLAN.md](docs/AUTONOMY-IMPLEMENTATION-PLAN.md).
- Repository-level governance automation is merged to `main`: change-triggered registry/policy validation plus a daily 10:00 Asia/Riyadh health check.
- Orchestration Runtime MVP is implemented on `feat/pies-orchestration-runtime-mvp`: SQLite work-order/task queue, scoped scheduling, agent-bound leases, bounded retries, dead-letter handling and append-only audit events. It is not yet merged or connected to live agents.

## Runtime
- A local SQLite runtime MVP exists; no hosted runtime, authenticated approval service, persistent worker/daemon, webhook, or live agent executor is connected.
- Scheduler ticks enqueue due tasks only when invoked; no recurring host process is enabled.
- Ruflo is **not** installed or activated. It remains an evaluation candidate only.

## GitHub connection
- Manual, read-only inspection of repository metadata and default-branch trees through the connected GitHub account in an assistant workflow. Not a persistent PIES connection.
- No GitHub App, webhook, OAuth scope change, deploy key, PAT or new credential was created.
- Only the PIES repository was modified.

## Lovable
- Brand Memory Hub is a browser-local prototype (`localStorage`), not a PIES source of truth. Read-only; no integration approved.

## Spending
- Ceiling: USD 200/month in total. Baseline of current costs: see `costs/cost_ledger.csv` (**to be filled by the owner**).

## Open decisions
See `decisions/`. Council roster question: hub `decisions/D-001-council-roster.md` (PENDING).
