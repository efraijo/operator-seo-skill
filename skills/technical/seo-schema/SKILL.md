---
name: seo-schema
description: >
user-invocable: false
  Schema.org structured data detection, validation, and generation. Analyzes existing
  markup, identifies missing opportunities, and generates ready-to-use JSON-LD.
  Use when user says "schema", "structured data", "JSON-LD", "rich results",
  or "markup validation".
---

# Schema Markup Analysis

## Critical Rules

1. **NEVER recommend HowTo schema** — deprecated by Google, no longer generates rich results
2. **NEVER recommend FAQ schema** for non-government/health sites — restricted since August 2023
3. **Prefer JSON-LD** over Microdata or RDFa — Google's recommended format
4. **Validate against Google's supported types** — not all schema.org types generate rich results

## Analysis Process

### 1. Detection (MANDATORY: extract and display actual markup)

First, fetch the page and extract all structured data:
```bash
curl -sL -A "Mozilla/5.0" "{url}" > /tmp/schema-page.html
python3 -c "
import re, json
html = open('/tmp/schema-page.html').read()
blocks = re.findall(r'<script[^>]+type=[\"\\']application/ld\+json[\"\\'][^>]*>(.*?)</script>', html, re.S)
print(f'Found {len(blocks)} JSON-LD block(s)')
for i, b in enumerate(blocks):
    try:
        d = json.loads(b)
        print(f'\n--- Block {i+1} ---')
        print(json.dumps(d, indent=2)[:500])
        if len(json.dumps(d)) > 500: print('...(truncated)')
    except Exception as e:
        print(f'\n--- Block {i+1}: INVALID JSON ---')
        print(f'Error: {e}')
        print(b[:200])
# Check for Microdata
md = re.findall(r'itemtype=[\"\\']([^\"\\'>]+)', html)
if md: print(f'\nMicrodata types: {set(md)}')
# Check for RDFa
rdfa = re.findall(r'typeof=[\"\\']([^\"\\'>]+)', html)
if rdfa: print(f'\nRDFa types: {set(rdfa)}')
"
```

**You MUST show the actual JSON-LD content** in your report. Do not just list types — show the markup.

- Scan for existing JSON-LD `<script type="application/ld+json">`
- Check for Microdata attributes (`itemscope`, `itemtype`, `itemprop`)
- Check for RDFa attributes (`vocab`, `typeof`, `property`)
- Identify all schema types currently implemented

### 2. Validation
For each detected schema block:
- [ ] Valid JSON syntax (no parsing errors)
- [ ] Required properties present per Google's documentation
- [ ] No deprecated types (HowTo, FAQ for non-gov/health)
- [ ] URLs are absolute, not relative
- [ ] Image URLs are valid and accessible
- [ ] Date formats are ISO 8601
- [ ] No conflicting markup (e.g., multiple Organization schemas with different data)

### 3. Missing Opportunities
Recommend schema types based on page content:

| Page Type | Recommended Schema | Priority |
|-----------|--------------------|----------|
| Homepage | Organization, WebSite, SearchAction | High |
| Product page | Product, Offer, AggregateRating | Critical |
| Article/Blog | Article, BreadcrumbList, Person (author) | High |
| Service page | Service, Organization | Medium |
| Local business | LocalBusiness, PostalAddress, GeoCoordinates | Critical |
| Event page | Event, Offer | High |
| Review page | Review, AggregateRating | Medium |
| Course page | Course, CourseInstance | Medium |
| Recipe page | Recipe, NutritionInformation | High |
| Video page | VideoObject, Clip | High |
| Profile page | ProfilePage, Person | Medium |
| E-commerce category | ItemList, BreadcrumbList | Medium |
| Software page | SoftwareApplication, Offer | Medium |

### 4. JSON-LD Generation
Generate ready-to-use JSON-LD for identified opportunities. Use templates from `skills/technical/seo-schema/templates.json` as starting points.

## Common Schema Types to Recommend

### Always Recommend (if applicable)
- **Organization** — company info, logo, social profiles
- **WebSite** — site name, search action
- **BreadcrumbList** — navigation path
- **Article** — blog posts, news articles
- **Product** — e-commerce products with offers
- **LocalBusiness** — physical locations with hours, address
- **Person** — author profiles (E-E-A-T signal)

### Conditionally Recommend
- **VideoObject** — pages with embedded video
- **Event** — event listings
- **SoftwareApplication** — app/tool pages
- **ProfilePage** — author/team member pages
- **ProductGroup** — product variants (size, color)

### NEVER Recommend
- **HowTo** — deprecated, no rich results
- **FAQ** — restricted to government and health authority sites only

## Output

### Schema Report
```markdown
## Current Schema Detected
{list of found schema types with validation status}

## Validation Issues
{list of issues with specific fixes}

## Missing Opportunities
{recommended schema types with priority and expected rich result}

## Generated JSON-LD
{ready-to-paste code blocks for each recommended schema}
```
