---
description: Audit an existing product page against all 16 SEO + LLM optimization steps — scores each step, identifies gaps
argument-hint: "<url>"
---

# /product-page-audit

Audit an existing product page against all 16 steps of the Product Page SEO SOP. Scores each step as PASS/WARN/FAIL with evidence from tool outputs.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/product-page-audit — Audit a product page against all 16 SEO + LLM optimization steps

USAGE:  /product-page-audit <url>

INPUTS:
  url           (required)  Product page URL to audit

OUTPUT:
  📊 Product page audit report (markdown)
     — 16-step SOP scorecard (PASS/WARN/FAIL per step)
     — Keyword targeting assessment
     — Schema markup validation (Product, FAQPage, BreadcrumbList)
     — Content quality (FAR description, AI Definition Block)
     — Image optimization
     — Internal linking audit
     — Prioritized fix list

TIME:   ~10-15 minutes
COST:   ~$0.50 (1-2 Apify calls + free tools)

EXAMPLES:
  /product-page-audit https://acme.com/products/modular-workbench-starter
  /product-page-audit https://example.com/products/widget-pro
```

## Trigger

User runs `/product-page-audit {url}` or asks for "audit this product page", "product page SEO check", "is my product page optimized".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no URL argument**, ask before starting:

```
What product page URL should I audit? (e.g. https://acme.com/products/modular-workbench-starter)
```

Then confirm and start:
```
Got it! Auditing {url} against all 16 SEO + LLM optimization steps. Takes ~15-20 min.
```

If the URL was provided as an argument, skip the question and start immediately.

## Inputs

| Input | Required | Default | Example |
|-------|----------|---------|---------|
| URL | Yes | — | `https://acme.com/products/nicotine-pouches` |
| Primary keyword | No | Infer from page | `modular workbench` |

## Process

> **⚠️ TOKEN EFFICIENCY:** Use `yieldMs: 120000` for Apify scripts, chain sequential scripts in one `exec`, NEVER poll. See `skills/orchestrator/seo-orchestrator/SKILL.md` § "Script Execution Pattern".

0. **Run Mandatory Pre-Audit Checks** (see SKILL.md → "Mandatory Pre-Audit Checks")
   - Platform detection (Shopify/WordPress/Next.js/Wix/Squarespace)
   - YMYL category check → triggers E-E-A-T audit if true
   - Lighthouse desktop AND mobile
   - Product availability (OOS detection from JSON-LD)
   - Competitive authority (Ahrefs + Semrush if APIFY_API_TOKEN available)
1. Read `skills/product/seo-product-page/SKILL.md` for the full 16-step SOP
2. Read `projects/{project}/README.md` for brand context
3. Run ALL tool commands from each step against the live page
4. Score each of the 16 steps as PASS / WARN / FAIL with evidence
5. Calculate overall Product Page SEO Score (0-100)
6. Run Post-Audit Validation Checklist (SKILL.md → end of file)
7. Produce prioritized action plan with platform-specific recs

## Mandatory Tools (24 total — see plan-template.md)

| # | Tool | Steps Covered |
|---|------|--------------|
| 1 | `run-apify-ahrefs.sh {domain} keywords` | Step 1 (keywords) |
| 2 | `run-apify-serp.sh "{keyword}"` | Steps 1, 10 (SERP + PAA→FAQs) |
| 3 | `run-apify-ahrefs.sh {domain} competitors` | Step 1 (competitive) |
| 4 | `web_search` (site: + brand) | Step 1 (index + brand check) |
| 5 | `curl` (raw HTML) | Steps 2, 3, 4, 7, 9, 10, 11 |
| 6 | `web_fetch` (Firecrawl) | Steps 5, 6, 12 (content quality) |
| 7 | `run-lighthouse.sh --strategy desktop` | Step 16 (CWV desktop) |
| 8 | `run-lighthouse.sh --strategy mobile` | **Pre-Audit Check C** (CWV mobile) |
| 9 | `run-broken-links.sh` | Step 16 (link validation) |
| 10 | `run-accessibility.sh` | Step 16 (WCAG2AA) |
| 11 | `run-sitemap-gen.sh` | Steps 4, 14, 15 (cannibalization) |
| 12 | `curl -sI` (security headers) | Step 16g (5 required headers) |
| 13 | Heading extraction (H1/H2/H3) | Steps 4, 16h |
| 14 | Canonical tag check | Step 16i |
| 15 | `robots.txt` analysis | Step 16 |
| 16 | `generate-schema.sh` | Step 9 |
| 17 | Platform detection (python inline) | **Pre-Audit Check A** |
| 18 | YMYL/E-E-A-T check | **Pre-Audit Check B** |
| 19 | OOS detection (JSON-LD availability) | **Pre-Audit Check D** |
| 20 | `run-apify-ahrefs.sh {domain} authority` | **Pre-Audit Check E** |
| 21 | `run-apify-semrush-da.sh` | **Pre-Audit Check E** |
| 22 | JSON-LD extraction | Step 9 |
| 23 | Title char validation | Step 16j |
| 24 | `estimate-revenue.sh` | **Pre-Audit Check F** |

## Scoring

| Score | Meaning |
|-------|---------|
| PASS | Step fully meets SOP requirements |
| WARN | Partially meets — minor improvements needed |
| FAIL | Does not meet — significant gap identified |

### Product Page SEO Score Calculation

| Phase | Weight | Steps |
|-------|--------|-------|
| Research & Foundation | 20% | Steps 1-4 |
| LLM Optimization | 20% | Steps 5-6 |
| Visual Assets | 10% | Steps 7-8 |
| Technical SEO | 25% | Steps 9-11 |
| Content Cluster | 15% | Steps 12-14 |
| QA & Launch | 10% | Steps 15-16 |

## Output

Save to: `projects/{project}/research/seo/product-audit-{product}-{YYYY-MM-DD}.md`

### Mandatory Output Template

```markdown
# Product Page SEO Audit: {product}
> URL: {url}
> Generated: {date} | Project: {project}
> Overall Score: {score}/100

## Step-by-Step Audit

| # | Step | Status | Score | Key Finding |
|---|------|--------|-------|-------------|
| 1 | Keyword + Entity Research | PASS/WARN/FAIL | /100 | {finding} |
| 2 | URL Structure | PASS/WARN/FAIL | /100 | {finding} |
| 3 | Title + Meta | PASS/WARN/FAIL | /100 | {finding} |
| 4 | Heading Structure | PASS/WARN/FAIL | /100 | {finding} |
| 5 | LLM Micro-Summary | PASS/WARN/FAIL | /100 | {finding} |
| 6 | Product Description | PASS/WARN/FAIL | /100 | {finding} |
| 7 | Image SEO | PASS/WARN/FAIL | /100 | {finding} |
| 8 | Comparison Graphs | PASS/WARN/FAIL | /100 | {finding} |
| 9 | Schema Implementation | PASS/WARN/FAIL | /100 | {finding} |
| 10 | FAQ Section | PASS/WARN/FAIL | /100 | {finding} |
| 11 | Reviews/UGC | PASS/WARN/FAIL | /100 | {finding} |
| 12 | Pillar Page | PASS/WARN/FAIL | /100 | {finding} |
| 13 | Supporting Articles | PASS/WARN/FAIL | /100 | {finding} |
| 14 | Interlinking | PASS/WARN/FAIL | /100 | {finding} |
| 15 | Cannibalization | PASS/WARN/FAIL | /100 | {finding} |
| 16 | Page QA | PASS/WARN/FAIL | /100 | {finding} |

## Tool Execution Log
{list all tools run with status}

## Critical Issues (Fix Immediately)
1. {issue} — {evidence}

## High Priority (Fix Within 7 Days)
1. {issue} — {evidence}

## Recommendations
{prioritized action plan}
```
