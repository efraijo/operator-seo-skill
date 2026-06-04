# Changelog

All notable changes to operator-seo-skill are recorded here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added — Blog pipeline merge (2026-05-29)
- **19 blog sub-skills** merged into existing category structure: `blog-orchestrator` (+ orchestrator), `blog-strategy`/`blog-calendar`/`blog-strategy-progress` (+ strategy), `blog-write`/`blog-rewrite`/`blog-outline`/`blog-brief` (+ content), `blog-audit`/`blog-analyze`/`blog-seo-check` (+ audits), `blog-schema`/`blog-chart`/`blog-geo` (+ technical), `blog-google`/`blog-factcheck`/`blog-cannibalization` (+ monitoring), `blog-repurpose` (+ reporting)
- **New `audio/` category** with `blog-audio` (Gemini Flash TTS or MiniMax via Replicate, ~$0.50 per audio typical)
- **`agents/` directory** at repo root — 5 leaf-agent personalities (researcher, writer, rewriter, SEO, reviewer) the blog-orchestrator spawns into
- **`references/blog/`** — 15 content-specific reference docs (quality-scoring, eeat-signals, geo-optimization, content-rules, schema-stack, platform-guides, distribution-playbook, internal-linking, visual-media, ai-crawler-guide, etc.)
- **`templates/blog/`** — 12 content templates (how-to, listicle, case-study, comparison, pillar-page, product-review, thought-leadership, roundup, tutorial, news-analysis, data-research, faq-knowledge)
- **10 blog pipeline scripts** added to `scripts/`: `blog_finalize.py` (publish gate), `blog_preflight.py`, `blog_validate.py`, `blog_source_verify.py`, `blog_vocab_analyze.py`, `blog_pipeline.py`, `analyze_blog.py` (100-point audit), `ai_detect.py` (AI-slop statistical detector), `seo_check.py`, `strategy_progress.py` — total ~8,200 LOC
- **`hooks/blog-hooks.json`** — blog publish event matchers (placeholder, Phase 2D)
- **`examples/project-configs/acme.json`** — sample blog project config (formerly celavii.json, sanitized)

### Changed — Unified constitution
- `references/constitution.md` extended from 14 articles to **26 articles in two parts**: Part 1 (SEO pipeline — drift, indexation, aggregation, backlink-gap) keeps original 14 articles; Part 2 (Content pipeline) adds 12 new articles covering specificity (Article 15, ≥7 entities per 100 words), sourced claims (16), distinctive POV (17), banned language hard fails (18), cross-model critic for content (19, references SEO Article 8), hard iteration cap of 3 (20), cannibalization for content (21, references SEO Article 11), PROJECT.md file registration (22), URL silo routing (23), auto-submit on publish (24), audio versioning discipline (25), locked published directory (26)
- README rewritten to describe unified pipeline (51 sub-skills, 11 categories, 2 orchestrators); "Compose into your system" section expanded with blog-specific borrowable pieces (cross-model factcheck, AI-slop detection, audio pipeline, leaf-agent personalities)
- ARCHITECTURE.md gained a new section on the content pipeline: blog-orchestrator's leaf-agent spawn pattern, 10-phase content flow, cross-pipeline handoff via filesystem + constitution
- `references/blog/constitution.md` removed (merged into root `references/constitution.md` as Part 2)

### Parameterized — Blog hardcoded paths
- All `~/agent-workspace` references → `${AGENT_WORKSPACE:-$HOME/.claude/workspace}`
- All `~/dev/workspace/skills/seo/` cross-references → `${SEO_SKILL_ROOT:-$HOME/.claude/skills/seo}/`
- Blog skill internal cross-refs (`skills/seo/seo-google/...`) updated to new categorized paths (`skills/monitoring/seo-google/...`)
- `examples/project-configs/` — only `acme.json` retained; original `celavii.json`, `intel-hub.json`, `max-kick.json` (project-specific) dropped

### Added — Initial packaging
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
