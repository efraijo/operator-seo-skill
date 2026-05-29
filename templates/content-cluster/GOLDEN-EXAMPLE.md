# Golden Example — Content Cluster Report

> **Template:** `golden-example-content-cluster.tsx`
> **Pages:** 5 (8.5×11 print-ready)
> **Pattern:** Static HTML/CSS with Tailwind + Lucide icons. No Recharts.

## Page Composition

| Page | Title | Data Constants Used |
|------|-------|-------------------|
| 1 | Cover + Keyword Research + Silo Architecture | `BRAND`, `TOPIC`, `KW_RESEARCH[]`, `SILO_TREE`, `CANNIBALIZATION` |
| 2 | Article Briefs (1-6) | `ARTICLES[0-5]` |
| 3 | Article Briefs (7-12) + Cannibalization Check | `ARTICLES[6-11]`, `CANNIBALIZATION` |
| 4 | Publication Schedule + Interlinking Map | `SCHEDULE`, `INTERLINKS[]`, `PRODUCT_LINKS[]` |
| 5 | Traffic Projection + SOP Compliance + CTA | `PROJECTION[]` |

## Data Contract

### TOPIC (cluster configuration)
```ts
const TOPIC = {
  primary: string,       // Topic name (e.g. "Instagram Analytics")
  seed_keyword: string,  // Seed keyword
  seed_volume: number,   // Seed keyword volume
  seed_kd: number,       // Seed keyword difficulty
  total_volume: number,  // Total volume across all keywords
  total_keywords: number,// Total keywords researched
  pillar_url: string,    // Pillar page URL path
}
```

### KW_RESEARCH[] (keyword research results)
```ts
const KW_RESEARCH = [{
  kw: string,      // Keyword
  vol: number,     // Monthly search volume
  kd: number,      // Keyword difficulty
  intent: string,  // 'Informational' | 'Commercial' | 'Transactional'
  cluster: string, // Cluster grouping
}]
```

### SILO_TREE (URL hierarchy)
```ts
const SILO_TREE = {
  pillar: { title: string, slug: string, kw: string, wc: string },
  categories: [{
    name: string,      // Category name
    icon: string,      // Emoji icon
    count: number,     // Article count
    articles: string[],// Article titles
  }],
}
```

### ARTICLES[] (full article briefs)
```ts
const ARTICLES = [{
  r: number,       // Priority rank
  title: string,   // Unique H1
  slug: string,    // URL slug (appended to pillar_url)
  kw: string,      // Target keyword (unique per article)
  vol: number,     // Monthly search volume
  kd: number,      // Keyword difficulty
  wc: string,      // Word count range
  intent: string,  // Search intent
  cat: string,     // Category name
  wk: number,      // Publication week number
  h2s: string[],   // Unique H2 headings (no overlap across articles)
}]
```

### CANNIBALIZATION (check results)
```ts
const CANNIBALIZATION = {
  status: 'PASS' | 'FAIL',
  duplicate_h1s: number,
  duplicate_h2s: number,
  high_similarity_pairs: number,
  checked_articles: number,
  checked_h2s: number,
}
```

### SCHEDULE (publication timeline)
```ts
const SCHEDULE = {
  total_weeks: number,
  articles_per_week: number,
  total_articles: number,
  phases: [{
    name: string,       // Phase name
    weeks: string,      // Week range
    articles: string[], // Article titles in this phase
    focus: string,      // Phase focus description
  }],
}
```

### INTERLINKS[] (article-to-article links)
```ts
const INTERLINKS = [{
  from: string,   // Source article reference
  to: string,     // Target article reference
  anchor: string, // Anchor text
}]
```

### PRODUCT_LINKS[] (article-to-product links)
```ts
const PRODUCT_LINKS = [{
  from: string, // Source article reference
  to: string,   // Product page URL
  cta: string,  // Call-to-action text
}]
```

### PROJECTION[] (traffic growth)
```ts
const PROJECTION = [{
  period: string,   // '3 Months' | '6 Months' | '12 Months'
  pages: number,    // Pages live
  indexed: string,  // Pages indexed
  traffic: string,  // Organic traffic/mo
  keywords: string, // Keywords ranking
}]
```

## How the Agent Uses This Template

1. Run `/content_cluster <domain> "<topic>"` — collects keyword data + builds cluster
2. Read this file to understand the data contract
3. Copy `golden-example-content-cluster.tsx` into the project's report directory
4. Replace all data constants with real values
5. Run `generate-cluster-report.sh` to scaffold the Next.js project
6. Print to PDF via the browser

## Key Advantage: Chaining with /keyword_opportunities

When `/content_cluster` runs after `/keyword_opportunities`, the agent already has:
- Full keyword research data → populates `KW_RESEARCH[]`
- Priority rankings → determines article order
- Content gaps → informs which articles to prioritize
- Trend data → influences publication schedule

This means the template gets populated faster and with richer data.

## Print Notes

- Pages are exactly 8.5×11 inches with 0.35/0.4in padding
- Use Chrome → Print → Save as PDF (or the "Download PDF" button)
- All colors use `print-color-adjust: exact` for faithful output
- The sticky header hides automatically in print mode
