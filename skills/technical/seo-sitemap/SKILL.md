---
name: seo-sitemap
description: >
user-invocable: false
  XML sitemap validation, generation, and architecture analysis. Checks sitemap
  completeness, format, quality gates for location pages, and crawl efficiency.
  Use when user says "sitemap", "XML sitemap", "sitemap validation", or "sitemap generation".
---

# Sitemap Architecture Analysis

## Data Collection (MANDATORY — use ALL tools before scoring)

**Sitemap analysis requires comparing multiple data sources. Never score based on just one.**

### Tool 1: Fetch existing sitemap via curl
```bash
curl -sL "{url}/robots.txt" > /tmp/seo-sitemap-robots.txt
SITEMAP_URL=$(grep -i "sitemap:" /tmp/seo-sitemap-robots.txt | head -1 | awk '{print $2}' | tr -d '\r')
[ -z "$SITEMAP_URL" ] && SITEMAP_URL="{url}/sitemap.xml"
curl -sL "$SITEMAP_URL" > /tmp/seo-sitemap-existing.xml
echo "Existing sitemap URLs: $(grep -c '<loc>' /tmp/seo-sitemap-existing.xml)"
```

### Tool 2: Generate sitemap from crawl (discover actual pages)
```bash
skills/scripts/run-sitemap-gen.sh {url} /tmp/seo-sitemap-generated.xml
```
Compare generated (what exists) vs existing (what's declared) to find gaps.

### Tool 3: Check index coverage via web_search (Brave)
```
web_search({ query: "site:{domain}", count: 10 })
```
Compare indexed pages vs sitemap pages vs crawled pages — three-way comparison.

### Tool 4: Validate sitemap URLs for broken links
```bash
skills/scripts/run-broken-links.sh {url} /tmp/seo-sitemap-broken.txt
```
Any sitemap URL returning 404/5xx is a critical issue.

### Tool 5: Fetch rendered content via web_fetch (spot-check pages)
```
web_fetch({ url: "{sample_page_from_sitemap}", extractMode: "markdown" })
```
Spot-check 3-5 pages from the sitemap for thin content (below word count minimums).

### Synthesis Rule
- **Completeness**: Compare crawled pages (Tool 2) vs existing sitemap (Tool 1) vs indexed (Tool 3)
- **Health**: Broken links (Tool 4) + status code checks
- **Quality**: Content spot-checks (Tool 5) for thin/duplicate content
- **Format**: XML validation from existing sitemap (Tool 1)

## Validation Checks

### Format Validation
- Valid XML syntax
- Uses `<urlset>` with correct namespace (`http://www.sitemaps.org/schemas/sitemap/0.9`)
- Each `<url>` has a `<loc>` element with absolute URL
- Optional: `<lastmod>`, `<changefreq>`, `<priority>`
- `<lastmod>` uses W3C Datetime format (YYYY-MM-DD or full ISO 8601)
- Maximum 50,000 URLs per sitemap file
- Maximum 50MB uncompressed per file
- Sitemap index for sites with multiple sitemaps

### Completeness Checks

**Use sitemap-generator-cli to discover what pages actually exist:**
```bash
skills/scripts/run-sitemap-gen.sh {url} /tmp/seo-sitemap-generated.xml
```
Compare the generated sitemap (discovered pages) against the existing sitemap to find missing/extra pages.

- All important pages included (compare against crawled pages)
- No 404/5xx URLs in sitemap
- No noindex pages in sitemap (contradiction)
- No non-canonical URLs in sitemap
- No redirect URLs in sitemap (should point to final destination)
- No blocked-by-robots.txt URLs in sitemap

### robots.txt Integration
- Sitemap referenced in robots.txt: `Sitemap: https://example.com/sitemap.xml`
- If sitemap index, that URL in robots.txt (not individual sitemaps)

## Quality Gates for Location Pages

### Warning Level (30+ pages)
- ⚠️ **WARNING** at 30+ location pages in sitemap
- Enforce 60%+ unique content per page
- Content must include unique local information, location-specific services, local team info, genuine local testimonials

### Hard Stop (50+ pages)
- 🛑 **HARD STOP** at 50+ location pages
- Require explicit user justification
- Must demonstrate legitimate business presence, unique content strategy, local signals (Google Business Profile, local reviews)

### Why This Matters
Google's doorway page algorithm penalizes programmatic location pages with thin/duplicate content. Signs: only city/state name changed, no unique local info, no local business signals, keyword-stuffed URLs.

## Safe vs. Risky Pages in Sitemap

### Safe at Scale ✅
| Page Type | Why Safe |
|-----------|----------|
| Integration pages | Real technical content |
| Template/tool pages | Unique functionality |
| Glossary pages | 200+ word unique definitions |
| Product pages | Unique specs, images, reviews |
| User profile pages | User-generated unique content |

### Penalty Risk ❌
| Page Type | Why Risky |
|-----------|-----------|
| Location pages with only city swapped | Duplicate/doorway pages |
| "Best [tool] for [industry]" | Often thin content |
| "[Competitor] alternative" | Requires genuine comparison data |
| AI-generated mass content | No unique value |

## Sitemap Generation

When generating a new sitemap, follow this format:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://example.com/</loc>
    <lastmod>2026-02-16</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <!-- Additional URLs -->
</urlset>
```

### Priority Guidelines
| Page Type | Priority |
|-----------|----------|
| Homepage | 1.0 |
| Core service/product pages | 0.8 |
| Blog posts, articles | 0.6 |
| Category/tag pages | 0.5 |
| Utility pages (privacy, terms) | 0.3 |

## Output

### Sitemap Report
```markdown
## Sitemap Validation
| Check | Status | Details |
|-------|--------|---------|
| XML valid | ✅/❌ | {details} |
| Referenced in robots.txt | ✅/❌ | {details} |
| URL count | {count} | Max 50k per file |
| No 404s | ✅/❌ | {count} broken |
| No noindex conflicts | ✅/❌ | {count} conflicts |
| No redirect URLs | ✅/❌ | {count} redirects |

## Quality Gate Warnings
{Any location page or programmatic page warnings}

## Missing Pages
{Important pages not in sitemap}

## Extra Pages (should remove)
{Pages in sitemap that shouldn't be}

## Generated Sitemap (if requested)
{XML output}
```
