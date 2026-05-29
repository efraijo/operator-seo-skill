# SEO Product Page Optimization Skill

> **Skill:** `seo-product-page`
> **Domain:** SEO
> **Agent:** SEO (Pro, high thinking)
> **Version:** 1.0 — 2026-02-17

---

## Overview

Complete 16-step SOP for building SEO-optimized product pages with LLM visibility (AI Overviews, Perplexity, ChatGPT citations). Takes a product from zero to fully optimized with a 12-20 article content authority cluster.

**Applies to:** E-commerce, SaaS, supplements, health products, DTC brands.

---

## Skill Files

```
skills/product/seo-product-page/
├── SKILL.md                                ← Main SOP (16 steps, 6 phases)
├── README.md                               ← This file
└── references/
    └── publication-schedule.md             ← 12-week anti-spam content rollout
```

**Shared knowledge reference:**
```
knowledge/references/product-seo-llm-sop-2026.md  ← Raw SOP source (PDF extract)
```

---

## Phases

| Phase | Steps | What Happens | Duration |
|-------|-------|-------------|----------|
| **1. Research & Foundation** | 1-4 | Keyword + entity research, URL structure, title/meta, heading hierarchy | 10-15 min |
| **2. LLM Optimization** | 5-6 | AI Definition Blocks, Quick Answer Blocks, FAR product descriptions | 5-10 min |
| **3. Visual Assets** | 7-8 | 6-10 images with SEO naming/alt tags, 2-3 comparison graphs | 5-10 min |
| **4. Technical SEO** | 9-11 | Layered schema stack, 8-12 FAQs, reviews/UGC integration | 10-15 min |
| **5. Content Cluster** | 12-14 | Pillar page + 12-20 articles, interlinking map, anchor text rotation | 10-15 min |
| **6. QA & Launch** | 15-16 | Cannibalization control, CWV check, pre-publish checklist | 5-10 min |

**Total spec generation: ~45-75 min** (vs 2-4 weeks human)

---

## Telegram Commands

| Command | Description | Example |
|---------|-------------|---------|
| `/product-page-spec` | Generate the full product page SEO spec (Steps 1-6) | `/product-page-spec maxkick.com/products/nicotine-pouches` |
| `/product-page-audit` | Audit an existing product page against all 16 steps | `/product-page-audit maxkick.com/products/nicotine-pouches` |
| `/content-cluster` | Plan the 12-20 article cluster with publication schedule | `/content-cluster maxkick.com "nicotine pouches"` |
| `/product-page-report` | Full pipeline: audit → spec → cluster → proposal → critic → delivery | `/product-page-report maxkick.com/products/nicotine-pouches` |

---

## Tool Integration

### Keyword & Competitive Intelligence (Step 1)

| Tool | Script | What It Provides |
|------|--------|-----------------|
| Apify Ahrefs | `run-apify-ahrefs.sh {domain} keywords` | Volume, difficulty, rankings, keyword gap |
| Apify SERP | `run-apify-serp.sh "{keyword}"` | PAA questions, related queries, SERP features |
| Apify Semrush | `run-apify-semrush-da.sh` | Authority scores for benchmarking |
| Brave Search | `web_search` | Index coverage, brand visibility |

### Content Quality & E-E-A-T (Steps 5-6)

| Tool | Source | What It Provides |
|------|--------|-----------------|
| Firecrawl | `web_fetch` | Rendered markdown, word count, readability |
| E-E-A-T scoring | `../../content/seo-content/SKILL.md` | 4-dimension E-E-A-T assessment |
| GEO citability | `../../strategy/seo-geo/SKILL.md` | AI citation readiness, passage independence |

### Technical SEO & Schema (Steps 9-11)

| Tool | Script | What It Provides |
|------|--------|-----------------|
| Schema generator | `../../technical/seo-schema/SKILL.md` + `templates.json` | JSON-LD for Product, Offer, FAQ, Breadcrumb |
| Lighthouse | `run-lighthouse.sh` | LCP, CLS, INP, Perf/SEO/A11y scores |
| Broken link checker | `run-broken-links.sh` | Broken internal links |
| pa11y | `run-accessibility.sh` | WCAG2AA compliance audit |
| curl + Python | `fetch_page.py` / `parse_html.py` | Raw HTML extraction (title, canonical, OG, robots) |

### Image Optimization (Step 7)

| Tool | Source | What It Provides |
|------|--------|-----------------|
| Image audit | `../../technical/seo-images/SKILL.md` | Alt text, file size, format, lazy loading, CLS |
| Visual analysis | `analyze_visual.py` | Playwright screenshots (desktop + mobile) |

### Content Cluster & Interlinking (Steps 12-14)

| Tool | Script | What It Provides |
|------|--------|-----------------|
| Ahrefs competitors | `run-apify-ahrefs.sh {domain} competitors` | Competing content, topic gaps |
| SERP analysis | `run-apify-serp.sh` | Who ranks for each cluster topic |
| Sitemap crawl | `run-sitemap-gen.sh` | Full page inventory for cannibalization check |

---

## Reproducible Workflow (Gold Standard Pipeline)

Triggered by `/product-page-report`. Follows the same pattern as `seo-report-generator`:

```
Phase 1: Product Research & Keyword Intelligence (10-15 min)
  Agent: Self (SEO)
  Tools: Apify Ahrefs (keywords + competitors) + SERP (PAA + features)
  Output: projects/{project}/research/seo/product-spec-{product}-{date}.md

Phase 2: Product Page Audit (10-15 min)
  Agent: Self (SEO)
  Tools: 12+ core tools (Lighthouse, broken-links, pa11y, curl, web_fetch, schema)
  Output: projects/{project}/research/seo/product-audit-{product}-{date}.md

Phase 3: Content Cluster Plan (5-10 min)
  Agent: Self (SEO)
  Tools: Ahrefs competitors + SERP gap analysis
  Output: projects/{project}/research/seo/cluster-plan-{product}-{date}.md

Phase 4: Report Generation (15-20 min)
  Agent: dev-coder (Flash) or prod-coder (GPT-5.4)
  Template: Gold standard (Next.js/Tailwind, 8.5"x11" print-ready)
  Output: projects/{project}/deliverables/product-seo-report/

Phase 5: Quality Review — Critic Loop (5-10 min)
  Agent: quality-critic (GPT-5.2)
  Checklist: references/product-page-checklist.md
  Max iterations: 2 (critic → coder → critic → coder → flag to user)

Phase 6: Delivery (2-5 min)
  Preview URL + print-to-PDF instructions
  Total: ~45-75 min
```

### Session Resumption
Every phase updates `plan.md` at:
```
projects/{project}/deliverables/product-seo-report/plan.md
```
If a session breaks, the next session reads `plan.md` to resume.

---

## Competitive Advantage vs Human SEO

| Capability | Human | Agent | Advantage |
|-----------|-------|-------|-----------|
| Keyword research | 4-6 hours | 3-5 min (Apify) | **50x faster** |
| Entity mapping | 2-3 hours | 2 min (SERP PAA) | **60x faster** |
| Schema generation | 1-2 hours | 30 sec (templates) | **120x faster** |
| Content cluster planning | 1-2 days | 10 min (Ahrefs gap) | **50x faster** |
| Technical QA | 4-8 hours | 5 min (12 tools) | **60x faster** |
| Cannibalization check | Manual spreadsheet | Automated crawl | **Impossible at scale** |
| LLM optimization | Most SEOs skip this | Built-in (GEO) | **Unique capability** |
| Quality review | Peer review (days) | Critic in 5-10 min | **Same day** |
| Publication scheduling | Manual calendar | Auto-generated cadence | **Anti-spam enforced** |

**End-to-end: ~45-75 min vs 2-4 weeks human**

---

## Deliverables Package

### Per Product Page
- Product page SEO spec (URL, title, meta, H1-H3, AI blocks, FAR, images, schema, FAQs)
- Content cluster plan (12-20 articles with topics, word counts, publication dates)
- Publication schedule (12-week anti-spam cadence)
- Interlinking map with anchor text rotation
- Print-ready proposal report (7+ pages, critic-reviewed)

### Output Locations
```
projects/{project}/research/seo/product-spec-{product}-{date}.md
projects/{project}/research/seo/product-audit-{product}-{date}.md
projects/{project}/research/seo/cluster-plan-{product}-{date}.md
projects/{project}/deliverables/product-seo-report/
```

---

## Dependencies

- **Apify API** (`APIFY_API_TOKEN`) — Ahrefs, Semrush, SERP scrapers
- **Firecrawl API** (`FIRECRAWL_API_KEY`) — JS-rendered content fetching
- **Brave Search API** (`BRAVE_API_KEY`) — SERP analysis, index checks
- **Lighthouse v13** — Performance, SEO, accessibility scoring
- **pa11y v9** — WCAG2AA accessibility audits
- **broken-link-checker** — Internal link validation
- **sitemap-generator-cli** — Site crawling
- **Python 3** + Playwright — Visual analysis scripts

---

## Related Skills

| Skill | Relationship |
|-------|-------------|
| `seo-orchestrator` | Routes `/product-page-*` commands to this skill |
| `seo-schema` | Generates JSON-LD for Product, Offer, FAQ, Breadcrumb |
| `seo-content` | E-E-A-T scoring for product descriptions |
| `seo-geo` | LLM citability and AI crawler optimization |
| `seo-images` | Image audit (alt text, format, size, lazy loading) |
| `seo-report-generator` | Architectural pattern for report pipeline |
| `quality-critic` | Reviews final proposal before delivery |

---

## Pending Implementation

- [ ] Command files in `skills/commands/` (4 commands)
- [ ] Gold standard report template (Next.js)
- [ ] Product-page-specific critic checklist
- [ ] `plan.md` template for session resumption
- [ ] Expanded SKILL.md with tool commands per step
