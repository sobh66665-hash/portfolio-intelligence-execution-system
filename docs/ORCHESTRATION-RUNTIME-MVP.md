# PIES Orchestration Runtime MVP — v0.1.2 hardening update

**Implementation:** `pies_runtime` on `feat/pies-orchestration-runtime-mvp`  
**Storage:** SQLite; no external database or service  
**Incremental service spend:** USD 0  
**Status:** Hardened local control-plane MVP; still not production-ready and not live-connected.

## Fixes in this revision
- Each queued task now persists its exact authorized paths and operation; the claim envelope returns these constraints to a future worker.
- Empty, malformed, absolute, backslash-based, non-canonical and traversal paths are rejected at enqueue time and rechecked by the read-only worker.
- Queue claims and schedule ticks acquire an immediate SQLite write transaction to serialize competing local workers.
- Failure transitions now reject expired leases, matching completion behavior.
- Completion/failure transitions use conditional updates and re-check lease ownership.
- Existing MVP databases receive additive schema migration for task-level authorization fields.
- Work-order registration and health output explicitly disclose that approval identity is not authenticated.
- The local worker refuses any task whose authorized operation is not `read`; it cannot silently label a read-only file audit as a test or branch-write operation.
- Enqueue and schedule APIs reject non-object payloads before persistence.

## Still intentionally unresolved
- `approved_by` and `approval_ref` remain operator-supplied assertions. No cryptographic or account-authenticated owner approval exists. The CLI must remain local and trusted; do not expose it as a network service.
- Worker identity is still a caller-supplied agent ID. There is no authenticated worker adapter or per-tool policy enforcement.
- SQLite triggers prevent ordinary application-level audit edits, not tampering by a host/database administrator.
- No persistent scheduler daemon, executor, webhook/API, external integration, secret, deployment, notification or paid service is enabled.

## Verification
Run `python -m pip install -e .`, `python -m pip install pytest`, then `python -m pytest -q`. GitHub Actions run `52802091274` on the rebased branch completed successfully: 27 tests passed, including concurrent-claim, expired-work-order, cross-project and symlink-escape checks.

## Remaining security gates
1. Integrate an authenticated owner identity and approval service using an explicitly approved identity provider/host.
2. Authenticate worker identities and enforce work-order constraints before every tool call.
3. Add a true multi-process contention test; current concurrency coverage uses multiple threads and separate SQLite connections.
4. Add authenticated identity and per-tool enforcement before any live worker can be considered; caller-supplied agent IDs are not authentication.
5. Only after those gates pass, run one isolated, zero-cost, non-production pilot.
