---
name: seo-programmatic
description: >
user-invocable: false
  Programmatic SEO analysis and planning for pages generated at scale. Covers data
  source assessment, template planning, thin content safeguards, canonical strategy,
  and index bloat prevention. Use when user says "programmatic SEO", "scaled content",
  "template pages", "location pages at scale", or "automated page generation".
---

# Programmatic SEO Analysis

## What is Programmatic SEO?

Creating pages at scale using templates + data sources. Examples: integration pages, location pages, glossary entries, product comparison pages.

**Critical**: Google's Scaled Content Abuse policy (March 2024) actively penalizes low-quality programmatic content. Every programmatic page must provide genuine unique value.

## Analysis Framework

### 1. Data Source Assessment
- What data powers the pages?
- Is the data unique, proprietary, or publicly available?
- How frequently is the data updated?
- Data quality: completeness, accuracy, freshness

### 2. Template Engine Planning
- Template structure and components
- Dynamic vs static content ratio
- Content enrichment strategy (beyond just data substitution)
- Template variations by page type

### 3. URL Pattern Strategy
- Clean, descriptive URL patterns
- Logical hierarchy reflecting content organization
- No excessive nesting (max 3 levels)
- Avoid query parameters for indexable content

### 4. Internal Linking Automation
- Cross-linking between related programmatic pages
- Hub pages linking to all child pages
- Breadcrumb navigation
- Related content suggestions

## Thin Content Safeguards

### Quality Gates

#### Warning Level (⚠️)
- Pages generated without human content review
- Unique content below 40% per page
- No local/specific information beyond template variables
- Word count below page type minimums

#### Hard Stop (🛑)
- 50+ location pages without demonstrated business presence
- Unique content below 20% per page
- No content review process documented
- Pages that are just city/state name swaps

### Uniqueness Calculation
```
Unique Content % = (Unique words on page / Total words on page) × 100
```

Template boilerplate (headers, footers, navigation, CTAs) should be excluded from the calculation. Focus on the main content area.

### Safe vs Risky Programmatic Pages

#### Safe at Scale ✅
| Page Type | Why Safe | Min Requirements |
|-----------|----------|------------------|
| Integration pages | Real setup docs, unique technical content | 500+ words, screenshots |
| Template/tool pages | Downloadable assets, unique functionality | Functional tool + description |
| Glossary pages | Educational, self-contained | 200+ word unique definitions |
| Product pages | Unique specs, images, reviews | Unique description + media |
| User profile pages | User-generated unique content | Genuine user data |

#### Penalty Risk ❌
| Page Type | Why Risky | Mitigation |
|-----------|-----------|------------|
| Location pages (city swap only) | Duplicate/doorway pages | 60%+ unique local content |
| "Best [tool] for [industry]" | Often thin | Genuine industry-specific analysis |
| "[Competitor] alternative" | Requires real data | Actual feature comparison |
| AI-generated mass content | No unique value | Human review + enrichment |

## Canonical Strategy
- Self-referencing canonical on every programmatic page
- No canonical pointing to a "parent" page (defeats the purpose)
- Parameter URLs canonicalize to clean URL
- Pagination: each page self-canonicalizes

## Sitemap Integration
- Include all programmatic pages in sitemap
- Use sitemap index for large sets
- Group by type (location sitemap, product sitemap, etc.)
- Monitor index coverage in Google Search Console

## Index Bloat Prevention
- Noindex pages that don't meet quality thresholds
- Monitor crawl stats for wasted crawl budget
- Regularly audit programmatic pages for thin content
- Remove or consolidate underperforming pages

## Output

### Programmatic SEO Score: XX/100

### Assessment Summary
| Dimension | Score | Finding |
|-----------|-------|---------|
| Data Quality | XX/100 | {finding} |
| Content Uniqueness | XX/100 | {finding} |
| Template Quality | XX/100 | {finding} |
| URL Structure | XX/100 | {finding} |
| Internal Linking | XX/100 | {finding} |
| Thin Content Risk | XX/100 | {finding} |

### Quality Gate Status
{Pass/Warning/Hard Stop with details}

### Prioritized Issues
{Critical → High → Medium → Low}

### Recommendations
{Specific improvements with implementation guidance}
