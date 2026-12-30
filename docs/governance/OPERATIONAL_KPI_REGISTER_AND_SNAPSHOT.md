# PIES Operational KPI Register and Snapshot

## Source register
`registry/operations/work_items.json` is the sole input to the current snapshot generator. Add only real, attributable work items that pass the PIES packet validator. Keep personal data and secrets out of the register; use role IDs and evidence links with appropriate access controls.

## Reporting
Run `python scripts/generate_ops_kpi_report.py`. The generator creates Markdown and JSON snapshots under `reports/generated/`. GitHub Actions uploads these as a workflow artifact for each successful validation run.

## Initial baseline
The register starts empty. Consequently all measures must display `NOT_MEASURED` until valid work records are added. This is intentional: no performance baseline, target, cost or productivity result is fabricated.

## Measures
On-time accepted delivery, first-pass acceptance, evidence completeness, handover acknowledgement latency, rework rate, average timebox variance, maximum blocker age, and cost per accepted deliverable. Role-specific commercial outcome KPIs remain project-local and require validated event/billing sources.
