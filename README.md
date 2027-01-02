# PIES — Portfolio Intelligence & Execution System

PIES is the central, human-governed coordination layer for the project portfolio. It organizes projects, repositories, agents, decisions, approvals, risks, costs, and learning without merging project codebases.

## Start here
- [Technical Architecture v1.0](docs/architecture/TECHNICAL_ARCHITECTURE_v1.0.md)
- [Governance & Operating Rules](docs/GOVERNANCE.md)
- [Brand Memory module](docs/brand-memory/README.md)
- [Repository Registry](registry/repositories.json)
- [Agent & Council Registry](registry/AGENTS.md)
- [Council Coordination Protocol](council/COORDINATION.md)
- [GitHub Read-only Integration Register](integrations/GITHUB_READ_ONLY.md)

## Connected source repositories
- [AI Skills & Agents Hub](https://github.com/sobh66665-hash/i-skills-agents-hub-) — canonical advisory skills and council policies.
- [Loqta Shared Search Engine](https://github.com/sobh66665-hash/loqta-restaurant-growth-agent) — restaurant and fashion modules with sector-isolated inputs.
- [Khdm Growth Agent](https://github.com/sobh66665-hash/khdm-linkedin-growth-agent) — investor dealflow, LinkedIn growth, course marketing, and shared draft-only content skills.
- Original Khdm investor/course and Loqta fashion repositories remain preserved as reference/rollback copies.
- [CFO Insight Website](https://github.com/sobh66665-hash/cfo-insight-website)
- [Ruflo reference repository](https://github.com/sobh66665-hash/ruflo) — evaluation candidate only.

The complete initial inventory is maintained in `registry/repositories.json`.

## Operating mode
- Human owner retains final decision authority.
- Existing project repositories are read-only by default.
- Reuse existing agents; do not duplicate council roles.
- Project memory is isolated by default.
- No secret reads, external messages, publishing, deployments, purchases, or production changes without separate explicit approval.
- Total portfolio spending ceiling: USD 200/month, inclusive of existing costs.

## Important integration status
See [STATUS.md](STATUS.md) — the single source of truth for runtime, GitHub connection, spending and open decisions.


## Development checks

Install the development extra and run the same test command used by CI: `python -m pip install -e '.[dev]' && python -m pytest -q`. The runtime suite uses pytest; use pytest rather than `python -m unittest discover -s tests` because pytest-style tests are not unittest test cases.

## Email campaign governance
- [Email Campaign Governance](docs/governance/EMAIL_CAMPAIGN_GOVERNANCE.md) — portfolio-wide project boundaries, approval lifecycle, security gates and campaign KPIs. PIES itself is restricted to internal digests and governance alerts.
