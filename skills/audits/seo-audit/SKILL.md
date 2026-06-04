---
name: seo-audit
description: >
user-invocable: false
  Full website SEO audit covering technical, content, schema, sitemap, performance, 
  and visual analysis. Use when user says "SEO audit", "full audit", "analyze site",
  or wants a comprehensive SEO review of an entire website.
---

# Full Website SEO Audit

Comprehensive SEO audit that evaluates a website across all dimensions.

## Process

### 1. Initial Reconnaissance (MANDATORY — execute all steps)

**You MUST actually run these commands.** Do not skip to analysis without fetching real data.

**Step 0: Fetch clean content via web_fetch (Firecrawl-backed)**
```
web_fetch({ url: "{url}", extractMode: "markdown" })
```
This gives you the rendered page content for readability and content quality analysis.
Save the returned markdown for content scoring.

**Step 1: Fetch raw HTML for SEO element extraction**
```bash
# Step 1a: Fetch homepage HTML (raw — needed for meta tags, schema, canonical)
curl -sL -A "Mozilla/5.0 (compatible; SEOBot/1.0)" "{url}" > /tmp/seo-homepage.html
echo "Homepage: $(wc -c < /tmp/seo-homepage.html) bytes"

# Step 1b: Fetch robots.txt
curl -sL "{url}/robots.txt" > /tmp/seo-robots.txt
cat /tmp/seo-robots.txt

# Step 1c: Fetch sitemap
SITEMAP_URL=$(grep -i "sitemap:" /tmp/seo-robots.txt | head -1 | awk '{print $2}' | tr -d '\r')
[ -z "$SITEMAP_URL" ] && SITEMAP_URL="{url}/sitemap.xml"
curl -sL "$SITEMAP_URL" > /tmp/seo-sitemap.xml
echo "Sitemap URLs: $(grep -c '<loc>' /tmp/seo-sitemap.xml)"

# Step 1d: Check key pages for status codes
for path in "" /about /blog /pricing /docs /contact /guides /help; do
  code=$(curl -sL -o /dev/null -w "%{http_code}" "{url}${path}")
  echo "${path:-/}: ${code}"
done

# Step 1e: Fetch PageSpeed Insights
curl -s "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url={url}&strategy=mobile&category=performance" > /tmp/seo-psi.json
```

Then extract SEO elements from the fetched HTML:
```bash
python3 -c "
import re, json
html = open('/tmp/seo-homepage.html').read()
print('=== SEO ELEMENTS ===')
t = re.search(r'<title[^>]*>(.*?)</title>', html, re.S)
print(f'Title: {t.group(1).strip() if t else \"MISSING\"} ({len(t.group(1).strip()) if t else 0} chars)')
m = re.search(r'<meta[^>]+name=[\"\\']description[\"\\'][^>]+content=[\"\\']([^\"\\'>]*)', html, re.I)
print(f'Meta Desc: {m.group(1)[:100] if m else \"MISSING\"} ({len(m.group(1)) if m else 0} chars)')
c = re.search(r'<link[^>]+rel=[\"\\']canonical[\"\\'][^>]+href=[\"\\']([^\"\\'>]*)', html, re.I)
print(f'Canonical: {c.group(1) if c else \"MISSING\"}')
h1s = re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.S)
print(f'H1 count: {len(h1s)}')
for h in h1s: print(f'  → {re.sub(\"<[^>]+>\",\"\",h).strip()[:80]}')
schemas = re.findall(r'<script[^>]+type=[\"\\']application/ld\+json[\"\\'][^>]*>(.*?)</script>', html, re.S)
print(f'JSON-LD blocks: {len(schemas)}')
for s in schemas:
    try:
        d = json.loads(s); print(f'  @type: {d.get(\"@type\",\"?\")}')
    except: print('  INVALID JSON')
imgs = re.findall(r'<img[^>]*>', html)
no_alt = [i for i in imgs if 'alt=' not in i.lower() or 'alt=\"\"' in i.lower()]
print(f'Images: {len(imgs)} total, {len(no_alt)} missing alt')
# Security headers
import subprocess
hdrs = subprocess.run(['curl','-sI','-L','{url}'], capture_output=True, text=True).stdout
for h in ['strict-transport-security','content-security-policy','x-frame-options','x-content-type-options']:
    found = any(h in l.lower() for l in hdrs.split('\n'))
    print(f'{h}: {\"✅\" if found else \"❌ MISSING\"}')
"
```

5. Detect business type (SaaS, local, e-commerce, publisher, agency) from the fetched data

**Step 2: SERP Analysis via web_search (Brave Search API)**
```
# Check index coverage
web_search({ query: "site:{domain}", count: 10 })
→ Note total results count and which pages are indexed

# Check brand presence
web_search({ query: "\"{brand name}\"", count: 5 })
→ Note brand visibility, knowledge panels, SERP features

# Check target keyword rankings
web_search({ query: "{primary keyword}", count: 10 })
→ Note if site appears, position, competitors ranking above
```

Include SERP findings in the "Raw Data Collected" section of the report.

**Step 3: Lighthouse audit (performance + SEO + accessibility scores)**
```bash
skills/scripts/run-lighthouse.sh {url} /tmp/seo-lighthouse
```

**Step 4: Broken link scan**
```bash
skills/scripts/run-broken-links.sh {url} /tmp/seo-broken-links.txt
```

**Step 5: Accessibility audit (WCAG2AA)**
```bash
skills/scripts/run-accessibility.sh {url} /tmp/seo-accessibility.json
```

**Step 6: Generate sitemap from crawl (discover actual pages)**
```bash
skills/scripts/run-sitemap-gen.sh {url} /tmp/seo-sitemap-generated.xml
```
Compare discovered pages vs existing sitemap to find gaps.

**Step 7: Competitive Benchmarking (OPTIONAL — requires APIFY_API_TOKEN)**

If the `APIFY_API_TOKEN` is set in `~/.config/seo-skill/.env`, add competitive context:

```bash
# 7a: Your site's authority + backlinks + traffic
skills/scripts/run-apify-ahrefs.sh {domain} full us "" /tmp/seo-audit-ahrefs.json

# 7b: Your Semrush authority score
skills/scripts/run-apify-semrush-da.sh {domain} --preset authority --output /tmp/seo-audit-semrush.json

# 7c: Where you rank for target keywords
skills/scripts/run-apify-serp.sh "{primary keyword}" "{secondary keyword}" --country us --output /tmp/seo-audit-serp.json
```

This adds to the report:
- **Authority baseline**: DR, DA, backlinks, referring domains (where you stand today)
- **SERP reality check**: Your actual Google positions for target keywords
- **Competitor discovery**: Who Ahrefs identifies as your organic competitors

### Synthesis Rule for Full Audit
The final report MUST synthesize data from **all tools above**:
- **Content quality**: `web_fetch` rendered markdown (word count, readability, structure)
- **On-page SEO**: `curl` raw HTML (title, meta, canonical, H1, OG, schema)
- **Performance**: Lighthouse scores + CWV data (LCP, CLS, TBT)
- **Accessibility**: Lighthouse score + pa11y WCAG2AA errors
- **Broken links**: broken-link-checker findings
- **SERP presence**: `web_search` site: coverage + brand visibility
- **Sitemap health**: Existing sitemap (curl) vs generated sitemap (crawl) vs indexed pages (web_search)
- **Security**: Response headers from curl -sI
- **AI/GEO**: robots.txt AI crawler directives + llms.txt check

**Never rely on just one tool. Cross-reference data sources for every score.**

### 2. Site Crawl

Crawl up to 50 pages (adjust based on site size):

- Start from homepage
- Follow internal links
- For each page, extract: title, meta description, H1, canonical, schema, word count
- Track: redirect chains, broken links (4xx/5xx), duplicate titles/descriptions
- Respect robots.txt directives

**Crawl config:**
- Max depth: 4 levels from homepage
- Max pages: 50 (small site), 100 (medium), 200 (large)
- Skip: media files, PDFs, query-parameter variants

### 3. Analysis Categories

Evaluate each category. Read the respective sub-skill for detailed criteria:

| Category | Sub-Skill | Weight |
|----------|-----------|--------|
| Technical SEO | `skills/technical/seo-technical/SKILL.md` | 25% |
| Content Quality | `skills/content/seo-content/SKILL.md` | 25% |
| On-Page SEO | `skills/audits/seo-page/SKILL.md` | 20% |
| Schema Markup | `skills/technical/seo-schema/SKILL.md` | 10% |
| Performance (CWV) | `skills/technical/seo-technical/SKILL.md` (CWV section) | 10% |
| AI Search (GEO) | `skills/strategy/seo-geo/SKILL.md` | 10% |

### 4. Scoring

Calculate the overall SEO Health Score (0-100) using the weights above.

Each category is scored individually:
- 90-100: Excellent
- 70-89: Good
- 50-69: Needs Work
- 0-49: Critical Issues

## Output

### Audit Report Structure

Save as `research/seo/full-audit-{YYYY-MM-DD}.md`:

```markdown
# SEO Audit: {domain}
> Generated: {date} | Domain: seo | Project: {project}

## Executive Summary
{3-5 sentence overview of SEO health, biggest strength, top 3 priorities}

## SEO Health Score: XX/100

| Category         | Score  | Status |
|------------------|--------|--------|
| Technical        | XX/100 | ✅/⚠️/❌ |
| Content Quality  | XX/100 | ✅/⚠️/❌ |
| On-Page SEO      | XX/100 | ✅/⚠️/❌ |
| Schema           | XX/100 | ✅/⚠️/❌ |
| Performance      | XX/100 | ✅/⚠️/❌ |
| AI Search (GEO)  | XX/100 | ✅/⚠️/❌ |

## Raw Data Collected
### Page Status Codes
{table of URLs checked and their HTTP status codes}

### SEO Elements Extracted
{title tag with char count, meta desc with char count, H1 text, canonical URL, OG tags}

### Lighthouse Scores
| Category | Score |
|----------|-------|
| Performance | XX/100 |
| SEO | XX/100 |
| Accessibility | XX/100 |
| Best Practices | XX/100 |

### Core Web Vitals (from Lighthouse / PageSpeed Insights)
{LCP, CLS, INP/TBT values with pass/fail against thresholds}

### Broken Links
{count broken, list of broken URLs with status codes — from run-broken-links.sh}

### Schema Markup Found
{actual JSON-LD blocks or "none detected"}

### robots.txt
{full contents}

### Sitemap
{URL count, sample URLs, freshness of lastmod dates}

### SERP Analysis (via Brave Search)
- **Indexed pages**: `site:{domain}` → {count} results
- **Brand search**: `"{brand}"` → {visibility summary, SERP features}
- **Keyword rankings**: {target keyword} → {position, competitors}

---

## Critical Issues (fix immediately)
{list critical issues WITH evidence — cite the data above}

## High Priority (fix within 1 week)
{list high-priority issues WITH evidence}

## Medium Priority (fix within 1 month)
{list medium-priority issues}

## Low Priority (backlog)
{list low-priority issues}

## Action Plan
### Quick Wins (this week)
{actions under 2 hours with immediate impact}

### Strategic Investments (this quarter)
{longer-term actions for sustained growth}

## Recommendations
{actionable next steps with expected impact}
```

### Additional Output (if applicable)
- `research/seo/action-plan-{YYYY-MM-DD}.md` — standalone action plan
- Save screenshots to `projects/{project}/media/seo-screenshots/` if visual analysis performed

## Quality Gates

- NEVER recommend deprecated schema (HowTo, FAQ for non-gov/health)
- Flag sites with 30+ location pages (warning), 50+ (hard stop)
- Content minimums enforced per page type (see `references/quality-gates.md`)
- INP is the interaction metric — never reference FID

## State File Integration (Optional — used when called from `/seo_strategy`)

**Path:** `projects/{project}/research/seo/strategy-state.json`
**Schema:** `skills/references/strategy-state-schema.json`

### Write (after completing)
Write results to `phases.discover`:
```json
{
  "status": "complete",
  "completed_at": "{ISO datetime}",
  "baseline": {
    "indexed_pages": 42,
    "estimated_traffic": 1200,
    "domain_rating": 73,
    "authority_score": 45,
    "backlinks": 48879,
    "referring_domains": 4922,
    "lighthouse_scores": {"seo": 85, "performance": 72, "accessibility": 91, "best_practices": 88},
    "broken_links": 3,
    "sitemap_pages": 38,
    "crawled_pages": 42,
    "existing_h1s": ["...all H1s from crawl..."],
    "existing_titles": ["...all page titles..."],
    "existing_metas": ["...all meta descriptions..."],
    "schema_types": ["Product", "Organization"],
    "technical_issues": [{"issue": "missing canonical", "severity": "high", "page": "/products", "fix": "add canonical tag"}]
  },
  "tools_used": ["run-lighthouse.sh", "run-seo-crawl.sh", "run-apify-ahrefs.sh", "run-apify-semrush-da.sh"],
  "output_files": ["projects/{project}/research/seo/audit-{domain}-{date}.md"]
}
```

### Standalone Mode
If no `strategy-state.json` exists, run fully standalone. Do NOT create the state file — only `/seo_strategy` creates it.
