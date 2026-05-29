---
name: seo-competitor-pages
description: >
user-invocable: false
  Generate SEO-optimized competitor comparison and alternatives pages. Covers "X vs Y",
  "Alternatives to X", "Best [Category] Tools", and comparison table pages. Use when
  user says "comparison page", "alternatives page", "X vs Y", "competitor comparison",
  or "versus page".
---

# Competitor Comparison & Alternatives Pages

## Page Types

### 1. "X vs Y" Comparison
- Direct head-to-head comparison between two products/services
- Target keyword: "{Product A} vs {Product B}"
- Balanced, factual comparison with clear differentiators

### 2. "Alternatives to X"
- List of alternatives to a specific product/service
- Target keyword: "{Product} alternatives" or "alternatives to {Product}"
- Include the user's product as the recommended option (with justification)

### 3. "Best [Category] Tools"
- Category roundup comparing multiple solutions
- Target keyword: "best {category} tools {year}" or "top {category} software"
- Comprehensive evaluation criteria

### 4. Comparison Table Pages
- Feature-by-feature matrix
- Pricing comparison
- Use case-based recommendations

## Comparison Table Generation

### Data Collection (MANDATORY — use real data, never fabricate)

### Step 1: Discover competitors via web_search
```
web_search({ query: "{product} alternatives", count: 10 })
web_search({ query: "best {category} tools 2026", count: 10 })
web_search({ query: "{product A} vs {product B}", count: 5 })
```

### Step 2: Fetch competitor pages for real data
```
web_fetch({ url: "{competitor_pricing_page}", extractMode: "markdown" })
web_fetch({ url: "{competitor_features_page}", extractMode: "markdown" })
```

### Step 3: Verify claims
Every feature, price, and comparison point must come from a fetched page or search result.
Include "(source: {url}, verified {date})" for each data point.

## Data Accuracy Requirements
- **NEVER fabricate competitor data** — only use verifiable, publicly available information
- Cite sources: pricing pages, feature documentation, public reviews
- Include last-verified date for all data
- Flag any data that may be outdated

### Table Structure
```markdown
| Feature | Your Product | Competitor A | Competitor B |
|---------|-------------|--------------|--------------|
| Feature 1 | ✅ Yes | ✅ Yes | ❌ No |
| Feature 2 | ✅ Yes | ❌ No | ✅ Yes |
| Pricing | $X/mo | $Y/mo | $Z/mo |
| Free Trial | 14 days | 7 days | No |
```

## Schema Markup

Recommend for comparison pages:

### Product Schema
```json
{
  "@type": "Product",
  "name": "Product Name",
  "description": "Brief description",
  "review": {
    "@type": "Review",
    "author": { "@type": "Organization", "name": "Your Brand" },
    "reviewRating": { "@type": "Rating", "ratingValue": "X", "bestRating": "10" }
  }
}
```

### SoftwareApplication (for software comparisons)
### ItemList (for "best of" roundups)

## Keyword Targeting

### Comparison Intent Patterns
- "{A} vs {B}"
- "{A} vs {B} comparison"
- "{A} or {B}"
- "difference between {A} and {B}"
- "{A} compared to {B}"

### Alternatives Intent Patterns
- "{Product} alternatives"
- "alternatives to {Product}"
- "sites like {Product}"
- "apps like {Product}"
- "{Product} competitors"

### Title/H1 Formulas
- "{A} vs {B}: {year} Comparison [Feature/Price/Performance]"
- "Top {N} {Product} Alternatives in {year}"
- "Best {Category} Tools: {A} vs {B} vs {C}"

## Conversion-Optimized Layout

### CTA Placement
- Above comparison table: "Try {Your Product} free"
- After key differentiators: "See why teams choose {Your Product}"
- Bottom of page: "Start your free trial"
- Sticky CTA on scroll (optional)

### Social Proof Integration
- Customer testimonials relevant to the comparison point
- Usage statistics ("Trusted by X,000 teams")
- Awards and recognition
- Migration stories ("Switched from {Competitor}")

## Fairness Guidelines

**Critical: Ethical competitor representation**

1. **Accuracy** — never misrepresent competitor capabilities
2. **Currency** — use most recent publicly available data
3. **Balance** — acknowledge competitor strengths alongside weaknesses
4. **No FUD** — don't use fear, uncertainty, or doubt tactics
5. **Sourcing** — link to competitor's own documentation where possible
6. **Transparency** — disclose your affiliation clearly

## Internal Linking Strategy

- Link to your product/feature pages from comparison tables
- Link between related comparison pages ("See also: X vs Z")
- Link from blog posts that mention competitors
- Add comparison pages to main navigation or footer

## Output

### Deliverables
- Comparison page content (full markdown)
- Schema markup (JSON-LD)
- Keyword strategy with target terms
- Internal linking recommendations

### Save To
`projects/{project}/research/seo/competitor-pages-{date}.md`
