---
name: seo-images
description: >
user-invocable: false
  Image SEO optimization — alt text audit, file size analysis, format recommendations,
  lazy loading, CLS prevention, and accessibility. Use when user says "image SEO",
  "alt text audit", "image optimization", or "image performance".
---

# Image SEO Analysis

## What to Analyze

### Alt Text
- **Required on**: all non-decorative images
- **Length**: 10-125 characters
- **Content**: describe the image, not "image" or filename
- **Keywords**: include naturally where relevant
- **Decorative images**: use `alt=""` or `role="presentation"`

#### Good Examples
- "Professional plumber repairing kitchen sink faucet"
- "Red 2024 Toyota Camry sedan front view"
- "Team meeting in modern office conference room"

#### Bad Examples
- "image.jpg" (filename, not description)
- "plumber plumbing plumber services" (keyword stuffing)
- "Click here" (not descriptive)

### File Size
| Threshold | Status | Action |
|-----------|--------|--------|
| <100KB | ✅ Good | None needed |
| 100-200KB | ⚠️ Warning | Consider optimization |
| 200-500KB | ❌ High | Compress or resize |
| >500KB | 🛑 Critical | Must optimize — significant CWV impact |

### Format Recommendations
| Current Format | Recommended | Savings |
|---------------|-------------|---------|
| JPEG | WebP | ~25-35% smaller |
| PNG | WebP (lossy) or AVIF | ~40-60% smaller |
| GIF (animated) | WebP (animated) or MP4 | ~50-80% smaller |
| SVG | Keep SVG | Already optimal for vectors |

### Dimensions & CLS
- `width` and `height` attributes MUST be set on `<img>` tags
- Missing dimensions cause Cumulative Layout Shift (CLS)
- Use CSS `aspect-ratio` as an alternative to explicit dimensions
- Responsive images: use `srcset` and `sizes` attributes

### Lazy Loading
- `loading="lazy"` on all below-fold images
- Do NOT lazy-load above-fold images (LCP candidate)
- Hero images should use `loading="eager"` or `fetchpriority="high"`

### Responsive Images
- Use `srcset` for multiple resolutions
- Use `<picture>` element for art direction
- Serve appropriately sized images (don't serve 2000px on mobile)

## Process

1. Parse page HTML to extract all `<img>` tags
2. For each image, check: alt text, dimensions, loading attribute, format
3. Estimate file sizes where possible (from `Content-Length` headers)
4. Flag issues by severity
5. Generate recommendations with specific fixes

## Output

### Image SEO Score: XX/100

### Issues Summary
| Issue Type | Count | Severity |
|------------|-------|----------|
| Missing alt text | X | Critical |
| Empty alt on non-decorative | X | High |
| Missing dimensions | X | High |
| Large file size (>200KB) | X | Medium |
| Non-optimal format | X | Low |
| Missing lazy loading | X | Low |

### Image Audit Table
| Image | Alt Text | Size | Format | Dimensions | Lazy | Issues |
|-------|----------|------|--------|------------|------|--------|

### Recommendations
Specific, actionable improvements with expected CWV impact
