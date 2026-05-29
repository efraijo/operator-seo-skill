---
name: seo-hreflang
description: >
user-invocable: false
  Hreflang and international SEO audit, validation, and generation. Covers multi-language
  and multi-region implementations, validation checks, common mistakes, and sitemap
  generation with hreflang. Use when user says "hreflang", "international SEO",
  "multi-language", "multi-region", or "language tags".
---

# Hreflang & International SEO

## Validation Checks

### Required Rules
1. **Self-referencing tags** — every page MUST include an hreflang tag pointing to itself
2. **Return tags** — if page A links to page B via hreflang, page B MUST link back to page A
3. **x-default tag** — include for the fallback/default language version
4. **Language codes** — ISO 639-1 (e.g., `en`, `fr`, `de`, `ja`)
5. **Region codes** — ISO 3166-1 Alpha 2 (e.g., `en-US`, `en-GB`, `fr-CA`)
6. **Canonical alignment** — canonical URL must match the hreflang URL for that language
7. **Protocol consistency** — all hreflang URLs must use the same protocol (https)
8. **Absolute URLs** — hreflang href values must be absolute URLs, not relative
9. **Cross-domain support** — hreflang can point to different domains (e.g., example.de, example.fr)

### Common Mistakes and Fixes

| Mistake | Fix |
|---------|-----|
| Missing self-referencing tag | Add hreflang pointing to the current page's own URL |
| Missing return tags | Ensure bidirectional linking between all language versions |
| Using incorrect language codes | Use ISO 639-1 codes (e.g., `zh` not `chinese`) |
| Using country codes alone | Always include language (e.g., `en-US` not just `US`) |
| Mixing http and https | Use consistent protocol across all hreflang URLs |
| Relative URLs | Convert all to absolute URLs |
| Canonical pointing to different language | Canonical should self-reference within each language |
| Missing x-default | Add x-default pointing to the most appropriate fallback |

## Implementation Methods

### Method 1: HTML Link Tags
```html
<link rel="alternate" hreflang="en-US" href="https://example.com/page" />
<link rel="alternate" hreflang="fr-FR" href="https://example.com/fr/page" />
<link rel="alternate" hreflang="x-default" href="https://example.com/page" />
```
**Pros**: Easy to implement, visible in source code
**Cons**: Adds to page HTML size, must be in `<head>`

### Method 2: HTTP Headers
```
Link: <https://example.com/page>; rel="alternate"; hreflang="en-US",
      <https://example.com/fr/page>; rel="alternate"; hreflang="fr-FR"
```
**Pros**: Works for non-HTML resources (PDFs)
**Cons**: Harder to audit, server configuration required

### Method 3: XML Sitemap
```xml
<url>
  <loc>https://example.com/page</loc>
  <xhtml:link rel="alternate" hreflang="en-US" href="https://example.com/page" />
  <xhtml:link rel="alternate" hreflang="fr-FR" href="https://example.com/fr/page" />
  <xhtml:link rel="alternate" hreflang="x-default" href="https://example.com/page" />
</url>
```
**Pros**: Centralized management, no page HTML changes
**Cons**: Slower discovery by search engines

**Recommendation**: Use HTML link tags for small sites (<100 pages), XML sitemap for large sites.

## Hreflang Generation Process

1. Identify all language/region versions of the site
2. Map equivalent pages across languages
3. Generate hreflang tags with self-referencing and return tags
4. Include x-default for the primary/fallback version
5. Validate all URLs are accessible and return 200
6. Check canonical alignment for each language version

## Output

### Hreflang Validation Report
```markdown
## Validation Results
| Check | Status | Details |
|-------|--------|---------|
| Self-referencing tags | ✅/❌ | {count} missing |
| Return tags | ✅/❌ | {count} missing returns |
| x-default present | ✅/❌ | {details} |
| Language codes valid | ✅/❌ | {invalid codes} |
| Protocol consistency | ✅/❌ | {mixed protocols} |
| Canonical alignment | ✅/❌ | {conflicts} |
| All URLs accessible | ✅/❌ | {broken URLs} |

## Issues Found
{prioritized list of issues with fixes}

## Generated Hreflang Tags
{ready-to-paste HTML or sitemap XML}

## Recommendations
{actionable improvements}
```
