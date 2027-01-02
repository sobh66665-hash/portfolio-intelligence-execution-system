# PIES — Current Status (single source of truth)

> Update this file when repository evidence changes. Other documents should link here rather than duplicate runtime state.

**Last updated:** 2027-01-02

## Governance and autonomy
- Bounded-autonomy Profiles A–D and the owner-approved work-order model are documented and merged to `main`.
- Hub advisor skills remain read-only. Execution-capable workers must be separate roles with enforceable tool allow-lists.
- The repository registry is an inventory, not an installation manifest or grant of write access.
- The PIES governance workflow validates registry and automation policy; it does not dispatch project agents.
- The virtual reviewer is a deterministic, read-only policy/evidence report. It does not approve, merge, or provide independent human or semantic code review.

## Runtime
- `main` contains a local SQLite control-plane MVP in `pies_runtime/` with work orders, task queue, leases, idempotency, bounded retries, dead-letter handling, schedule ticks and append-only application-level audit events.
- Task-level authorized paths and operations are persisted and returned in claim envelopes. Invalid, non-canonical, empty and traversal paths are rejected.
- The local worker is deterministic and read-only. It has no LLM, network, GitHub-write, shell or arbitrary-tool capability.
- The CLI runs one local worker iteration; it is not a persistent daemon.
- Runtime tests are defined under `tests/` and CI runs `python -m pytest -q`. The latest verified main-branch runtime test run available at reconciliation is [GitHub Actions run 53172950954](https://github.com/sobh66665-hash/portfolio-intelligence-execution-system/actions/runs/53172950954).
- No authenticated owner approval service or authenticated worker identity exists. Approval fields and agent IDs are not proof of identity.
- No hosted runtime, persistent worker, webhook, live agent executor or per-tool enforcement is connected. The local runtime changes are merged to `main`; this does not establish live agent execution.
- Scheduler ticks enqueue only when explicitly invoked; a scheduled workflow that validates policy is not an agent scheduler.
- Ruflo is not installed or activated. It remains an evaluation candidate only.

## GitHub connection
- GitHub operations in this workspace are manually initiated through connected accounts; this is not a persistent PIES connection.
- No GitHub App, webhook, OAuth scope change, deploy key, PAT or new credential was created by this repository.
- Registry entries are read-only inventory records. They do not grant persistent write authorization or runtime access.

## Lovable
- Brand Memory Hub is a browser-local prototype (`localStorage`), not a PIES source of truth. It is read-only and has no approved integration.

## Spending
- Portfolio ceiling: USD 200/month in total, including existing costs.
- The baseline in `costs/cost_ledger.csv` remains incomplete. Do not infer or estimate amounts; owner verification is required.

## Open decisions
- See `decisions/`.
- Council roster decision D-001 is tracked in the Hub repository: `decisions/D-001-council-roster.md`.
- License is not declared in this repository.
- No write-capable automation work order is approved.
