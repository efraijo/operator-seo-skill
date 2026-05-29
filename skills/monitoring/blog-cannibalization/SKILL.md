---
name: blog-cannibalization
description: Embedding-based cannibalization detector for blog corpora. Builds a focal extract per MDX (title + description + h1 + h2 list + first 1500 words), embeds via Gemini `gemini-embedding-2-preview` at 768 dim with `SEMANTIC_SIMILARITY` task type, computes pairwise cosine, severity-tags via thresholds (default ≥0.85 HIGH, 0.75-0.85 MEDIUM, <0.75 clean), and recommends MERGE / DIFFERENTIATE / CANONICAL / NO ACTION. Universal — reads project config from `.seo-config.json` at the project root. Reuses `GEMINI_API_KEY`, $0 net new spend.
user-invokable: true
argument-hint: "[file] [--audit] [--thresholds high=X,medium=Y]"
---

# Blog Cannibalization

Phase 2C of seo-strategy/v2. Detects when two blog posts target the same search intent (semantic overlap), as opposed to the keyword-overlap approach in upstream `claude-blog/skills/blog-cannibalization/SKILL.md`. Embedding cosine catches conceptual cannibalization that keyword n-gram extraction misses (e.g., "best CRM software" vs "top customer-relationship platforms").

> **Constitution**: Reads `skills/blogger/references/constitution.md` Article 7 (cosine ≥0.85 = cannibalization) before every gate. Article 8 (PROJECT.md registration) — every report saved is registered.

---

## Why This Exists

Phase 2A surfaced that Acme is publishing fast (4 articles in workspace `published/` not yet deployed; 18 deployed; 23 in `drafts/`). At that velocity, semantic overlap accumulates silently. Examples to expect:

- `best-influencer-marketing-tools` vs `content-creator-analytics-tools` (overlapping intent)
- Multiple "guide to X" posts targeting the same query
- Workspace drafts duplicating already-published posts

The keyword-extraction approach in upstream misses semantic overlap that the embedding approach catches. The Ad Firm's own embedding study reportedly found ~312 cannibalization clusters that pure keyword methods missed.

---

## Universal — multi-project ready

These skills run for multiple companies. Project-specific config lives in `.seo-config.json` at each project root:

```json
{
  "slug": "acme",
  "domain": "acme.com",
  "sitemap": "https://acme.com/blog/sitemap.xml",
  "content_dir": "content/blog",
  "voice_path": ".styles/acme/voice.json",
  "silos": ["ai-workflows", "creator-analytics", "industry", "network-intelligence"],
  "cache_dir": null,
  "tier_1_first_party": ["acme.com"]
}
```

The detector reads this via `scripts/project_config.py` (universal loader). Discovery order:
1. CLI `--project-root <path>`
2. Env `$SEO_PROJECT_ROOT`
3. Walk up from cwd looking for `.seo-config.json`

Cache defaults to `~/.config/<slug>-seo/cannibalization/` so multi-tenant machines stay isolated.

---

## Modes

| Mode | CLI | When |
|------|-----|------|
| `audit` (default) | `python scripts/cannibalization_detector.py --audit` | Full pairwise corpus matrix; outputs every pair above MEDIUM. |
| `check` | `python scripts/cannibalization_detector.py --check path/to/draft.mdx` | One MDX vs entire corpus — used by `blog_preflight.py` gate. |
| `recompute` | `--recompute` | Force re-embed all (ignore cache). |
| `thresholds` | `--thresholds high=0.85,medium=0.75` | Override severity cutoffs (defaults match Constitution Article 7). |

Exit codes:
- 0 PASS (no findings above MEDIUM)
- 1 WARN (MEDIUM findings present)
- 2 FAIL (any HIGH finding) — `blog_preflight.py` blocks publish

---

## Embedding Architecture

Python port of the canonical Acme pattern at
`social_listener/supabase/functions/_shared/embedding-provider.ts`.

| Element | Value | Source |
|---------|-------|--------|
| Model | `gemini-embedding-2-preview` | line 196 of upstream |
| Dim | 768 (MRL truncation) | line 189 |
| Task type | `SEMANTIC_SIMILARITY` | line 39 — correct for direct doc-doc comparison |
| Batch endpoint | `<base>/<model>:batchEmbedContents` | line 286 |
| Auth header | `x-goog-api-key: $GEMINI_API_KEY` | line 228 |
| Max batch | 100 per call | line 289 |
| Retry | exponential backoff, 3 retries | line 209 |
| Pricing | $0.20 / 1M input tokens (50% batch discount) | line 161 |

L2 normalization is built into Gemini Embedding 2 output, so cosine similarity reduces to dot product.

### Token budget (focal extract)

Gemini Embedding 2 caps at 2048 input tokens (~1500 words). Most blog posts exceed that. Solution: embed a **focal extract**, not the full body:

```
Title: <frontmatter title>
Description: <frontmatter description>
H1: <body H1>
Sections: <H2 list, first 15>
<first ~1400 words of cleaned body>
```

This captures search intent (what cannibalization actually cares about) and stays under the limit. Drafts under 500 words are skipped (insufficient signal).

---

## Severity Thresholds & Recommendations

| Cosine | Severity | Recommendation | Action urgency |
|--------|----------|----------------|----------------|
| ≥ 0.85 | **HIGH** | `MERGE_OR_CANONICAL` | This week. Either merge the two posts into one comprehensive piece (301 the weaker URL) or set `rel="canonical"` from the weaker → authoritative. |
| 0.75 – 0.85 | **MEDIUM** | `DIFFERENTIATE` | This month. Shift the weaker post's primary keyword to a related long-tail; update title, H1, meta; cross-link the two. |
| < 0.75 | clean | `NO_ACTION` | Monitor only. |

Recommendations adapted from upstream `claude-blog/skills/blog-cannibalization/SKILL.md` (MERGE / DIFFERENTIATE / CANONICAL / NO ACTION). When MERGE vs CANONICAL is ambiguous, the human reviewer chooses based on which post is the stronger surface (more comprehensive, better backlinks, higher GSC impressions).

Thresholds match `blogger/references/constitution.md` Article 7. Override per-run via `--thresholds`; document the rationale if changing.

---

## Cache Strategy

Embeddings are cached at `<cache_dir>/cannibalization/embeddings.json`, keyed by SHA-256 of the focal extract (truncated to 16 hex). Re-embed only when the focal extract changes. 41 posts × 768 floats ≈ 125 KB — trivially small.

To force a fresh pass: `--recompute`.

---

## Pipeline Wiring

| Trigger | What runs |
|---------|-----------|
| `blog_preflight.py` | After structural + factcheck gates pass, calls detector with `--check <mdx>`. Exit 2 (HIGH severity) blocks publish. |
| `/blog cannibalization` command | Direct invocation via blog-orchestrator routing |
| Phase 2D hooks (`blogger/hooks/hooks.json`) | PostToolUse on intermediate MDX writes → run cannibalization check (planned 2D) |

---

## Output Schema

```json
{
  "mode": "audit | check",
  "project": "<slug>",
  "corpus_size": 41,
  "skipped": ["paths under 500 words"],
  "thresholds": {"high": 0.85, "medium": 0.75},
  "summary": {"high": 0, "medium": 2, "total_findings": 2},
  "findings": [
    {
      "post_a": "best-influencer-marketing-tools",
      "post_b": "content-creator-analytics-tools",
      "silo_a": "ai-workflows",
      "silo_b": "creator-analytics",
      "title_a": "...",
      "title_b": "...",
      "cosine": 0.8731,
      "severity": "HIGH",
      "recommendation": "MERGE_OR_CANONICAL",
      "path_a": "...",
      "path_b": "..."
    }
  ]
}
```

---

## Acceptance (2C.8)

Initial audit on Acme corpus (41 posts) MUST detect overlap between `best-influencer-marketing-tools` and `content-creator-analytics-tools` at MEDIUM or HIGH. (Both are workspace-only as of 2026-04-29 per Phase 2A B6 — that's fine; cannibalization runs on workspace MDX, not live URLs.)

---

## Reference Files

- `../references/constitution.md` — Article 7 (cosine ≥0.85), Article 8 (PROJECT.md registration)
- `~/dev/code/acme/social_listener/supabase/functions/_shared/embedding-provider.ts` — canonical TypeScript reference
- `~/dev/code/acme/social_listener/Implementation/features/embeddings/v3/EMBEDDING-INTEGRATION-PROPOSAL.md` — Acme embedding strategy

---

## Vendored From

`claude-blog` ([MIT](https://github.com/AgriciDaniel/claude-blog)) `skills/blog-cannibalization/SKILL.md` — vendored the **MERGE / DIFFERENTIATE / CANONICAL / NO_ACTION** taxonomy and severity-mapping conventions. Detection method **diverges**: upstream uses keyword n-gram extraction + DataForSEO API; we use Gemini embeddings to catch semantic overlap that keyword methods miss. Implementation 100% Acme-authored (no upstream Python helpers exist).
