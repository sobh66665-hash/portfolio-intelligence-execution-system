# PIES — Current Status (single source of truth)

> Other documents link here instead of repeating the connection state. Update **only this file** when the state changes.

**Last updated:** 2026-12-03

## Governance and autonomy
- Bounded-autonomy Profiles A–D and the owner-approved work-order model are documented and merged.
- Hub advisor skills remain read-only; execution-capable agents will be separate roles governed by PIES.
- Implementation plan: [AUTONOMY-IMPLEMENTATION-PLAN.md](docs/AUTONOMY-IMPLEMENTATION-PLAN.md).
- Runtime enforcement is not implemented yet.
- Repository-level governance automation is implemented on `feat/pies-automation-foundation` and awaits PR review/merge: change-triggered registry/policy validation plus a daily 10:00 Asia/Riyadh health check. This does not dispatch agents or provide a PIES runtime.

## Runtime
- No PIES runtime, scheduler, webhook, database, or executable agent orchestration exists.
- Ruflo is **not** installed or activated. It remains an evaluation candidate only.

## GitHub connection
- Manual, read-only inspection of repository metadata and default-branch trees through the connected GitHub account in an assistant workflow. Not a persistent PIES connection.
- No GitHub App, webhook, OAuth scope change, deploy key, PAT or new credential was created.
- No project repository other than PIES was modified.

## Lovable
- Brand Memory Hub is a browser-local prototype (`localStorage`), not a PIES source of truth. Read-only; no integration approved.

## Spending
- Ceiling: USD 200/month in total. Baseline of current costs: see `costs/cost_ledger.csv` (**to be filled by the owner**).

## Open decisions
See `decisions/`. Council roster question: hub `decisions/D-001-council-roster.md` (PENDING).
