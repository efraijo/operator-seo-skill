---
description: Plan a 12-20 article content cluster with silo structure, unique headings, anti-cannibalization, publication schedule, and interlinking map
argument-hint: "<domain> \"<primary topic>\""
---

# /content-cluster

Plan a complete content authority cluster: pillar page + 12-20 supporting articles with proper silo URL hierarchy, unique headings (no cannibalization), anti-spam publication schedule, and interlinking map.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/content-cluster — Keyword research → silo architecture → 12-20 article recommendations

USAGE:  /content-cluster <domain> "<primary topic>" [product-url]

INPUTS:
  domain        (required)  Target website (e.g. maxkickusa.com)
  topic         (required)  Primary topic in quotes (e.g. "nicotine pouches")
  product-url   (optional)  Product page to link into the silo
  competitors   (optional)  Competitor domains (auto-discovered if omitted)

WHAT IT DOES:
  1. Keyword research — finds all keywords around your topic (volume, KD, intent)
  2. Silo planning — recommends URL structure and content hierarchy
  3. Article recommendations — 12-20 specific articles to write, each with:
     — Unique H1, target keyword, word count, URL slug
     — H2 outline (no duplicate headings across the silo)
     — Article type (educational, problem, comparison, buying, safety)

OUTPUT:
  📝 Content cluster plan (markdown) including:
     — Keyword research results (grouped by intent)
     — Silo URL structure (tree view)
     — Pillar page spec (H1, keyword, word count)
     — 12-20 article briefs across 5 categories
     — H2 outlines per article (all unique — anti-cannibalization)
     — Cannibalization check (PASS/FAIL)
     — 12-week publication schedule (max 2/week)
     — Interlinking map with anchor text rotation
     — Estimated traffic impact at 3mo / 6mo

TIME:   ~15-25 minutes (fully autonomous)
COST:   ~$0.75 (3-4 Apify calls)

EXAMPLES:
  /content-cluster maxkickusa.com "nicotine pouches"
  /content-cluster acme.com "instagram analytics" /features/analytics
```

**Reference SOPs (READ BEFORE STARTING):**
- `skills/references/product-seo-llm-sop-2026.md` — Steps 12-15
- `skills/references/product-publication-schedule.md` — cadence + spam triggers
- `skills/product/seo-product-page/SKILL.md` — Steps 12-14

**PDF Report Template:**
- `skills/templates/content-cluster/GOLDEN-EXAMPLE.md` — data contract + page composition
- `skills/templates/content-cluster/golden-example-content-cluster.tsx` — 5-page TSX template
- `skills/templates/content-cluster/generate-cluster-report.sh` — scaffold script

## Trigger

User runs `/content-cluster {domain} "{topic}"` or asks for "content cluster", "article plan", "content strategy for product", "build a silo", "supporting articles".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no arguments**, ask questions **one at a time**:

**Q1:**
```
What domain should I plan a content cluster for? (e.g. acme.com)
```

**Q2:**
```
What's the primary topic for this cluster? (e.g. "nicotine pouches", "instagram analytics", "creator marketing")
```

**Q3 (optional):**
```
Is there a product page I should link the cluster into? (e.g. /features/analytics)

Or say "skip" if there's no specific product page.
```

Then confirm and start:
```
Got it! Planning a content cluster for {domain} around "{topic}". I'll research keywords, build a silo, and recommend 12-20 articles. Takes ~15-25 min.
```

If domain and topic were provided as arguments, skip the questions and start immediately.

## Inputs

| Input | Required | Default | Example |
|-------|----------|---------|---------|
| Domain | Yes | — | `maxkickusa.com` |
| Primary topic | Yes | — | `"nicotine pouches"` |
| Product page URL | No | Infer from domain | `/products/nicotine-pouches` |
| Competitors | No | Auto-discover | `zyn.com rogue-nicotine.com` |

## Process

> **⚠️ TOKEN EFFICIENCY:** Use `yieldMs: 120000` for Apify scripts, chain sequential scripts in one `exec`, NEVER poll. See `skills/orchestrator/seo-orchestrator/SKILL.md` § "Script Execution Pattern".

1. Read `skills/references/product-seo-llm-sop-2026.md` (Steps 12-15)
2. Read `skills/references/product-publication-schedule.md` for anti-spam cadence
3. Read `projects/{project}/README.md` for brand context
4. **Keyword gap analysis** — Ahrefs competitors + topic keywords
5. **SERP validation** — verify each article topic has search demand
6. **Existing content audit** — sitemap crawl to identify existing pages and headings (for cannibalization check)
7. **Pillar page spec** — topic, silo URL, structure, word count, linking targets
8. **Article mapping** — 12-20 articles across 5 categories with UNIQUE H1/H2 per article
9. **Silo URL assignment** — every article gets a URL under `/{category}/{subcategory}/` hierarchy
10. **Cannibalization check** — verify ZERO duplicate H1s, H2s, or meta descriptions across all planned articles + existing site pages
11. **LLM micro-summary blocks** — AI definition block spec per article
12. **Publication schedule** — 12-week anti-spam cadence (max 2 articles/week)
13. **Interlinking map** — pillar ↔ articles ↔ product page with anchor text rotation

## ⚠️ CRITICAL: Cannibalization Prevention Rules (SOP Step 15)

These rules are NON-NEGOTIABLE. Every article in the cluster MUST pass:

1. **Unique H1** — no two pages on the site (existing or planned) may share the same H1
2. **Unique H2 patterns** — avoid repeating H2 structures across articles (e.g., don't use "Benefits of X" on multiple pages)
3. **Unique meta descriptions** — every article must have a distinct meta description
4. **Intent separation** — transactional pages (product) vs informational (articles) must not target the same primary keyword
5. **Heading tracker** — output must include a full heading uniqueness table showing every H1 and confirming no duplicates

## ⚠️ CRITICAL: Silo URL Structure (SOP Step 12)

All URLs must follow strict silo hierarchy:

```
/{category}/{subcategory}/{article-slug}/
```

Rules:
- lowercase, hyphens only, no dates, no parameters, no duplicate words
- Pillar page: `/{category}/{pillar-slug}/`
- Articles: `/{category}/{subcategory}/{slug}/`  
- Product page links INTO the silo but keeps its own URL structure

## Mandatory Tools

| # | Tool | What It Provides |
|---|------|-----------------|
| 1 | `run-apify-ahrefs.sh {domain} keywords` | Topic keyword opportunities |
| 2 | `run-apify-ahrefs.sh {domain} competitors` | Competitor content topics |
| 3 | `run-apify-serp.sh "{topic}"` | PAA questions, related searches, SERP features |
| 4 | `run-sitemap-gen.sh` | Existing content inventory (avoid duplication + cannibalization) |
| 5 | `web_fetch` (competitor pillar pages) | Benchmark structure + word counts |
| 6 | `web_fetch` (existing site pages) | Current H1/H2 audit for cannibalization check |

## Output

Save to: `projects/{project}/research/seo/cluster-plan-{topic}-{YYYY-MM-DD}.md`

### Mandatory Output Template

```markdown
# Content Cluster Plan: {topic}
> Domain: {domain} | Product: {product-url}
> Generated: {date} | Project: {project}
> SOP Reference: Product SEO + LLM SOP (2026)

## Silo URL Structure
```
/{category}/
├── {pillar-slug}/                    ← Pillar Page
├── {subcategory-1}/
│   ├── {article-1-slug}/            ← Educational
│   ├── {article-2-slug}/            ← Educational
│   └── ...
├── {subcategory-2}/
│   ├── {article-5-slug}/            ← Problem-Based
│   └── ...
└── {subcategory-3}/
    ├── {article-9-slug}/            ← Comparison
    └── ...
```

## Pillar Page
- **H1:** {unique pillar H1 — must not exist anywhere on site}
- **URL:** /{category}/{pillar-slug}/
- **Target words:** 3,000-4,500
- **Primary keyword:** {keyword} (vol: {X}, KD: {X})
- **AI Definition Block:** {2-3 sentence what/what/who/different}
- **Publish:** Week 1
- **Links to:** all cluster articles + product page + category page

## Article Cluster (12-20 Articles)

### Educational (4)
| # | H1 (UNIQUE) | URL | Words | Keyword | Volume | KD | Week | Meta Description |
|---|-------------|-----|-------|---------|--------|-----|------|-----------------|
| 1 | {unique H1} | /{category}/{sub}/{slug}/ | {words} | {kw} | {vol} | {kd} | {week} | {unique meta, 150-160 chars} |

### Problem-Based (4)
| # | H1 (UNIQUE) | URL | Words | Keyword | Volume | KD | Week | Meta Description |
|---|-------------|-----|-------|---------|--------|-----|------|-----------------|

### Comparison (3)
| # | H1 (UNIQUE) | URL | Words | Keyword | Volume | KD | Week | Meta Description |
|---|-------------|-----|-------|---------|--------|-----|------|-----------------|

### Buying Guides (3)
| # | H1 (UNIQUE) | URL | Words | Keyword | Volume | KD | Week | Meta Description |
|---|-------------|-----|-------|---------|--------|-----|------|-----------------|

### Safety/Usage (2-3)
| # | H1 (UNIQUE) | URL | Words | Keyword | Volume | KD | Week | Meta Description |
|---|-------------|-----|-------|---------|--------|-----|------|-----------------|

## H2 Outline Per Article
For each article, list planned H2s. NO two articles may share the same H2.

| Article # | H2-1 | H2-2 | H2-3 | H2-4 |
|-----------|------|------|------|------|
| Pillar | {h2} | {h2} | {h2} | {h2} |
| 1 | {h2} | {h2} | {h2} | {h2} |
| 2 | {h2} | {h2} | {h2} | {h2} |
| ... | ... | ... | ... | ... |

## ✅ Cannibalization Check
| Check | Status | Details |
|-------|--------|---------|
| Unique H1s (all articles) | PASS/FAIL | {count} unique out of {total} |
| Unique H2s (no duplicates) | PASS/FAIL | {count} unique out of {total} |
| Unique meta descriptions | PASS/FAIL | {count} unique out of {total} |
| No overlap with existing pages | PASS/FAIL | Checked {n} existing pages via sitemap |
| Intent separation (transactional vs info) | PASS/FAIL | {details} |

## LLM Micro-Summary Blocks
For each article, provide the AI definition block (2-3 sentences):
| Article # | AI Definition Block |
|-----------|-------------------|
| Pillar | {what it covers, who it helps, key takeaway} |
| 1 | {what it covers, who it helps, key takeaway} |
| ... | ... |

## Publication Schedule
Phase 1 (Weeks 1-4): Foundation — Pillar + 4 educational articles
Phase 2 (Weeks 5-8): Authority — Problem-based + comparison articles  
Phase 3 (Weeks 9-12): Conversion — Buying guides + safety articles

| Phase | Week | Articles | Category | Max/Week |
|-------|------|----------|----------|----------|
| 1 | 1 | Pillar + Article #1 | Foundation + Educational | 2 |
| 1 | 2 | Article #2 + Article #5 | Educational + Problem-based | 2 |
| ... | ... | ... | ... | 2 |

### Internal Linking Rollout
- Month 1: 80% links → Pillar page, minimal product links
- Month 2: Balanced linking, introduce contextual product links
- Month 3: Strong internal network, update older posts with new links

## Interlinking Map

### Pillar → Articles (mandatory)
| Source | Target | Anchor Text | Link Type |
|--------|--------|-------------|-----------|
| Pillar | Article #1 | {semantic anchor} | Contextual |
| Pillar | Article #2 | {semantic anchor} | Contextual |
| ... | ... | ... | ... |

### Articles → Pillar + Product (mandatory per SOP 14.2)
Each article MUST link to:
- Pillar page (1 link)
- Product page (1 link where relevant)
- 2 related supporting articles

| Source | Target | Anchor Text | Link Type |
|--------|--------|-------------|-----------|
| Article #1 | Pillar | {anchor} | Contextual |
| Article #1 | Product | {anchor} | Contextual |
| Article #1 | Article #5 | {anchor} | Related |
| Article #1 | Article #9 | {anchor} | Related |

### Product Page → Silo (mandatory per SOP 14.3)
Product page must link to:
- Pillar page (1 link)
- 3-5 supporting articles
- 1 comparison article

## Anchor Text Rotation (SOP 14.4)
{8-10 semantic variants — NO exact-match repetition sitewide}
| Variant # | Anchor Text | Used By |
|-----------|------------|---------|
| 1 | {primary semantic anchor} | Pillar → Article #1 |
| 2 | {entity-based anchor} | Article #1 → Pillar |
| ... | ... | ... |

## Spam Risk Checklist
| Risk | Status |
|------|--------|
| No more than 2 articles/week | ✅ |
| All articles > 1,000 words | ✅ |
| No duplicate headings across pages | ✅ |
| No aggressive repeated anchors | ✅ |
| Schema planned for each article | ✅ |
| Media/images planned for each article | ✅ |
| Citations/sources in each article | ✅ |

## Estimated Traffic Impact
| Metric | Current | Projected (6mo) | Source |
|--------|---------|-----------------|--------|
| Indexed pages | {n} | {n + articles} | site: search |
| Organic traffic | {n}/mo | {projected}/mo | Ahrefs |
| Keyword coverage | {n} keywords | {projected} keywords | Ahrefs |
```

## State File Integration (Optional — used when called from `/seo_strategy`)

**Path:** `projects/{project}/research/seo/strategy-state.json`
**Schema:** `skills/references/strategy-state-schema.json`

### Read (before starting)
If `strategy-state.json` exists:
1. Read `phases.analyze.keyword_ideas` — use as seed keywords for cluster topics
2. Read `phases.analyze.content_gaps` — prioritize gaps as cluster topics
3. Read `seo-aggregate-{date}.md` § "Ranked Themes" — use themes directly as cluster topics
4. Read `seo-aggregate-{date}.json` → `ranked_keywords` — filter to cluster-relevant keywords
5. Read `phases.discover.baseline.existing_h1s` — for cannibalization checking

### Write (after completing)
Write results to `phases.plan`:
```json
{
  "status": "complete",
  "completed_at": "{ISO datetime}",
  "clusters": [{"theme": "...", "pillar_page": "...", "articles": 15, "cluster_plan_file": "..."}],
  "content_briefs": [{"h1": "...", "url_slug": "...", "target_keyword": "...", "volume": 1000, "word_count": 2000}],
  "publication_calendar": {"months": 6, "total_articles": 45, "articles_per_week": 2},
  "technical_fixes": [{"issue": "...", "priority": "high", "effort": "5 min"}],
  "cannibalization_check": {"all_h1s_unique": true, "all_metas_unique": true, "no_keyword_overlap": true, "conflicts": []},
  "tools_used": ["run-apify-ahrefs.sh", "run-apify-serp.sh"],
  "output_files": ["projects/{project}/research/seo/cluster-plan-{topic}-{date}.md"]
}
```

### Standalone Mode
If no `strategy-state.json` exists, run fully standalone. Do NOT create the state file.
