# Product Page SEO Report Plan
> URL: {url}
> Domain: {domain}
> Product: {product-name}
> Project: {project}
> Started: {YYYY-MM-DD HH:MM}
> Status: IN PROGRESS | COMPLETE | BLOCKED

## Phases
- [ ] Phase 0: Pre-Audit Checks (Platform, YMYL, Mobile+Desktop LH, OOS, Competitive) — NOT STARTED
- [ ] Phase 1: Product Research & Keyword Intelligence — NOT STARTED
- [ ] Phase 2: Product Page Audit — NOT STARTED
- [ ] Phase 3: Content Cluster Plan — NOT STARTED
- [ ] Phase 4: Report Generation — NOT STARTED
- [ ] Phase 5: Quality Review (12-point checklist) — NOT STARTED
- [ ] Phase 6: Delivery — NOT STARTED

## Data Files
| Phase | File | Status |
|-------|------|--------|
| 1 | research/seo/product-spec-{product}-{date}.md | ⬜ |
| 2 | research/seo/product-audit-{product}-{date}.md | ⬜ |
| 3 | research/seo/cluster-plan-{product}-{date}.md | ⬜ |
| 4 | deliverables/product-seo-report/app/proposal.tsx | ⬜ |
| 5 | research/seo/product-report-review-{date}.md | ⬜ |

## Tool Execution Log
| # | Tool | Target | Status | Output |
|---|------|--------|--------|--------|
| 1 | Apify Ahrefs (keywords) | {domain} | ⬜ | /tmp/seo-pp-keywords.json |
| 2 | Apify SERP | {keywords} | ⬜ | /tmp/seo-pp-serp.json |
| 3 | Apify Ahrefs (competitors) | {domain} | ⬜ | /tmp/seo-pp-competitors.json |
| 4 | web_search (site:) | {domain} | ⬜ | — |
| 5 | web_search (brand) | {brand} | ⬜ | — |
| 6 | curl (raw HTML) | {url} | ⬜ | /tmp/seo-pp-page.html |
| 7 | web_fetch (Firecrawl) | {url} | ⬜ | — |
| 8 | Lighthouse | {url} | ⬜ | /tmp/seo-pp-lighthouse/ |
| 9 | broken-link-checker | {url} | ⬜ | /tmp/seo-pp-broken.txt |
| 10 | pa11y | {url} | ⬜ | /tmp/seo-pp-a11y.json |
| 11 | sitemap-generator | {domain} | ⬜ | /tmp/seo-pp-sitemap.xml |
| 12 | Security headers (curl -sI) | {url} | ⬜ | — |
| 13 | Heading extraction (H1/H2/H3) | {url} | ⬜ | — |
| 14 | Canonical tag check | {url} | ⬜ | — |
| 15 | robots.txt analysis | {domain} | ⬜ | — |
| 16 | generate-schema.sh | {product} | ⬜ | /tmp/seo-pp-schema.json |
| 17 | Platform detection | {url} | ⬜ | — |
| 18 | YMYL/E-E-A-T check | {product category} | ⬜ | — |
| 19 | Lighthouse (mobile) | {url} | ⬜ | /tmp/seo-pp-lighthouse-mobile/ |
| 20 | OOS detection (schema) | {url} | ⬜ | — |
| 21 | Apify Ahrefs (authority) | {domain} | ⬜ | /tmp/seo-pp-ahrefs.json |
| 22 | Apify Semrush (DA) | {domain} + competitors | ⬜ | /tmp/seo-pp-semrush.json |
| 23 | JSON-LD extraction | {url} | ⬜ | — |
| 24 | Title char validation | proposed title | ⬜ | — |

## Blockers
(none)

## Notes
{any important context for session resumption}

## Phase Completion Log
| Phase | Completed | Duration | Notes |
|-------|-----------|----------|-------|
| 0 | — | — | — |
| 1 | — | — | — |
| 2 | — | — | — |
| 3 | — | — | — |
| 4 | — | — | — |
| 5 | — | — | — |
| 6 | — | — | — |
