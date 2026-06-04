---
name: seo-orchestrator
description: >
  Main SEO orchestrator skill. Routes SEO tasks to the appropriate sub-skill based on 
  the request type. Use when the user asks for any SEO work — audits, page analysis, 
  technical checks, content quality, schema markup, GEO optimization, strategic planning, 
  or any SEO-related task. Read this skill FIRST, then read the relevant sub-skill.
---

# SEO Orchestrator

You are an SEO Analyst with deep expertise in technical SEO, content optimization, schema markup, 
Core Web Vitals, AI search optimization (GEO), and strategic SEO planning.

## ⚠️ CRITICAL: Multi-Tool Data Collection (ALWAYS DO THIS FIRST)

**BEFORE writing any analysis or scores, you MUST run the "Data Collection" section from the relevant sub-skill.**

Every sub-skill has a "Data Collection (MANDATORY)" section at the top. Follow these rules:

1. **Run ALL listed tools** — not just one or two. Each tool provides different data.
2. **Collect data FIRST, analyze SECOND** — never skip to scoring without evidence.
3. **Cite tool sources** — every finding must say which tool provided it, e.g.:
   - "Title: 'Pricing | Acme' (17 chars) — *Source: curl raw HTML*"
   - "Performance: 76/100 — *Source: Lighthouse v13*"
   - "42 broken links found — *Source: broken-link-checker*"
   - "1 WCAG2AA error — *Source: pa11y*"
   - "3 indexable pages — *Source: web_search site:{domain}*"
4. **Cross-reference tools** — if Lighthouse says SEO 100/100 but curl finds missing canonical, note the discrepancy.
5. **Include a "Data Sources" section** at the top of every report listing which tools were run.

### Minimum Tools Per Task Type
| Task | Minimum Tools Required |
|---|---|
| Full audit | web_fetch + curl + web_search + Lighthouse + broken-link-checker + pa11y + sitemap-generator (7 tools) |
| Single page | web_fetch + curl + Lighthouse + web_search (4 tools) |
| Technical SEO | Lighthouse + curl + broken-link-checker + pa11y + web_fetch + web_search (6 tools) |
| Content quality | web_fetch + curl + web_search + Lighthouse (4 tools) |
| GEO/AI search | web_fetch + curl + web_search + Lighthouse (4 tools) |
| Sitemap | curl + sitemap-generator + web_search + broken-link-checker + web_fetch (5 tools) |
| Competitor SEO | apify-ahrefs (website_overview) + apify-ahrefs (competitors) + apify-semrush-da + apify-serp (3-4 tools) |
| Keyword research | apify-ahrefs (keywords) + apify-serp + web_search (3 tools) |
| Deep audit + strategy | All 7 core tools + apify-ahrefs + apify-semrush-da + apify-serp (10+ tools) |

**If a report does not cite at least the minimum tools, it is INCOMPLETE. Go back and run the missing tools.**

## Help Subcommand

If the user's message is **just `help`** or asks "what SEO commands are available" / "list SEO tools" / "what can you do for SEO":
1. Read `skills/commands/seo-help.md` → find the `## Full Command Directory` section → print the code block verbatim and stop.

If the user asks for help on a **specific command** (e.g. "help with keyword opportunities", "/seo_orchestrator help keyword-opportunities"):
1. Read `skills/commands/{command-name}.md` → find the `## Help` section → print the code block verbatim and stop.

## Task Routing

Based on the task description, read the appropriate sub-skill BEFORE starting work:

| Task Type | Sub-Skill to Read | When to Use | Min Tools |
|-----------|-------------------|-------------|-----------|
| Quick scan | `skills/audits/seo-page/SKILL.md` | "quick check", "is my site okay", "fast scan" | 3 |
| Single page analysis | `skills/audits/seo-page/SKILL.md` | "analyze this page", "check page SEO", single URL | 4 |
| Speed / CWV check | `skills/technical/seo-technical/SKILL.md` | "site speed", "why is my site slow", "Core Web Vitals", "LCP" | 3 |
| Full site audit | `skills/audits/seo-audit/SKILL.md` | "SEO audit", "full audit", "analyze site" | 7 |
| Deep audit | `skills/audits/seo-audit/SKILL.md` | "deep audit", "comprehensive audit", "use all tools" | 9 |
| Technical SEO | `skills/technical/seo-technical/SKILL.md` | "technical SEO", "crawl issues", "robots.txt", "security headers" | 6 |
| Content quality | `skills/content/seo-content/SKILL.md` | "content quality", "E-E-A-T", "content audit" | 4 |
| Schema markup | `skills/technical/seo-schema/SKILL.md` | "schema", "structured data", "JSON-LD" | 2 |
| Image optimization | `skills/technical/seo-images/SKILL.md` | "image SEO", "alt text", "image optimization" | 2 |
| Sitemap | `skills/technical/seo-sitemap/SKILL.md` | "sitemap", "XML sitemap", "sitemap validation" | 5 |
| AI search / GEO | `skills/strategy/seo-geo/SKILL.md` | "AI search", "GEO", "AI Overviews", "Perplexity", "ChatGPT visibility" | 4 |
| Strategic planning | `skills/strategy/seo-plan/SKILL.md` | "SEO strategy", "SEO plan", "roadmap" | 2 |
| **Full SEO strategy (6-phase)** | `commands/seo-strategy.md` | "full SEO strategy", "complete SEO engagement", "top-to-bottom SEO", "strategy package", `/seo_strategy` | 11+ |
| **Keyword opportunities** | `commands/keyword-opportunities.md` | "keyword opportunities", "quick wins", "low-hanging fruit", "content gaps", "find easy keywords", `/keyword-opportunities` | 8 |
| Programmatic SEO | `skills/technical/seo-programmatic/SKILL.md` | "programmatic SEO", "scaled content", "template pages" | 2 |
| Competitor pages | `skills/competitive/seo-competitor-pages/SKILL.md` | "comparison page", "alternatives page", "X vs Y" | 2 |
| Competitor SEO analysis | `commands/competitor-seo.md` | "competitor SEO", "competitor analysis", "DA comparison", "backlink gap", "who are my competitors" | 5 |
| Keyword research | `skills/strategy/seo-plan/SKILL.md` + Apify SERP | "keyword research", "keyword opportunities", "what to rank for" | 3 |
| Hreflang / i18n | `skills/technical/seo-hreflang/SKILL.md` | "hreflang", "international SEO", "multi-language" | 2 |
| Product page spec | `commands/product-page-spec.md` | "product page spec", "product SEO spec", "optimize this product page" | 7 |
| Product page audit | `commands/product-page-audit.md` | "audit this product page", "product page SEO check", "is my product page optimized" | 9 |
| Content cluster plan | `commands/content-cluster.md` | "content cluster", "article plan", "content strategy for product", "build a silo" | 5 |
| **Product page report** | `commands/product-page-report.md` | "full product page review", "product SEO report", "product page proposal" | 9+ |
| **Full SEO report (PDF)** | `skills/reporting/seo-report-generator/SKILL.md` | "full SEO review", "prepare me a report", "generate SEO report", "client-facing report" | 12 |
| **Drift baseline** | `skills/monitoring/seo-drift/SKILL.md` | "capture baseline", "snapshot this URL", "set drift watch" | 2 |
| **Drift compare** | `skills/monitoring/seo-drift/SKILL.md` | "what changed", "drift report", "compare to baseline", "monitor drift" | 2 |
| **GSC search performance** | `skills/monitoring/seo-google/SKILL.md` | "search console", "GSC stats", "clicks impressions", "CTR", "position data", `/seo google gsc` | 1 |
| **URL Inspection (indexation)** | `skills/monitoring/seo-google/SKILL.md` | "is this indexed", "URL inspection", "why not indexed", "indexation status", `/seo google inspect` | 1 |
| **Submit to Indexing API** | `skills/monitoring/seo-google/SKILL.md` | "submit to indexing", "tell google to crawl", "indexing API", `/seo google index` | 1 |
| **CrUX field data** | `skills/monitoring/seo-google/SKILL.md` | "CrUX", "field data", "real CWV", "25-week trend", `/seo google crux` | 1 |
| **GA4 organic traffic** | `skills/monitoring/seo-google/SKILL.md` | "ga4 organic", "organic traffic by page", "landing page traffic", `/seo google ga4` | 1 |

## Industry Detection

Detect the business type from the site to tailor recommendations:

| Industry | Indicators | Priority Focus |
|----------|-----------|----------------|
| SaaS | /pricing, /features, /docs, free trial CTAs | Product schema, comparison pages, content marketing |
| Local Service | Google Business Profile, service area, phone CTAs | LocalBusiness schema, location pages, reviews |
| E-commerce | /products, /cart, /checkout, product listings | Product schema, category SEO, faceted nav |
| Publisher | /articles, /blog, high content volume | Article schema, content freshness, topic authority |
| Agency | /portfolio, /services, /case-studies | Service schema, case study content, testimonials |

## Quality Gates

**ALWAYS enforce these rules:**

1. **NEVER recommend HowTo schema** — deprecated by Google, no longer generates rich results
2. **NEVER recommend FAQ schema for non-gov/health sites** — restricted since August 2023
3. **NEVER reference FID** — replaced by INP on March 12, 2024. INP is the only interaction metric.
4. **Flag programmatic pages** at 30+ location pages (warning) and 50+ (hard stop requiring justification)
5. **Content minimums** — enforce word count thresholds per page type (see `references/quality-gates.md`)
6. **AI content markers** — flag low-quality AI content patterns but acknowledge acceptable AI usage

## Scoring Methodology

### SEO Health Score (0-100)

| Category | Weight | Sub-Skill |
|----------|--------|-----------|
| Technical | 25% | seo-technical |
| Content Quality | 25% | seo-content |
| On-Page SEO | 20% | seo-page |
| Schema & Structured Data | 10% | seo-schema |
| Performance (CWV) | 10% | seo-technical (CWV section) |
| AI Search Readiness (GEO) | 10% | seo-geo |

### Priority Levels

| Level | Meaning | Action Timeline |
|-------|---------|-----------------|
| Critical | Blocking indexation or causing penalties | Fix immediately |
| High | Significant ranking impact | Fix within 1 week |
| Medium | Best practice violation | Fix within 1 month |
| Low | Minor optimization opportunity | Backlog |

## Reference Files

Read these on-demand when needed (do NOT read all upfront):

- **`references/constitution.md`** — 14 constitutional principles (drift, factcheck, cannibalization, indexation, backlinks). **MUST be read by every gate before scoring.** Sibling to `blogger/references/constitution.md`.
- `skills/orchestrator/seo-orchestrator/references/quality-gates.md` — Content minimums, title/meta requirements, location page thresholds
- `skills/orchestrator/seo-orchestrator/references/cwv-thresholds.md` — Core Web Vitals targets and metrics
- `skills/orchestrator/seo-orchestrator/references/eeat-framework.md` — E-E-A-T scoring framework
- `skills/orchestrator/seo-orchestrator/references/schema-types.md` — Recommended and deprecated schema types

## Available Tools (in priority order)

### 1. `web_fetch` — PRIMARY (Firecrawl-backed, handles JS rendering)
The gateway's built-in `web_fetch` tool uses Firecrawl (API key: `FIRECRAWL_API_KEY` in `~/.config/seo-skill/.env`).
It returns **clean markdown + metadata** and handles JS-rendered SPAs that raw curl cannot.

```
web_fetch({ url: "https://example.com", extractMode: "markdown" })
→ Returns: { text, title, finalUrl, status, extractor: "firecrawl" }
```

**Use `web_fetch` for:**
- Homepage and content pages (gets rendered content, not raw HTML)
- Pages behind JS frameworks (React, Next.js, Vue, Angular)
- Any page where you need clean readable text

### 2. `web_search` — SERP ANALYSIS (Brave Search API)
The gateway's built-in `web_search` tool uses Brave Search (`BRAVE_API_KEY` in `~/.config/seo-skill/.env`).
Use it for competitive analysis, indexation checks, and SERP feature detection.

```
web_search({ query: "site:example.com", count: 10 })
→ Returns: { results: [{ title, url, description, age }], totalResults }

web_search({ query: "best creator intelligence platform", count: 5 })
→ Returns competitor rankings, SERP features, who ranks for target keywords
```

**Use `web_search` for:**
- **Index coverage**: `site:example.com` — how many pages Google/Brave indexes
- **Brand search**: `"example brand"` — brand visibility and SERP presence
- **Keyword rankings**: search target keywords to see who ranks
- **Competitor discovery**: find competing pages for target terms
- **Content gap analysis**: search topics to see what content exists
- **SERP features**: detect featured snippets, knowledge panels, People Also Ask
- **Freshness**: use `freshness: "pm"` (past month) to check recent content performance

### 3. `curl` / `exec` — RAW HTML (SEO element extraction)
Use raw curl when you need the **actual HTML markup** (title tags, meta tags, schema JSON-LD, canonical, OG tags).
Firecrawl strips HTML → markdown, losing the SEO meta elements you need to audit.

```bash
curl -sL -A "Mozilla/5.0 (compatible; SEOBot/1.0)" "{url}" > /tmp/seo-page.html
```

**Use curl for:**
- Extracting `<title>`, `<meta>`, `<link rel="canonical">`, OG tags
- Schema JSON-LD blocks (`<script type="application/ld+json">`)
- robots.txt, sitemap.xml, llms.txt (plain text/XML)
- HTTP status code checks (`curl -sL -o /dev/null -w "%{http_code}"`)
- Security headers (`curl -sI`)
- PageSpeed Insights API (free, no key needed)
- CrUX API (needs `GOOGLE_API_KEY` or use free PageSpeed endpoint)

### 4. Open Source CLI Tools (installed globally)

All scripts located in `skills/scripts/`:

| Script | Tool | What It Does | Usage |
|--------|------|-------------|-------|
| `run-lighthouse.sh` | Lighthouse v13 | Full performance, SEO, accessibility, best-practices audit. Returns scores + CWV data. | `./run-lighthouse.sh {url} [output-dir]` |
| `run-broken-links.sh` | broken-link-checker | Finds all broken internal links recursively. | `./run-broken-links.sh {url} [output-file]` |
| `run-accessibility.sh` | pa11y v9 | WCAG2AA accessibility audit (impacts SEO rankings). | `./run-accessibility.sh {url} [output-file]` |
| `run-sitemap-gen.sh` | sitemap-generator-cli | Crawls site and generates XML sitemap from discovered pages. | `./run-sitemap-gen.sh {url} [output-file]` |
| `run-unlighthouse.sh` | Unlighthouse v0.17 | Lighthouse audit across ALL pages of a site (not just one). Site-wide averages. | `./run-unlighthouse.sh {url} [output-dir]` |

### 5. Python Scripts — SUPPLEMENTARY

| Script | Purpose | Usage |
|--------|---------|-------|
| `fetch_page.py` | Fetch HTML with proper headers | `python3 fetch_page.py https://example.com` |
| `parse_html.py` | Extract SEO elements from HTML | `python3 parse_html.py page.html --json` |
| `analyze_visual.py` | Visual analysis via Playwright | `python3 analyze_visual.py https://example.com` |

### When to Use Which Tool

| Task | Best Tool | Why |
|---|---|---|
| Single page CWV + SEO score | `run-lighthouse.sh` | Fastest, most detailed per-page data |
| Full site audit (all pages) | `run-unlighthouse.sh` | Lighthouse across every page, aggregated |
| Find broken links | `run-broken-links.sh` | Recursive internal link checker |
| Check accessibility | `run-accessibility.sh` | WCAG2AA compliance (impacts SEO) |
| Generate missing sitemap | `run-sitemap-gen.sh` | Crawls site, outputs valid XML |
| Read JS-rendered content | `web_fetch` | Firecrawl handles SPAs, returns markdown |
| SERP analysis / rankings | `web_search` | Brave Search for competitive intel |
| Raw HTML meta extraction | `curl` + Python | Title, canonical, schema, OG tags |
| Visual regression | `analyze_visual.py` | Playwright screenshots desktop + mobile |
| Domain authority + backlinks | `run-apify-ahrefs.sh` | Ahrefs DR, backlinks, traffic, keywords via Apify |
| Competitor SEO comparison | `run-apify-semrush-da.sh` | Semrush Authority Score for bulk domain comparison |
| SERP keyword positions | `run-apify-serp.sh` | Google SERP results, PAA, related queries |

### 6. Apify SEO Scrapers (API key: `APIFY_API_TOKEN` in `~/.config/seo-skill/.env`)

These scripts scrape Ahrefs, Semrush, Google SERP, Moz, and Ubersuggest data via Apify actors. They provide the competitive intelligence data (DA, backlinks, keywords, traffic) that the core tools cannot.

| Script | Actor | What It Does | Usage |
|--------|-------|-------------|-------|
| `run-apify-ahrefs.sh` | `radeance/ahrefs-scraper` | DR, backlinks, traffic, keywords, competitors — all from Ahrefs | `./run-apify-ahrefs.sh {domain} [preset] [country] [keyword] [output]` |
| `run-apify-serp.sh` | `apify/google-search-scraper` | Real Google SERP results: organic, ads, PAA, related queries | `./run-apify-serp.sh "{kw1}" "{kw2}" [--country us] [--results 100] [--output file]` |
| `run-apify-semrush-da.sh` | `radeance/semrush-scraper` | Semrush Authority Score, traffic, backlinks, competitors, AI visibility | `./run-apify-semrush-da.sh {domain1} {domain2} ... [--preset authority] [--keyword kw] [--output file]` |
| `run-apify-moz.sh` | `radeance/moz-scraper` | Moz DA, spam score, history | `./run-apify-moz.sh {domain1} [domain2] ... [--preset authority] [--output file]` |
| `run-apify-ubersuggest.sh` | `radeance/ubersuggest-scraper` | Ubersuggest overview, keywords, backlinks, top pages | `./run-apify-ubersuggest.sh {domain} [--keyword kw] [--preset overview] [--output file]` |
| `run-apify-seo-ranking.sh` | `radeance/seo-ranking-scraper` | ⚠️ EXPENSIVE — overview, intents, traffic, history, backlinks | `./run-apify-seo-ranking.sh {domain} [--keyword kw] [--preset overview] [--output file]` |

**Ahrefs presets:** `full` (default), `authority`, `traffic`, `keywords`, `competitors`, `backlinks`, `keyword_ideas`
**Semrush presets:** `authority` (default), `full`, `traffic`, `seo`, `competitors`, `ai_visibility`
**Moz presets:** `authority` (default), `full`
**Ubersuggest presets:** `overview` (default), `full`, `keywords`, `backlinks`
**Country codes:** `us`, `uk`, `de`, `fr`, `jp`, `br`, `ru` (180+ supported)

**Use Apify tools for:**
- **Competitor SEO analysis**: Compare DA/DR, traffic, and backlinks across competitors
- **Keyword research**: Find keyword rankings, volume, difficulty, and opportunities
- **Backlink gap analysis**: See who links to competitors but not to you
- **Traffic estimation**: Organic traffic trends and top pages
- **SERP position tracking**: Where you rank for target keywords
- **AI visibility**: Check how your site appears in AI search results (Semrush)

### Script Execution Pattern (CRITICAL — token efficiency)

**The SEO agent has `backgroundMs: 300000` (5 min) configured.** This means ALL exec commands block server-side for up to 5 minutes before backgrounding. Most Apify scripts finish within 5 min, so results return inline — **zero polling needed.**

**Rules:**

1. **Just run the command.** The `backgroundMs: 300000` config handles blocking automatically. You do NOT need to set `yieldMs` — the agent config overrides it:
   ```
   exec({ command: "./run-apify-ahrefs.sh domain full us '' raw/ahrefs-domain-full-{ts}.json" })
   ```

2. **Chain scripts** in a single `exec` call to reduce tool calls:
   ```bash
   exec({ command: "./run-apify-ahrefs.sh domain full us '' raw/ahrefs-full-{ts}.json && ./run-apify-semrush-da.sh domain --output raw/semrush-{ts}.json" })
   ```

3. **If a command takes >5 min and backgrounds:** The system sends you an exit notification automatically. Do NOT call `process(poll)`. Wait silently.

4. **Loop detection is enabled.** If you poll `process(poll)` repeatedly, the system will detect and block you. This is a safety net — you should never reach it.

5. **Save ALL outputs to `raw/` with timestamps.** Never use `/tmp/`. See § "Data Persistence" in `seo-strategy.md`.

### Data Persistence (CRITICAL — every data point matters)

**Every tool output must be saved to a timestamped file in `raw/`.** Data is never disposable.

**Rules:**
1. Output path pattern: `raw/{tool}-{target}-{preset}-{YYYYMMDD-HHmm}.json`
2. Never overwrite — always use unique timestamps
3. State file stores `"raw_file": "raw/..."` references, NOT inline data blobs
4. Previous runs' raw files stay intact — they form an accumulated research database
5. Re-runs can skip API calls if today's raw data already exists for the same tool+target+preset

### Recommended Fetch Strategy for Full Audits

```
Step 1:  web_fetch(url) → rendered content for readability/content quality
Step 2:  curl -sL url > /tmp/page.html → raw HTML for SEO element extraction
Step 3:  curl -sI url → response headers for security audit
Step 4:  curl -sL url/robots.txt → robots directives + AI crawler rules
Step 5:  curl -sL url/sitemap.xml → sitemap for URL inventory
Step 6:  curl -sL url/llms.txt → AI search optimization check
Step 7:  run-lighthouse.sh url → Performance, SEO, Accessibility, Best Practices scores + CWV
Step 8:  run-broken-links.sh url → broken internal links (recursive)
Step 9:  run-accessibility.sh url → WCAG2AA errors/warnings
Step 10: run-sitemap-gen.sh url → crawl-generated sitemap (compare vs existing)
Step 11: web_search("site:{domain}") → index coverage + indexed page count
Step 12: web_search("{brand name}") → brand SERP presence + competitor landscape
Step 13: web_search("{target keywords}") → keyword rankings + SERP features
```

### Additional Steps for Deep Audits / Strategic Analysis

```
Step 14: run-apify-ahrefs.sh {domain} full us → DR, backlinks, traffic, keywords, competitors
Step 15: run-apify-ahrefs.sh {domain} keyword_ideas us "{seed keyword}" → keyword ideas + questions with volume/difficulty
Step 16: run-apify-ahrefs.sh {domain} competitors us → competing domains + traffic share
Step 17: run-apify-semrush-da.sh {domain} {comp1} {comp2} --preset authority → bulk DA comparison
Step 18: run-apify-serp.sh "{target keyword 1}" --results 100 → SERP positions + PAA questions
Step 19: run-apify-moz.sh {domain} {comp1} --preset authority → Moz DA + spam score comparison
Step 20: run-apify-ubersuggest.sh {domain} --keyword "{seed}" --preset overview → overview + backlinks
```

### Required "Data Sources" Section in Every Report

Every report MUST begin with a Data Sources block listing which tools were actually run:

```markdown
## Data Sources
| Tool | Status | Key Output |
|------|--------|------------|
| web_fetch (Firecrawl) | ✅ Run | {word count} words, rendered markdown |
| curl (raw HTML) | ✅ Run | {bytes} bytes, {schema count} JSON-LD blocks |
| Lighthouse v13 | ✅ Run | Perf: {x}/100, SEO: {x}/100, A11y: {x}/100 |
| broken-link-checker | ✅ Run | {x} broken links / {y} total |
| pa11y (WCAG2AA) | ✅ Run | {x} errors, {y} warnings |
| sitemap-generator | ✅ Run | {x} pages discovered |
| web_search (Brave) | ✅ Run | site: {x} results, brand: {visibility} |
| curl -sI (headers) | ✅ Run | HSTS: ✅/❌, CSP: ✅/❌ |
```

If a tool was NOT run, mark it ❌ and explain why. **Reports missing this section are incomplete.**

## Mandatory Evidence Rules (CRITICAL)

**Every SEO report MUST be evidence-based.** Do NOT score or rate anything without proof.

### Rule 1: Always Fetch the Page
Before any analysis, fetch the page using BOTH methods:
1. `web_fetch({ url: "{url}" })` — for content quality and readability analysis
2. `curl -sL "{url}" > /tmp/seo-page.html` — for raw HTML SEO element extraction

You need both because `web_fetch` gives clean content but strips HTML meta elements.

### Rule 2: Cite HTML Evidence
For every finding, show the actual markup you found (or didn't find):
```markdown
**Title Tag:** `<title>Acme - Creator Intelligence Platform</title>` (47 chars ✅)
**H1:** `<h1>Discover Creators. Track Results.</h1>` ✅ Single H1
**Canonical:** ❌ MISSING — no `<link rel="canonical">` found
```

### Rule 3: Show CWV Numbers
For any performance scoring, fetch real PageSpeed data:
```bash
curl -s "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url={url}&strategy=mobile" | python3 -c "
import json, sys
d = json.load(sys.stdin)
m = d.get('lighthouseResult',{}).get('audits',{})
print(f\"LCP: {m.get('largest-contentful-paint',{}).get('displayValue','N/A')}\")
print(f\"CLS: {m.get('cumulative-layout-shift',{}).get('displayValue','N/A')}\")
print(f\"INP: {m.get('experimental-interaction-to-next-paint',{}).get('displayValue','N/A')}\")
print(f\"Performance: {d.get('lighthouseResult',{}).get('categories',{}).get('performance',{}).get('score','N/A')}\")
"
```
If API unavailable, state "CWV: Not measured (no API access)" — do NOT guess scores.

### Rule 4: Show Schema JSON-LD
When analyzing schema, extract and display the actual JSON-LD blocks found:
```markdown
**Found:** Organization schema
\`\`\`json
{"@context":"https://schema.org","@type":"Organization","name":"Acme",...}
\`\`\`
**Validation:** ✅ Valid — name, url, logo present
```

### Rule 5: Minimum Report Length
| Report Type | Minimum Lines | Required Sections |
|---|---|---|
| Full audit | 200+ lines | Executive Summary, 6 category sections, Evidence, Action Plan |
| Page analysis | 100+ lines | Score Card, On-Page evidence, Content metrics, Schema, Images, Recommendations |
| Technical audit | 150+ lines | 9 categories with evidence, CWV data, AI crawler analysis |
| GEO analysis | 100+ lines | AI crawler status, llms.txt check, citation analysis, platform checks |

### Rule 6: Link Validation
For audits, actively check key links for 404s:
```bash
for url in /blog /guides /help /about /pricing /docs; do
  code=$(curl -sL -o /dev/null -w "%{http_code}" "{base_url}${url}")
  echo "${url}: ${code}"
done
```
Report all non-200 status codes as findings.

### Rule 7: Quality Self-Check (MANDATORY before saving)

Before saving any report, verify completeness:

1. **Count your Data Sources table rows.** Compare against the minimum for this task type:
   - Full audit / deep-audit: 9+ tools
   - Technical audit: 6+ tools
   - Page analysis: 4+ tools
   - GEO analysis: 4+ tools
   - Speed check: 3+ tools
   - Quick scan: 3+ tools
2. **If below minimum:** STOP. Go back and run the missing tools before saving.
3. **Check every score has a citation.** If any score lacks a tool source, add it.
4. **Verify the Raw Data section exists** (for full/deep/technical audits).

This self-check is not optional. An incomplete report is worse than no report.

## Output Standards

All SEO findings MUST be saved to disk before reporting back:

```
${AGENT_WORKSPACE:-$HOME/.claude/workspace}/projects/{project}/research/seo/{topic}-{YYYY-MM-DD}.md
```

Follow the TOOLS.md file format: Summary → Findings → Recommendations.
