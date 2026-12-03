# GitHub Connector Access & Bounded Autonomy Policy

## Current state
See [STATUS.md](../STATUS.md). The current GitHub integration is manual and read-only through the connected assistant workflow; it is not a persistent PIES connector or runtime.

## Access model
- Default access is read-only for inventory, metadata, branch/tree inspection, and explicitly selected non-secret documentation.
- Profile B may use branch-scoped writes only after an owner-approved work order identifies the repository, task, allowed paths, permitted operations, environment, tests, rollback, cost cap, and expiry.
- Profile B writes must use task-specific branches or isolated sandboxes. Protected-branch merges are not implied.
- Profile C actions (production changes, deployments, external communication, publication, spend, secret/key access, permission changes, new integrations, destructive deletion) require separate explicit owner approval.
- Never read .env contents, tokens, private keys, passwords, or secret values under ordinary work orders.

## Allowed under an active Profile B work order
- Create or update files in the approved path allow-list.
- Create a task-specific branch.
- Run non-destructive tests and validators.
- Prepare a draft pull request and internal evidence report.
- Update approved internal PIES task and audit records.
- Run approved scheduled tasks and bounded retries when a scheduler exists.

## Prohibited without separate approval
- Merge into protected branches where not explicitly covered by a separate merge approval.
- Change repository visibility, settings, branch protection, permissions, or secrets.
- Run workflows that deploy, publish, message users, or spend money.
- Install Ruflo or create persistent credentials/integrations.
- Access another project's repositories or memory outside the work order.

## Activation path
1. Reconcile repository and agent registries against actual GitHub state.
2. Define minimum connector permissions and repository allow-list.
3. Implement work-order validation, branch/path restrictions, audit evidence, and denial tests.
4. Prove Profile B in a sandbox with zero incremental spend.
5. Add scheduler and recurring jobs with bounded retries and owner-controlled dispatch hold.
6. Expand only after security, cost, quality, and non-duplication acceptance tests pass.
