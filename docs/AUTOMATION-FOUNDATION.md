# PIES Automation Foundation — v0.1

**Status:** Governance automation merged to `main`; runtime MVP and hardening changes remain on a separate review branch.  
**Runtime status:** Local SQLite control-plane only; it does not connect to agents or execute tools.  
**Incremental spend:** USD 0 by design.

## 1. Processes created

### A. Change-triggered validation
- Trigger: pushes to relevant branches and pull requests targeting `main`.
- Actions: validate repository registry, read-only access invariants, governance policy markers, architecture guardrails and secret-ignore rules.
- Result: GitHub Actions run with pass/fail output and job summary.
- Permissions: `contents: read` only.

### B. Daily governance health check
- Trigger: daily at 07:00 UTC (10:00 Asia/Riyadh), plus manual dispatch.
- Actions: repeat non-mutating checks and publish the result only to the workflow run summary.
- No email, chat message, issue creation, external notification, agent dispatch or repository write occurs.

## 2. Guardrails
- Existing repositories remain read-only in the PIES registry.
- No credentials, secrets, tokens or environment values are read.
- No production deployment, publishing, external communication or paid service is invoked.
- The workflow does not install or activate Ruflo.
- Failed checks report a visible failure; they do not change repository data or stop agents.
- The schedule is a health-check cadence, not a daily AI council brief.

## 3. Verification
The workflow runs `scripts/validate_registry.py` and `scripts/validate_automation.py`. It checks duplicate repository entries, read-only access flags, explicit runtime state, policy/architecture guardrails, `.env` ignore patterns and workflow scope.

## 4. Runtime MVP boundary
See [ORCHESTRATION-RUNTIME-MVP.md](ORCHESTRATION-RUNTIME-MVP.md). Runtime code is under review on its feature branch. It supports scoped queueing and schedule ticks only; no live executor or authenticated approval service exists.

## 5. Remaining gates
1. Authenticated owner approval and trusted execution host.
2. Authenticated isolated worker adapter with per-tool enforcement.
3. Persistent scheduler/worker process, monitoring and safe hold/resume controls.
4. Negative tests for concurrent claims, lease expiry, expired work orders, cross-project access and worker spoofing.
5. One non-production zero-cost pilot after the controls pass.

No live agent execution, new integration, OAuth scope, secret, permission expansion, production deployment, external communication or paid service is enabled.
