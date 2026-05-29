# Changelog

All notable changes to operator-seo-skill are recorded here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Root `README.md`, `INSTALL.md`, `ARCHITECTURE.md`, `LICENSE`, `.env.example`
- `examples/` directory with `.seo-config.example.json`, `strategy-state.example.json`, `execution-log.example.json`, `drift-report.example.md`
- `CONTRIBUTING.md` with sub-skill addition guide and PR checklist
- Phase 2D drift-baseline hook wired in `hooks/hooks.json` (auto-captures baseline on blog publish)
- Template-validation hook on Write to `templates/*.tsx`

### Changed
- Parameterized hardcoded paths in shell scripts: `~/.openclaw/.env` → `${SEO_ENV_FILE:-~/.config/seo-skill/.env}` across all `run-apify-*.sh` and `run-pagespeed.sh`
- Generalized config paths in `google_auth.py` docstrings to `~/.config/<slug>-seo/`
- Replaced project-specific brand language in `drift_report.py` with neutral wording
- Substituted fictional `acme.com` for brand-specific examples in `commands/*.md`, `references/*.md`, and SKILL.md files

### Preserved
- `templates/golden-example-*` and `TEST-PLAN.md` retain original production-run references with explanatory header notes — kept as authentic gold-standard artifacts

---

## [0.1.0] — Initial public release (planned)

First public release of the pack. Includes:

- 36 sub-skills covering audits, content, product SEO, drift monitoring, AI-search, and reporting
- Orchestrator routing 23 task types with mandatory tool-call minimums
- 14-article constitution + quality gates
- 7-phase strategy pipeline with state file
- Multi-tenant via `.seo-config.json` + slug-derived cache dirs
- 38 scripts: 9 Apify actors, 6 Google API integrations, 8 OSS CLI wrappers, 4 drift scripts, 11 utilities and data-processing scripts
- Next.js PDF templates: strategy-report, content-cluster, keyword-opportunities
- Vendored Google API helpers from [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) (MIT)
