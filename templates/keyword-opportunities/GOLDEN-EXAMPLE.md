# Golden Example — Keyword Opportunities Report

> **Template:** `golden-example-keyword-opportunities.tsx`
> **Pages:** 6 (8.5×11 print-ready)
> **Pattern:** Static HTML/CSS with Tailwind + Lucide icons. No Recharts.

## Page Composition

| Page | Title | Data Constants Used |
|------|-------|-------------------|
| 1 | Cover + Domain Baseline + Data Sources | `BRAND`, `BASELINE`, `LIGHTHOUSE`, `TOOLS`, `SUMMARY_STATS` |
| 2 | Quick Wins + Low-Hanging Fruit | `QUICK_WINS[]`, `LOW_HANGING[]` |
| 3 | Content Gaps + Rising Trends | `CONTENT_GAPS[]`, `TRENDS[]` |
| 4 | Long-Tail Expansion + Priority Rankings | `AUTOCOMPLETE[]`, `RANKED[]` |
| 5 | Content Briefs (Top 10) | `BRIEFS[]` |
| 6 | Revenue Projection + Next Steps | `REVENUE[]`, `REVENUE_ASSUMPTIONS` |

## Data Contract

The agent replaces these TypeScript constants with real data from the keyword research pipeline.

### BRAND (customize per client)
```ts
const BRAND = {
  name: string,        // Client/brand name
  tagline: string,     // Tagline
  domain: string,      // Target domain
  date: string,        // Report date
  preparedFor: string, // Client contact
  colors: { primary, secondary, accent, orange, pink }
}
```

### BASELINE (from Ahrefs + Semrush + Lighthouse)
```ts
const BASELINE = {
  domain_rating: number,    // Ahrefs DR
  authority_score: number,  // Semrush AS
  moz_da: number,           // Moz DA
  backlinks: number,        // Total backlinks
  referring_domains: number,
  organic_traffic: number,  // Monthly organic visits
  ranking_keywords: number, // Keywords ranking
  indexed_pages: number,    // Pages indexed
  spam_score: string,       // e.g. "17%"
}
```

### QUICK_WINS[] (positions 11-30)
```ts
const QUICK_WINS = [{
  kw: string,     // Keyword
  pos: number,    // Current position (11-30)
  vol: number,    // Monthly search volume
  kd: number,     // Keyword difficulty (0-100)
  action: string, // Specific action to take
  gain: string,   // Estimated traffic gain
}]
```

### LOW_HANGING[] (KD ≤ 30)
```ts
const LOW_HANGING = [{
  kw: string,      // Keyword
  vol: number,     // Monthly search volume
  kd: number,      // Keyword difficulty
  label: string,   // 'Easy' | 'Medium'
  cluster: string, // Topic cluster name
  score: number,   // Priority score
}]
```

### CONTENT_GAPS[] (competitor keywords we don't rank for)
```ts
const CONTENT_GAPS = [{
  kw: string,       // Keyword
  comp: string,     // Competitor name
  comp_pos: number, // Competitor's position
  vol: number,      // Monthly search volume
  kd: number,       // Keyword difficulty
}]
```

### TRENDS[] (Google Trends data)
```ts
const TRENDS = [{
  kw: string,       // Keyword
  change: string,   // e.g. '+31%', '+347%'
  trend: string,    // 'rising' | 'stable' | 'falling'
  signal: string,   // 'BREAKOUT' | 'RISING' | 'STABLE' | 'FALLING'
  current: number,  // Current interest (0-100)
  related: string[], // Related rising queries
}]
```

### AUTOCOMPLETE[] (Google Suggest samples)
```ts
const AUTOCOMPLETE = [{
  suggestion: string, // Autocomplete suggestion
  seed: string,       // Seed keyword that generated it
}]
```

### RANKED[] (all keywords scored)
```ts
const RANKED = [{
  r: number,     // Rank (1-based)
  kw: string,    // Keyword
  vol: number,   // Monthly search volume
  kd: number,    // Keyword difficulty
  trend: string, // Trend signal (e.g. '↑31%', 'stable')
  tier: string,  // 'Quick Win' | 'Strategic'
  score: number, // Priority score
  est: number,   // Estimated monthly traffic
}]
```

### BRIEFS[] (top 10 articles ready to write)
```ts
const BRIEFS = [{
  r: number,      // Priority rank
  title: string,  // Article title (unique H1)
  slug: string,   // URL path
  kw: string,     // Target keyword
  vol: number,    // Monthly search volume
  wc: string,     // Word count range
  intent: string, // 'Informational' | 'Commercial' | 'Transactional'
}]
```

### REVENUE[] (projection)
```ts
const REVENUE = [{
  period: string,  // '3 Months' | '6 Months' | '12 Months'
  traffic: string, // Estimated organic traffic range
  signups: string, // Estimated signups
  paid: string,    // Estimated paid conversions
  mrr: string,     // Estimated MRR
}]
const REVENUE_ASSUMPTIONS = { cvr: string, trial_to_paid: string, aov: string }
```

## How the Agent Uses This Template

1. Run `/keyword_opportunities <domain>` — collects all data
2. Read this file to understand the data contract
3. Copy `golden-example-keyword-opportunities.tsx` into the project's report directory
4. Replace all data constants with real values from the research
5. Run `generate-keyword-report.sh` to scaffold the Next.js project
6. Print to PDF via the browser

## Scoring Formula

```
Priority = (Volume × CTR_estimate × Trend_multiplier) / (KD × Effort_estimate)
```

- **CTR_estimate**: Based on SERP features (featured snippet, PAA, etc.)
- **Trend_multiplier**: RISING = 1.5x, STABLE = 1.0x, FALLING = 0.7x
- **Effort_estimate**: 1 (optimize existing) / 2 (short article) / 3 (long article) / 5 (build silo)

## Print Notes

- Pages are exactly 8.5×11 inches with 0.35/0.4in padding
- Use Chrome → Print → Save as PDF (or the "Download PDF" button)
- All colors use `print-color-adjust: exact` for faithful output
- The sticky header hides automatically in print mode
