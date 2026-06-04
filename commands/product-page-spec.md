---
description: Generate a complete product page SEO spec with keyword research, URL structure, meta tags, headings, AI micro-summaries, and FAR descriptions
argument-hint: "<url or domain/product-path>"
---

# /product-page-spec

Generate the full product page SEO specification (Steps 1-6 of the SOP). Produces a ready-to-implement spec with keyword targets, meta tags, heading outline, AI Definition Block, Quick Answer Block, and FAR product description.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/product-page-spec — Generate complete product page SEO spec (SOP Steps 1-6)

USAGE:  /product-page-spec <url or domain/product-path>

INPUTS:
  url           (required)  Product page URL or domain + product path

OUTPUT:
  📋 Product page SEO spec (markdown)
     — Keyword research (primary + secondary + long-tail)
     — URL structure recommendation
     — Meta tags (title, description, OG)
     — Heading outline (H1, H2s with keyword mapping)
     — AI Definition Block (2-3 sentence what/who/different)
     — Quick Answer Block (featured snippet target)
     — FAR product description (features, advantages, results)
     — Schema markup spec (Product, FAQPage, BreadcrumbList)

TIME:   ~10-15 minutes
COST:   ~$0.50 (1-2 Apify calls)

EXAMPLES:
  /product-page-spec https://acme.com/products/modular-workbench-starter
  /product-page-spec example.com/products/widget-pro
```

## Trigger

User runs `/product-page-spec {url}` or asks for "product page spec", "product SEO spec", "optimize this product page", "product page optimization".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no URL argument**, ask before starting:

```
What product page URL should I create an SEO spec for? (e.g. https://acme.com/products/modular-workbench-starter)
```

Then confirm and start:
```
Got it! Generating a complete product page SEO spec for {url} — keyword research, URL structure, meta tags, headings, AI micro-summaries, and FAR descriptions. Takes ~20-30 min.
```

If the URL was provided as an argument, skip the question and start immediately.

## Inputs

| Input | Required | Default | Example |
|-------|----------|---------|---------|
| URL or product path | Yes | — | `acme.com/products/nicotine-pouches` |
| Primary keyword | No | Infer from page | `modular workbench` |
| Competitors | No | Auto-discover via Ahrefs | `rockler.com leevalley.com` |

## Process

> **⚠️ TOKEN EFFICIENCY:** Use `yieldMs: 120000` for Apify scripts, chain sequential scripts in one `exec`, NEVER poll. See `skills/orchestrator/seo-orchestrator/SKILL.md` § "Script Execution Pattern".

1. Read `skills/product/seo-product-page/SKILL.md` for the full SOP
2. Read `projects/{project}/README.md` for brand context
3. **Step 1**: Keyword + entity research (Apify Ahrefs keywords + SERP PAA)
4. **Step 2**: URL structure validation (curl redirect check, canonical)
5. **Step 3**: Title tag + meta description (extract current, benchmark competitors)
6. **Step 4**: Heading structure + cannibalization check (sitemap crawl + heading extraction)
7. **Step 5**: LLM micro-summary blocks (GEO citability analysis)
8. **Step 6**: Product description + FAR section (content quality benchmarking)
9. Populate the Template Output from SKILL.md with all findings

## Mandatory Tools

| # | Tool | What It Provides |
|---|------|-----------------|
| 1 | `run-apify-ahrefs.sh {domain} keywords` | Volume, difficulty, rankings |
| 2 | `run-apify-serp.sh "{keyword}"` | PAA questions, related queries, SERP features |
| 3 | `run-apify-ahrefs.sh {domain} competitors` | Competitor keyword gap |
| 4 | `web_search` (site: + brand) | Index coverage, brand visibility |
| 5 | `curl` (raw HTML) | Title, meta, canonical, headings, schema |
| 6 | `web_fetch` (Firecrawl) | Rendered content, word count, GEO readability |
| 7 | `run-sitemap-gen.sh` | Site crawl for cannibalization check |

## Output

Save to: `projects/{project}/research/seo/product-spec-{product}-{YYYY-MM-DD}.md`

Report MUST include:
1. Keyword research results (primary + secondary + comparison + problem-based)
2. Entity map (ingredients, scientific terms, certifications)
3. Recommended URL
4. Title tag + meta description (with character counts)
5. H1/H2/H3 outline
6. AI Definition Block (2-3 sentences)
7. Quick Answer Block
8. Product description spec with FAR section
9. Cannibalization check results
