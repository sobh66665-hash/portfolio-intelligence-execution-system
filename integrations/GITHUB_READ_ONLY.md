# GitHub Read-Only Integration Register

## Current state
- GitHub connector is accessible in the current assistant workflow.
- PIES central repository and listed project repositories were discoverable.
- Repository metadata and default-branch trees were inspected read-only.
- No GitHub App installation, webhook, OAuth scope change, deploy key, PAT, or new credential was created.
- No project repository other than PIES was modified.

## Registered repositories
See `registry/repositories.json` for the initial inventory and per-repository access flags.

## Allowed at this stage
- Read repository metadata, default branch, directory trees, and explicitly selected non-secret documentation.
- Produce inventory, risk summaries, and proposed work plans.
- Keep each project's findings scoped to that project.

## Prohibited at this stage
- Reading .env contents, secrets, tokens, private keys, or credentials.
- Writing to connected project repositories.
- Creating branches or pull requests, merging, running Actions, changing settings, or altering permissions.
- Installing Ruflo or running agent workflows.
- Persistent synchronization, webhooks, background jobs, or paid hosting.

## Activation path
1. Review and reconcile the repository and agent registries.
2. Define the minimum read-only GitHub App permissions and repository allow-list.
3. Review data retention, logs, and project-memory isolation.
4. Approve a sandbox proof of concept for the connector and orchestration adapter.
5. Only then consider scheduled sync or controlled write capabilities.
