# PIES — Current Status (single source of truth)

> Update this file when repository evidence changes. Other documents should link here rather than duplicate runtime state.

**Last updated:** 2027-01-02 (Hub worker verification)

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
- Runtime tests are defined under `tests/` and CI runs `python -m pytest -q`. The latest verified main-branch runtime test run available at reconciliation is [GitHub Actions run 53293031287](https://github.com/sobh66665-hash/portfolio-intelligence-execution-system/actions/runs/53293031287).
- No authenticated owner approval service or authenticated worker identity exists. Approval fields and agent IDs are not proof of identity.
- A separate hosted queue worker is now active in the Hub repository (`sobh66665-hash/i-skills-agents-hub-`), not in this PIES repository. It runs through GitHub Actions on a 15-minute schedule and, after PR #26, on `queue/state.json` enqueue pushes; the existing `PIES_SCHEDULER_ENABLED=true` gate remains.
- The Hub worker's allow-list is still only the built-in `hub_validation` task. On 2027-01-02, two owner-requested, zero-cost work orders completed and were independently checked by the Outcome Controller: [run 53302100457](https://github.com/sobh66665-hash/i-skills-agents-hub-/actions/runs/53302100457) and [run 53302670314](https://github.com/sobh66665-hash/i-skills-agents-hub-/actions/runs/53302670314). Both recorded `scripts/sync.py --check` = `OK: skills are in sync` and `scripts/validate.py` = `OK: 13 skills validated, eval cases validated`; each had a USD 0 spend ceiling. Queue-state persistence is confined to the Hub repository.
- This proves a bounded hosted Hub validation worker and verifier, not a general PIES project-agent runtime. The PIES SQLite worker in this repository remains local and deterministic; no persistent PIES daemon, project-specific live agent executor, external LLM/API execution, cross-repository project write access or per-tool enforcement is connected.
- No live professional execution by the 21 San3a specialist roles is evidenced by the Hub validation runs.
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
- No project-repository write, paid API, external-service or general project-agent work order is approved. The two approved `hub_validation` work orders above are limited to read-only Hub validation plus persistence of the Hub queue's own state.
