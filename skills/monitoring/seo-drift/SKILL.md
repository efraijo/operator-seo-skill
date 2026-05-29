---
name: seo-drift
description: SQLite-backed SEO drift monitor. Captures per-URL baselines (HTML, schema, CWV, content hash) and detects 17 categories of post-publish drift across 3 severity tiers. Reuses Google CrUX field data via `seo-google` Phase 1 stack. Sibling to `social-drift` (mirrors mode/rule pattern). Phase 2A of seo-strategy/v2.
---

# /seo drift {baseline,compare,report,history,monitor}

> **Purpose**: Catch silent post-publish regressions — H1 deletion, canonical flips, noindex injection, schema removal, CWV degradation, content hash changes, status-code regressions.
> **Storage**: `~/.config/acme-seo/drift/baselines.db` (SQLite, mode 600).
> **Constitution**: Reads `skills/references/constitution.md` Articles 1, 4, 6, 14 before every gate.

---

## Why This Exists

Phase 1 indexation diagnosis (23%, 3 of 13) confirmed: pages get edited silently after publish — Vercel deploys, dependency upgrades, MDX template changes — and we only notice when GSC traffic dies. Drift detection makes those edits surface immediately, with severity-coded remediation.

Drift detection runs against **live HTTP only** — the only honest signal for what Google sees.

### URL discovery: use the live sitemap

The runtime URL source for drift is **`https://acme.com/blog/sitemap.xml`** (or per-property equivalent). Always authoritative for "what's actually deployed", always available without any local checkout, and naturally excludes drafts the dev team hasn't synced yet.

Do NOT use:
- Local clones of any blog-source repo — may not exist on every machine, may be stale, introduces a portability dependency the skill should not have.
- Workspace `content/blog/published/` MDX as a URL source — that's our internal authoring gate, not a deployment record. It can include articles that are awaiting dev-team sync; baselining those URLs hits 404s and pollutes the DB.

Workspace `published/` MDX *is* useful for one thing only: cross-referencing "we published X from our side" against "X appears in the live sitemap". The lag between those two states is a **deploy-pipeline signal**, surfaced by `blog_finalize.py` (Phase 1, see B6) — not by drift detection.

Pattern: claude-seo upstream (MIT) → namespace-patched to `acme-seo`. Mirrors `skills/social-drift/` mode design.

---

## Modes

| Mode | CLI | When |
|------|-----|------|
| `baseline` | `python scripts/drift_baseline.py <url> [--skip-cwv]` | Capture fresh snapshot (HTML, schema, CWV, hashes). Auto-runs on `blog_finalize.py --publish` (Phase 1). |
| `compare` | `python scripts/drift_compare.py <url> [--baseline-id N] [--skip-cwv]` | Run 17-rule comparator. Outputs JSON with severity-tagged findings. Exits non-zero if any HIGH triggered. |
| `report` | `python scripts/drift_report.py <url> [--out report.html]` | HTML report with severity-coded cards. For human review or client delivery. |
| `history` | `python scripts/drift_history.py <url>` | Timeline of all baselines + drift events for one URL. |
| `monitor` | `for u in $(cat urls.txt); do python scripts/drift_compare.py "$u"; done` | Daily cron pattern (no daemon — drift is poll-based). |

---

## 17-Rule Schema (3 severities)

Full rule spec: [`references/comparison-rules.md`](references/comparison-rules.md). Summary:

### CRITICAL (block — Articles 1, 4 of constitution)

1. Schema removed (JSON-LD types disappeared)
2. Canonical URL changed (or removed)
3. H1 removed entirely
4. `noindex` directive added (robots meta or X-Robots-Tag)
5. Title tag removed
6. Status code regression (200 → 4xx/5xx)
7. `nofollow` added to canonical
8. Robots.txt block detected for the URL

### WARNING (review — 14d window)

9. Title text changed
10. Meta description changed
11. CWV regression (LCP/CLS/INP exceed thresholds)
12. Open Graph tags removed
13. Schema modified (type kept, fields changed)
14. Internal link count dropped >25%

### INFO (track — no block)

15. New schema added
16. H2 structure changed (added/removed/reordered)
17. Content hash changed (body text rewrite)

---

## Cross-Skill Wiring

| Trigger | What runs |
|---------|-----------|
| `blog_finalize.py --publish` | Auto-call `drift_baseline.py` on the new canonical URL (Phase 1 §1.3.5) |
| Daily cron (Phase 2D hooks) | Walk all 18 published canonicals; run `drift_compare.py` each |
| `seo-orchestrator` routes "monitor drift" / "what changed" | Delegate here |
| HIGH severity finding | `seo-orchestrator` blocks routine work; emits remediation list per Article 4 (every alert cites baseline ID + timestamp) |

---

## Storage Schema

SQLite at `~/.config/acme-seo/drift/baselines.db`:

- `baselines(id, url, captured_at, html_hash, content_hash, status_code, headers_json, h1, title, meta_description, canonical, robots_meta, schema_json, cwv_lcp, cwv_cls, cwv_inp, internal_link_count, og_json)`
- `drift_events(id, url, baseline_id, observed_at, severity, rule_id, rule_name, baseline_value, current_value, evidence_json)`

Indices on `url`, `captured_at`, `severity`. URL normalization (strip UTMs, force https, drop trailing slash) handled in `drift_baseline.py`.

---

## Constitutional Guardrails

- **Article 1 (Critic reads intake first)**: every drift report cites the article frontmatter (URL, H1, silo, publish date) before listing findings.
- **Article 4 (Evidence rules)**: every drift event includes `baseline_id` + `captured_at` + `observed_at` + `rule_id`. No bare alerts.
- **Article 6 (PROJECT.md registration)**: HTML reports saved at `projects/acme/research/seo/drift/{slug}-{date}.html` are registered in `PROJECT.md` File Index in the same turn.
- **Article 14 (Canonical only)**: baselines capture canonical URLs only — UTM variants, pagination, sort variants are skipped.

---

## Acceptance (Phase 2A.7)

Manual H1 deletion in a dev MDX → run `drift_compare.py` → expect Rule 3 (CRITICAL) triggered with baseline H1 cited.

---

## Reference Files

- [`references/comparison-rules.md`](references/comparison-rules.md) — Full 17-rule spec, vendored from claude-seo MIT
- `../references/constitution.md` — 14 SEO constitutional articles
- `../seo-google/references/pagespeed-crux-api.md` — CWV data source

---

## Vendored From

`claude-seo` ([MIT](https://github.com/AgriciDaniel/claude-seo)) — 4 scripts (`drift_baseline.py`, `drift_compare.py`, `drift_report.py`, `drift_history.py`) + `comparison-rules.md`. Namespace-patched: `~/.cache/claude-seo/` → `~/.config/acme-seo/`. See `skills/seo/.claude-plugin/NOTICE`.
