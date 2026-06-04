---
description: Maximum-depth SEO audit — runs every available tool for the most comprehensive analysis possible
argument-hint: "<url or domain>"
---

# /deep-audit

Run the most comprehensive SEO audit available. Uses ALL open-source CLI tools, built-in tools, and cross-references every data source. This is the highest-quality report the SEO agent can produce.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/deep-audit — Maximum-depth SEO audit using every available tool

USAGE:  /deep-audit <url or domain> [competitor1 competitor2 ...]

INPUTS:
  url/domain    (required)  Site to audit
  competitors   (optional)  Domains to benchmark against

OUTPUT:
  📊 Comprehensive audit report (markdown)
     — Technical SEO (crawl, indexability, redirects, security)
     — Content quality (headings, meta, word count, readability)
     — Schema markup (structured data validation)
     — Performance (Lighthouse, CWV, LCP, CLS, INP)
     — Accessibility (pa11y)
     — AI search readiness (GEO, llms.txt, citability)
     — Competitive benchmarks (if competitors provided)

TIME:   ~30-45 minutes
COST:   ~$1.00 (3-5 Apify calls + free tools)

EXAMPLES:
  /deep-audit acme.com
  /deep-audit acme.com rockler.com leevalley.com
```

## Trigger

User runs `/deep-audit` or asks for a "deep audit", "comprehensive audit", "full deep scan", "maximum analysis", or "use all tools".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no domain/URL argument**, ask before starting:

```
What domain or URL should I deep-audit? (e.g. acme.com)
```

Then confirm and start:
```
Got it! Running maximum-depth SEO audit on {domain}. This uses every available tool and takes ~45-60 min. I'll share the full report when done.
```

If the domain was provided as an argument, skip the question and start immediately.

## Inputs

1. **URL or domain** — the site to audit
2. **Competitors** (optional) — domains to benchmark against

## Process

> **⚠️ TOKEN EFFICIENCY:** Use `yieldMs: 120000` for Apify scripts, chain sequential scripts in one `exec`, NEVER poll. See `skills/orchestrator/seo-orchestrator/SKILL.md` § "Script Execution Pattern".

1. Read `skills/orchestrator/seo-orchestrator/SKILL.md` for routing and quality gates
2. Read `skills/audits/seo-audit/SKILL.md` for the full audit process
3. **Run ALL mandatory tools (see below) — collect data FIRST, analyze SECOND**
4. Analyze across all 6 categories (technical, content, on-page, schema, performance, GEO)
5. Cross-reference findings across tools (e.g., Lighthouse SEO vs manual meta audit)
6. Score each category, calculate overall SEO Health Score
7. Run quality self-check (verify Data Sources table has 9+ tools)
8. Produce prioritized action plan with time estimates

## Mandatory Tools (ALL required — do not skip any)

| # | Tool | Command | What It Provides |
|---|------|---------|------------------|
| 1 | web_fetch | `web_fetch({ url: "{url}" })` | Rendered content, word count, readability |
| 2 | curl (HTML) | `curl -sL "{url}" > /tmp/seo-page.html` | Raw HTML, meta tags, schema, canonical |
| 3 | curl (headers) | `curl -sI -L "{url}"` | Security headers, redirect chain |
| 4 | curl (robots) | `curl -sL "{url}/robots.txt"` | Crawler directives, AI bot rules |
| 5 | curl (sitemap) | `curl -sL "{url}/sitemap.xml"` | Declared URL inventory |
| 6 | curl (llms.txt) | `curl -sL "{url}/llms.txt"` | AI search content guidance |
| 7 | Lighthouse (desktop) | `skills/scripts/run-lighthouse.sh {url} /tmp/seo-lh-d` | Desktop: Perf, SEO, A11y, BP + CWV |
| 8 | Lighthouse (mobile) | Run Lighthouse with mobile emulation | Mobile: Perf, SEO, A11y, BP + CWV |
| 9 | broken-link-checker | `skills/scripts/run-broken-links.sh {url} /tmp/seo-blc.txt` | Broken internal links (recursive) |
| 10 | pa11y | `skills/scripts/run-accessibility.sh {url} /tmp/seo-a11y.json` | WCAG2AA errors and warnings |
| 11 | sitemap-generator | `skills/scripts/run-sitemap-gen.sh {url} /tmp/seo-sitemap.xml` | Crawled pages (compare vs declared) |
| 12 | web_search (site:) | `web_search({ query: "site:{domain}" })` | Index coverage |
| 13 | web_search (brand) | `web_search({ query: "{brand name}" })` | Brand SERP presence |
| 14 | web_search (keywords) | `web_search({ query: "{target keywords}" })` | Keyword rankings + SERP features |
| 15 | Status code sweep | `curl -sL -o /dev/null -w "%{http_code}" {key_pages}` | Per-page health check |

### Optional: Competitive Intelligence (requires APIFY_API_TOKEN in ~/.config/seo-skill/.env)

If competitors are provided or can be inferred, also run:

| # | Tool | Command | What It Provides |
|---|------|---------|------------------|
| 16 | Apify Ahrefs (full) | `skills/scripts/run-apify-ahrefs.sh {domain} full us` | DR, backlinks, traffic, competitors |
| 17 | Apify Ahrefs (keywords) | `skills/scripts/run-apify-ahrefs.sh {domain} keywords us "{keyword}"` | Keyword ideas + difficulty + rankings + SERP |
| 18 | Apify Ahrefs (backlinks) | `skills/scripts/run-apify-ahrefs.sh {domain} backlinks` | Full backlink profile + broken links |
| 19 | Apify Semrush DA | `skills/scripts/run-apify-semrush-da.sh {domain} {comp1} {comp2}` | Bulk authority score + health comparison |
| 20 | Apify SERP | `skills/scripts/run-apify-serp.sh "{kw1}" "{kw2}" --country us` | Google SERP positions + PAA + related |

## Output

Save to: `projects/{project}/research/seo/deep-audit-{YYYY-MM-DD}.md`

Report MUST include:
1. **Data Sources table** at the top (list every tool, status, key output — expect 9+ rows)
2. **Raw Data Collected** section with evidence from each tool
3. **Lighthouse comparison** (desktop vs mobile side-by-side)
4. **Three-way sitemap comparison** (declared vs crawled vs indexed)
5. Executive summary, SEO Health Score, category breakdown
6. Prioritized action plan with estimated effort per fix
7. Top 3 quick wins (can fix in under 1 hour)
8. **Competitive landscape** (if Apify tools were run): DA comparison table, keyword gaps, backlink gap analysis
