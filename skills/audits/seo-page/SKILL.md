---
name: seo-page
description: >
user-invocable: false
  Deep single-page SEO analysis covering on-page elements, content quality,
  technical meta tags, schema, images, and performance. Use when user says
  "analyze this page", "check page SEO", or provides a single URL for review.
---

# Single Page Analysis

## What to Analyze

### On-Page SEO
- Title tag: 50-60 characters, includes primary keyword, unique
- Meta description: 150-160 characters, compelling, includes keyword
- H1: exactly one, matches page intent, includes keyword
- H2-H6: logical hierarchy (no skipped levels), descriptive
- URL: short, descriptive, hyphenated, no parameters
- Internal links: sufficient, relevant anchor text, no orphan pages
- External links: to authoritative sources, reasonable count

### Content Quality
- Word count vs page type minimums (see `skills/orchestrator/seo-orchestrator/references/quality-gates.md`)
- Readability: Flesch Reading Ease score, grade level
- Keyword density: natural (1-3%), semantic variations present
- E-E-A-T signals: author bio, credentials, first-hand experience markers
- Content freshness: publication date, last updated date

### Technical Elements
- Canonical tag: present, self-referencing or correct
- Meta robots: index/follow unless intentionally blocked
- Open Graph: og:title, og:description, og:image, og:url
- Twitter Card: twitter:card, twitter:title, twitter:description
- Hreflang: if multi-language, correct implementation

### Schema Markup
- Detect all types (JSON-LD preferred)
- Validate required properties
- Identify missing opportunities
- NEVER recommend HowTo (deprecated) or FAQ (restricted to gov/health)

### Images
- Alt text: present, descriptive, includes keywords where natural
- File size: flag >200KB (warning), >500KB (critical)
- Format: recommend WebP/AVIF over JPEG/PNG
- Dimensions: width/height set for CLS prevention
- Lazy loading: loading="lazy" on below-fold images

### Core Web Vitals (reference only — not measurable from HTML alone)
- Flag potential LCP issues (huge hero images, render-blocking resources)
- Flag potential INP issues (heavy JS, no async/defer)
- Flag potential CLS issues (missing image dimensions, injected content)

## Process (MANDATORY — follow ALL steps, use ALL tools)

**The final report must synthesize data from multiple tools — never rely on just one.**

### Step 1a: Fetch rendered content via web_fetch (Firecrawl)
```
web_fetch({ url: "{url}", extractMode: "markdown" })
```
Save the markdown for content quality, readability, and word count analysis.

### Step 1b: Fetch raw HTML via curl (for SEO meta elements)
```bash
curl -sL -A "Mozilla/5.0 (compatible; SEOBot/1.0)" "{url}" > /tmp/seo-page.html
```

### Step 1c: Run Lighthouse for page-level scores
```bash
skills/scripts/run-lighthouse.sh {url} /tmp/seo-lighthouse
```
Captures: Performance, SEO, Accessibility, Best Practices scores + CWV data.

### Step 1d: Check how the page appears in search results
```
web_search({ query: "site:{domain} {page path or title}", count: 5 })
```
Check if the page is indexed and how it appears in SERPs.

### Step 2: Extract SEO elements from raw HTML
```bash
python3 -c "
import re, sys
html = open('/tmp/seo-page.html').read()
# Title
t = re.search(r'<title[^>]*>(.*?)</title>', html, re.S)
print(f'TITLE: {t.group(1).strip() if t else \"MISSING\"} ({len(t.group(1).strip()) if t else 0} chars)')
# Meta description
m = re.search(r'<meta[^>]+name=[\"\\']description[\"\\'][^>]+content=[\"\\']([^\"\\'>]*)', html, re.I)
print(f'META DESC: {m.group(1)[:80] if m else \"MISSING\"}... ({len(m.group(1)) if m else 0} chars)')
# Canonical
c = re.search(r'<link[^>]+rel=[\"\\']canonical[\"\\'][^>]+href=[\"\\']([^\"\\'>]*)', html, re.I)
print(f'CANONICAL: {c.group(1) if c else \"MISSING\"}')
# H1
h1s = re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.S)
print(f'H1 COUNT: {len(h1s)}')
for i, h in enumerate(h1s): print(f'  H1[{i}]: {re.sub(\"<[^>]+>\",\"\",h).strip()[:80]}')
# Schema
schemas = re.findall(r'<script[^>]+type=[\"\\']application/ld\\+json[\"\\'][^>]*>(.*?)</script>', html, re.S)
print(f'JSON-LD BLOCKS: {len(schemas)}')
for s in schemas:
    import json
    try:
        d = json.loads(s)
        print(f'  @type: {d.get(\"@type\",\"unknown\")}')
    except: print(f'  INVALID JSON-LD')
# OG tags
for tag in ['og:title','og:description','og:image','og:url']:
    og = re.search(rf'<meta[^>]+property=[\"\\']'+tag+r'[\"\\'][^>]+content=[\"\\']([^\"\\'>]*)', html, re.I)
    print(f'{tag}: {\"✅ \" + og.group(1)[:60] if og else \"❌ MISSING\"}')
# Images without alt
imgs = re.findall(r'<img[^>]*>', html)
no_alt = [i for i in imgs if 'alt=' not in i.lower() or 'alt=\"\"' in i.lower()]
print(f'IMAGES: {len(imgs)} total, {len(no_alt)} missing alt text')
"
```

### Step 3: Synthesize data from ALL tools
Score each category by cross-referencing data from **all sources**:
- **Content quality**: Use `web_fetch` markdown (word count, readability, structure)
- **On-page SEO**: Use `curl` raw HTML (title, meta, canonical, H1, OG tags from Step 2)
- **Performance**: Use Lighthouse scores + CWV data (from Step 1c)
- **Accessibility**: Use Lighthouse accessibility score (from Step 1c)
- **SERP presence**: Use `web_search` results (from Step 1d)
- **Schema**: Use JSON-LD extraction from Step 2

**Every score MUST cite which tool provided the evidence.**

### Step 4: Check key internal links for 404s
```bash
for path in /blog /guides /about /pricing /contact /docs; do
  code=\$(curl -sL -o /dev/null -w "%{http_code}" "{base_url}\${path}")
  echo "\${path}: \${code}"
done
```

### Step 5: Produce the Page Score Card with evidence citations
Every score line must reference specific findings:
```markdown
On-Page SEO: 85/100 — Title 47 chars ✅, Meta desc 155 chars ✅, H1 single ✅, canonical MISSING ❌
```

### Step 6: List issues by priority with specific recommendations

## Output

### Page Score Card
```
Overall Score: XX/100

On-Page SEO:     XX/100  ████████░░
Content Quality: XX/100  ██████████
Technical:       XX/100  ███████░░░
Schema:          XX/100  █████░░░░░
Images:          XX/100  ████████░░
```

### Issues Found
Organized by priority: Critical → High → Medium → Low

### Recommendations
Specific, actionable improvements with expected impact

### Schema Suggestions
Ready-to-use JSON-LD code for detected opportunities
