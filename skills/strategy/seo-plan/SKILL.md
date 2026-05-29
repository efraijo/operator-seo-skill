---
name: seo-plan
description: >
user-invocable: false
  Strategic SEO planning with industry-specific templates, competitive analysis,
  content strategy, and implementation roadmaps. Use when user says "SEO strategy",
  "SEO plan", "SEO roadmap", "keyword strategy", or "content strategy for SEO".
---

# Strategic SEO Planning

## Process

### 1. Discovery (Data-Driven — use tools, not guesses)

**Step 1a: Your site baseline via Apify Ahrefs**
```bash
skills/scripts/run-apify-ahrefs.sh {domain} full us "" /tmp/seo-plan-ahrefs.json
```
Gives you: DR, backlinks, referring domains, organic traffic, top keywords, competitors.

**Step 1b: Your site authority via Apify Semrush**
```bash
skills/scripts/run-apify-semrush-da.sh {domain} --preset authority --output /tmp/seo-plan-semrush.json
```
Gives you: Semrush Authority Score, Moz DA, spam score.

**Step 1c: Index coverage + brand presence**
```
web_search({ query: "site:{domain}", count: 10 })
web_search({ query: "\"{brand name}\"", count: 5 })
```

**Step 1d: Gather from user**
- Business goals and target audience
- Budget and resource constraints
- Existing analytics data (if available)

### 2. Competitive Analysis (Apify-Powered)

**Step 2a: Auto-discover competitors**
Use the competitors list from Step 1a's Ahrefs response. Supplement with:
```
web_search({ query: "{niche/category} tools 2026", count: 10 })
web_search({ query: "{product} alternatives", count: 10 })
```
Select 3-5 competitors with highest relevance.

**Step 2b: Bulk authority comparison via Semrush**
```bash
skills/scripts/run-apify-semrush-da.sh {domain} {comp1} {comp2} {comp3} --preset authority --output /tmp/seo-plan-bulk-da.json
```
Produces side-by-side DA for all domains.

**Step 2c: SERP position check for target keywords**
```bash
skills/scripts/run-apify-serp.sh "{keyword1}" "{keyword2}" "{keyword3}" --country us --output /tmp/seo-plan-serp.json
```
Shows who ranks for each target keyword.

**Step 2d: Analyze gaps**
- **Authority gap**: Your DR/DA vs competitors
- **Backlink gap**: Referring domains count + quality
- **Traffic gap**: Organic traffic estimates
- **Keyword gap**: Keywords competitors rank for that you don't
- **Content gap**: Content types competitors have (blog, guides, comparisons, docs)
- **SERP ownership**: Who dominates target keyword SERPs
- **Technical advantages/disadvantages**: CWV, mobile, security

### 3. Architecture Design
Select the appropriate industry template:

| Industry | Template Focus |
|----------|---------------|
| **SaaS** | Product pages, comparison content, integration docs, API docs, community content |
| **Local Service** | Location pages (with quality gates), service area content, reviews strategy, Google Business Profile |
| **E-commerce** | Category hierarchy, product SEO, faceted navigation, reviews, buying guides |
| **Publisher** | Topic clusters, content freshness, author authority, news SEO, syndication |
| **Agency** | Case studies, service pages, portfolio, thought leadership, local SEO |
| **Generic** | Balanced approach across all fundamentals |

### 4. Content Strategy
- Topic cluster mapping (pillar pages + supporting content)
- Content calendar with priorities
- Content types by funnel stage (awareness → consideration → decision)
- Keyword targeting per content piece
- Update/refresh strategy for existing content

### 5. Technical Foundation
- Site speed improvements
- Schema markup implementation plan
- Crawl optimization
- Mobile optimization
- Core Web Vitals improvement plan

### 6. Implementation Roadmap (4 Phases)

#### Phase 1: Foundation (Month 1)
- Fix critical technical issues
- Implement basic schema markup
- Optimize existing high-value pages
- Set up tracking and baselines

#### Phase 2: Content (Months 2-3)
- Launch pillar content
- Build supporting content around clusters
- Implement internal linking strategy
- Begin link-worthy content creation

#### Phase 3: Authority (Months 3-6)
- Build topical authority through depth
- Strategic link building / digital PR
- Brand mention strategy
- Community engagement

#### Phase 4: Scale (Months 6-12)
- Expand to secondary keyword targets
- Programmatic content (if appropriate, with quality gates)
- International/multi-language (if applicable)
- Advanced schema and SERP feature targeting

## Deliverables

Save all deliverables to `projects/{project}/research/seo/`:

| Deliverable | Filename |
|-------------|----------|
| SEO Strategy | `seo-strategy-{date}.md` |
| Competitor Analysis | `competitor-analysis-{date}.md` |
| Content Calendar | `content-calendar-{date}.md` |
| Implementation Roadmap | `implementation-roadmap-{date}.md` |
| Site Structure | `site-structure-{date}.md` |

## KPI Targets

| Metric | Timeline | Target |
|--------|----------|--------|
| Organic traffic | 6 months | +50% from baseline |
| Keyword rankings (top 10) | 3 months | +30% from baseline |
| Core Web Vitals | 1 month | All green (good) |
| Domain authority signals | 6 months | Measurable improvement |
| Content indexed | Ongoing | 95%+ of published pages |

## Output Format

```markdown
# SEO Strategy: {project/domain}
> Generated: {date} | Domain: seo | Project: {project}

## Summary
{2-3 sentence strategy overview}

## Current State Assessment
{baseline metrics, strengths, weaknesses}

## Competitive Landscape
{top competitors, gaps, opportunities}

## Strategic Priorities
{ranked list of focus areas}

## Content Strategy
{topic clusters, content calendar highlights}

## Technical Priorities
{critical fixes and improvements}

## Implementation Roadmap
{phased plan with timelines}

## KPIs and Success Criteria
{measurable targets}

## Recommendations
{actionable next steps}
```
