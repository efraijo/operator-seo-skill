---
name: seo-technical
description: >
user-invocable: false
  Technical SEO audit across 9 categories: crawlability, indexability, security,
  URL structure, mobile, Core Web Vitals, structured data, JavaScript rendering,
  and IndexNow. Use when user says "technical SEO", "crawl issues", "robots.txt",
  "Core Web Vitals", "site speed", or "security headers".
---

# Technical SEO Audit

## Data Collection (MANDATORY — run ALL tools before scoring)

**A technical SEO audit requires data from multiple tools. Never score a category without evidence.**

### Tool 1: Lighthouse CLI (performance + SEO + accessibility + best practices)
```bash
skills/scripts/run-lighthouse.sh {url} /tmp/seo-lighthouse
```
Provides: Performance score, SEO score, Accessibility score, CWV data (LCP, CLS, TBT), SEO audit failures.

### Tool 2: Broken link scan
```bash
skills/scripts/run-broken-links.sh {url} /tmp/seo-broken-links.txt
```
Provides: Broken internal links count, list of 404 URLs.

### Tool 3: Accessibility audit (pa11y — WCAG2AA)
```bash
skills/scripts/run-accessibility.sh {url} /tmp/seo-accessibility.json
```
Provides: WCAG2AA errors, warnings, specific failing elements.

### Tool 4: Raw HTML via curl (meta elements, security headers)
```bash
curl -sL -A "Mozilla/5.0 (compatible; SEOBot/1.0)" "{url}" > /tmp/seo-tech-page.html
curl -sI -L "{url}" > /tmp/seo-tech-headers.txt
curl -sL "{url}/robots.txt" > /tmp/seo-tech-robots.txt
curl -sL "{url}/sitemap.xml" > /tmp/seo-tech-sitemap.xml
```
Provides: Title/canonical/schema in HTML, security headers, robots.txt directives, sitemap data.

### Tool 5: Rendered content via web_fetch (JS rendering check)
```
web_fetch({ url: "{url}", extractMode: "markdown" })
```
Compare `web_fetch` output (JS-rendered) vs raw HTML content to detect JS rendering issues.

### Tool 6: Index coverage via web_search (Brave)
```
web_search({ query: "site:{domain}", count: 10 })
```
Provides: Indexed page count, which pages are discoverable in search.

### Synthesis Rule
Map each tool's output to the scoring categories below:
- **Crawlability**: robots.txt (curl) + sitemap (curl) + broken links (blc) + index check (web_search)
- **Indexability**: raw HTML canonical/noindex (curl) + web_search site: results
- **Security**: response headers (curl -sI)
- **Mobile**: Lighthouse mobile scores
- **Core Web Vitals**: Lighthouse CWV data + PageSpeed API
- **JS Rendering**: web_fetch vs curl content comparison
- **Accessibility**: Lighthouse + pa11y

## Categories

### 1. Crawlability
- robots.txt: exists, valid, not blocking important resources
- XML sitemap: exists, referenced in robots.txt, valid format
- Noindex tags: intentional vs accidental
- Crawl depth: important pages within 3 clicks of homepage
- JavaScript rendering: check if critical content requires JS execution
- Crawl budget: for large sites (>10k pages), efficiency matters

#### AI Crawler Management

Known AI crawlers and their robots.txt tokens:

| Crawler | Company | Token | Purpose |
|---------|---------|-------|---------|
| GPTBot | OpenAI | `GPTBot` | Model training |
| ChatGPT-User | OpenAI | `ChatGPT-User` | Real-time browsing |
| ClaudeBot | Anthropic | `ClaudeBot` | Model training |
| PerplexityBot | Perplexity | `PerplexityBot` | Search index + training |
| Bytespider | ByteDance | `Bytespider` | Model training |
| Google-Extended | Google | `Google-Extended` | Gemini training (NOT search) |
| CCBot | Common Crawl | `CCBot` | Open dataset |

**Key distinctions:**
- Blocking `Google-Extended` prevents Gemini training but does NOT affect Google Search indexing or AI Overviews
- Blocking `GPTBot` prevents OpenAI training but does NOT prevent ChatGPT from citing content via `ChatGPT-User`
- Consider AI visibility strategy before blocking — cross-reference `skills/strategy/seo-geo/SKILL.md`

### 2. Indexability
- Canonical tags: self-referencing, no conflicts with noindex
- Duplicate content: near-duplicates, parameter URLs, www vs non-www
- Thin content: pages below minimum word counts per type
- Pagination: rel=next/prev or load-more pattern
- Hreflang: correct for multi-language/multi-region sites
- Index bloat: unnecessary pages consuming crawl budget

### 3. Security
- HTTPS: enforced, valid SSL certificate, no mixed content
- Security headers: Content-Security-Policy, Strict-Transport-Security, X-Frame-Options, X-Content-Type-Options, Referrer-Policy
- HSTS preload: check preload list inclusion for high-security sites

### 4. URL Structure
- Clean URLs: descriptive, hyphenated, no query parameters for content
- Hierarchy: logical folder structure reflecting site architecture
- Redirects: no chains (max 1 hop), 301 for permanent moves
- URL length: flag >100 characters
- Trailing slashes: consistent usage

### 5. Mobile Optimization
- Responsive design: viewport meta tag, responsive CSS
- Touch targets: minimum 48x48px with 8px spacing
- Font size: minimum 16px base
- No horizontal scroll
- Mobile-first indexing: Google indexes mobile version exclusively (100% complete since July 5, 2024)

### 6. Core Web Vitals
- **LCP** (Largest Contentful Paint): target <2.5s
- **INP** (Interaction to Next Paint): target <200ms
  - INP replaced FID on March 12, 2024. FID was fully removed from all Chrome tools on September 9, 2024. Do NOT reference FID.
- **CLS** (Cumulative Layout Shift): target <0.1
- Evaluation uses 75th percentile of real user data

**MANDATORY: Fetch real CWV data.** Do NOT estimate or guess performance scores.

**Option A: Lighthouse CLI (preferred — most detailed, includes SEO audit)**
```bash
skills/scripts/run-lighthouse.sh {url} /tmp/seo-lighthouse
```
Returns: Performance, SEO, Accessibility, Best Practices scores + CWV data + SEO audit failures.

**Option B: PageSpeed Insights API (lighter, no Chrome needed)**
```bash
# Fetch PageSpeed Insights (free, no API key required for basic usage)
curl -s "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url={url}&strategy=mobile&category=performance" > /tmp/psi-result.json

# Extract key metrics
python3 -c "
import json
d = json.load(open('/tmp/psi-result.json'))
lr = d.get('lighthouseResult', {})
audits = lr.get('audits', {})
score = lr.get('categories', {}).get('performance', {}).get('score', 'N/A')
print(f'Performance Score: {int(score*100) if isinstance(score, (int,float)) else score}/100')
for key in ['largest-contentful-paint', 'cumulative-layout-shift', 'total-blocking-time', 'speed-index']:
    a = audits.get(key, {})
    print(f'{a.get(\"title\",key)}: {a.get(\"displayValue\",\"N/A\")} (score: {a.get(\"score\",\"N/A\")})')
"
```
If the API call fails, state "CWV: API unavailable — scores not measured" and do NOT assign a Performance score.

### 7. Structured Data
- Detection: JSON-LD (preferred), Microdata, RDFa
- Validation against Google's supported types
- See `skills/technical/seo-schema/SKILL.md` for full analysis

### 8. JavaScript Rendering
- Check if content visible in initial HTML vs requires JS
- Identify CSR vs SSR
- Flag SPA frameworks (React, Vue, Angular) that may cause indexing issues
- Canonical conflicts: if raw HTML and JS-rendered canonical differ, Google may use either
- noindex with JS: if raw HTML has noindex but JS removes it, Google may still honor the noindex
- Non-200 status codes: Google does NOT render JS on non-200 pages
- Best practice: serve critical SEO elements in initial server-rendered HTML

### 9. IndexNow Protocol
- Check if site supports IndexNow for Bing, Yandex, Naver
- Recommend implementation for faster indexing on non-Google engines

## Output

### Technical Score: XX/100

### Category Breakdown
| Category | Status | Score |
|----------|--------|-------|
| Crawlability | ✅/⚠️/❌ | XX/100 |
| Indexability | ✅/⚠️/❌ | XX/100 |
| Security | ✅/⚠️/❌ | XX/100 |
| URL Structure | ✅/⚠️/❌ | XX/100 |
| Mobile | ✅/⚠️/❌ | XX/100 |
| Core Web Vitals | ✅/⚠️/❌ | XX/100 |
| Structured Data | ✅/⚠️/❌ | XX/100 |
| JS Rendering | ✅/⚠️/❌ | XX/100 |

### Critical Issues (fix immediately)
### High Priority (fix within 1 week)
### Medium Priority (fix within 1 month)
### Low Priority (backlog)
