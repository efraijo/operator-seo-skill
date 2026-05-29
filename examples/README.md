# Examples

Drop-in templates for getting started. Copy these into your project and edit.

| File | Purpose | Where to put it |
|---|---|---|
| [`.seo-config.example.json`](.seo-config.example.json) | Per-project config. Sets slug, domain, sitemap, silos. | Copy to your project root as `.seo-config.json` |
| [`strategy-state.example.json`](strategy-state.example.json) | Fully-populated 7-phase strategy state file (Phase 0 → Phase 7). Conforms to [strategy-state-schema.json](../references/strategy-state-schema.json). | Reference only — `/seo-strategy` generates yours |
| [`execution-log.example.json`](execution-log.example.json) | Sample deep-audit execution log: 14 tool invocations with durations, outputs, severities. | Reference only — `/deep-audit` generates yours |
| [`drift-report.example.md`](drift-report.example.md) | Sample drift report from `seo-drift` showing 1 critical + 2 warnings, with baseline citations per constitution Article 4. | Reference only — `seo-drift` generates yours |

All examples use the fictional `acme.com` so you can compare against your own runs without project-specific noise.

Contribute additional redacted examples via PR.
