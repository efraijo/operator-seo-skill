---
description: Bulk competitor SEO analysis — scrapes your site + competitors via Apify (Ahrefs, Semrush, SERP) and produces a comparison report
argument-hint: "<your-domain> [competitor1] [competitor2] ..."
---

# /competitor-seo

Run a competitive SEO analysis using Apify scrapers. Compares your domain against competitors across authority, backlinks, traffic, keywords, and SERP positions.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/competitor-seo — Bulk competitor SEO comparison (authority, keywords, backlinks, gaps)

USAGE:  /competitor-seo <your-domain> [competitor1 competitor2 ...]

INPUTS:
  your-domain   (required)  Your website to analyze
  competitors   (optional)  Competitor domains (auto-discovered via Ahrefs if omitted)
  keywords      (optional)  Target keywords to compare rankings

OUTPUT:
  📊 Competitive analysis report (markdown)
     — Authority comparison (DR, backlinks, traffic)
     — Keyword overlap & gap matrix
     — Backlink gap analysis
     — SERP position comparison
     — Content gap opportunities

TIME:   ~15-20 minutes
COST:   ~$1.50 (6-8 Apify calls)

EXAMPLES:
  /competitor-seo acme.com
  /competitor-seo maxkickusa.com zyn.com rogue-nicotine.com
```

## Trigger

User runs `/competitor-seo` or asks for "competitor SEO analysis", "competitor comparison", "DA comparison", "backlink gap", "who are my SEO competitors", "keyword gap analysis".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no domain argument**, ask before starting:

```
What's your domain? I'll find and analyze your SEO competitors. (e.g. acme.com)
```

After the user provides a domain, optionally ask:
```
Any specific competitors you want included? (e.g. competitor1.com competitor2.com)

Or just say "find them" and I'll auto-discover via Ahrefs.
```

Then confirm and start:
```
Got it! Running competitive SEO analysis for {domain}. This takes ~30-45 min. I'll share the comparison when done.
```

If the domain was provided as an argument, skip the domain question and start immediately.

## Inputs

1. **Your domain** (required) — the site to analyze
2. **Competitor domains** (optional) — if not provided, auto-discover via Apify Ahrefs competitors preset
3. **Target keywords** (optional) — if not provided, infer from the site's content/niche

## Process

> **⚠️ TOKEN EFFICIENCY:** Use `yieldMs: 120000` for Apify scripts, chain sequential scripts in one `exec`, NEVER poll. See `skills/orchestrator/seo-orchestrator/SKILL.md` § "Script Execution Pattern".

### Phase 1: Data Collection (MANDATORY — run ALL steps)

**Step 1: Your site — Ahrefs full overview**
```bash
skills/scripts/run-apify-ahrefs.sh {your-domain} full us "" /tmp/seo-comp-your-ahrefs.json
```
Extracts: DR, backlinks, referring domains, traffic, top backlinks, competitors.

**Step 2: Your site — Semrush authority**
```bash
skills/scripts/run-apify-semrush-da.sh {your-domain} --preset authority --output /tmp/seo-comp-your-semrush.json
```
Extracts: Semrush Authority Score, Moz DA, spam score.

**Step 3: Auto-discover competitors (if not provided)**
If competitors are not specified:
- Use the competitors list from Step 1's Ahrefs response
- Supplement with: `web_search({ query: "{niche/category} tools 2026", count: 10 })`
- Select 3-5 competitors with the highest relevance

**Step 4: Competitor sites — Semrush bulk authority comparison**
```bash
skills/scripts/run-apify-semrush-da.sh {your-domain} {comp1} {comp2} {comp3} --preset authority --output /tmp/seo-comp-bulk-semrush.json
```
Produces side-by-side Authority Score + Moz DA for all domains.

**Step 5: Competitor sites — Ahrefs authority for each**
For each competitor, run:
```bash
skills/scripts/run-apify-ahrefs.sh {competitor} authority us "" /tmp/seo-comp-{competitor}-ahrefs.json
```
Extracts: DR, backlinks, referring domains for comparison.

**Step 5b: Competitor sites — Ahrefs traffic for each**
The `authority` preset does not return traffic. Run separately:
```bash
skills/scripts/run-apify-ahrefs.sh {competitor} traffic us "" /tmp/seo-comp-{competitor}-traffic.json
```
Extracts: monthly organic traffic, traffic value, top pages, top keywords, top countries.

**Step 6: SERP position check for target keywords**
Identify 3-5 target keywords from:
- Your site's content/niche
- Ahrefs top keywords (if any)
- Category-defining terms

Then run:
```bash
skills/scripts/run-apify-serp.sh "{keyword1}" "{keyword2}" "{keyword3}" --country us --output /tmp/seo-comp-serp.json
```
Shows who ranks for each keyword and where you stand.

**Step 7: Keyword research (your domain)**
If your site has traffic, get keyword data:
```bash
skills/scripts/run-apify-ahrefs.sh {your-domain} keywords us "{primary-keyword}" /tmp/seo-comp-keywords.json
```

### Phase 2: Analysis

Using the collected data, analyze:

1. **Authority Gap** — Your DR/DA vs competitors (table format)
2. **Backlink Gap** — Your referring domains vs competitors, quality of top backlinks
3. **Traffic Gap** — Your organic traffic vs competitors
4. **Keyword Gap** — Keywords competitors rank for that you don't
5. **SERP Ownership** — Who dominates the target keyword SERPs
6. **Content Gap** — What content types competitors have that you lack (blog, guides, comparisons, docs)

### Phase 3: Strategic Recommendations

Based on gaps, produce:
1. **Quick wins** — Low-competition keywords you can target immediately
2. **Backlink opportunities** — Sites linking to competitors but not you
3. **Content roadmap** — Priority content to create based on keyword gaps
4. **Comparison pages** — "Your Brand vs {Competitor}" pages to create
5. **Authority building** — Strategies to close the DA/DR gap

## Output

Save to: `projects/{project}/research/seo/competitor-seo-{YYYY-MM-DD}.md`

### Report Structure

```markdown
# Competitive SEO Analysis: {your-domain}
> Generated: {date} | Competitors: {comp1}, {comp2}, {comp3}

## Data Sources
| Tool | Status | Key Output |
|------|--------|------------|
| Apify Ahrefs (your site) | ✅ Run | DR: X, Backlinks: X, Traffic: X |
| Apify Ahrefs (competitors) | ✅ Run | {count} competitors analyzed |
| Apify Semrush DA (bulk) | ✅ Run | {count} domains compared |
| Apify Google SERP | ✅ Run | {count} keywords checked |
| web_search | ✅ Run | Competitor discovery + validation |

## Executive Summary
{3-5 sentences: where you stand, biggest gap, top opportunity}

## Authority Comparison
| Domain | Ahrefs DR | Semrush Auth | Moz DA | Backlinks | Ref Domains | Traffic |
|--------|-----------|-------------|--------|-----------|-------------|---------|
| {you}  | X         | X           | X      | X         | X           | X       |
| {comp1}| X         | X           | X      | X         | X           | X       |
| ...    |           |             |        |           |             |         |

## Backlink Gap Analysis
{Who links to competitors but not you — top opportunities}

## Keyword Gap Analysis
### Keywords You're Missing
{Keywords competitors rank for that you don't — sorted by volume}

### SERP Position Check
{For each target keyword: who ranks where, do you appear?}

### People Also Ask (Content Ideas)
{PAA questions from SERP scraping — content opportunities}

## Content Gap
{Content types competitors have: blog, guides, comparison pages, docs, tools}

## Recommendations
### Quick Wins (This Week)
### Content Priorities (30 Days)
### Backlink Strategy (90 Days)
### Long-Term (6 Months)
```

## Quality Gates

- **NEVER fabricate competitor metrics** — all numbers must come from Apify tool output
- **Cite tool sources** for every metric: "(Source: Apify Ahrefs, {date})"
- **Cross-reference** Ahrefs DR with Semrush Authority Score — note discrepancies
- **Flag stale data** — if Semrush shows "last_updated" older than 30 days, note it
- **Minimum 3 competitors** — if fewer are available, note the limitation
- **Minimum 3 target keywords** checked via SERP scraper

## State File Integration (Optional — used when called from `/seo_strategy`)

**Path:** `projects/{project}/research/seo/strategy-state.json`
**Schema:** `skills/references/strategy-state-schema.json`

### Read (before starting)
If `strategy-state.json` exists:
1. Read `phases.discover.baseline` — use domain_rating, backlinks, estimated_traffic as "your site" baseline (skip re-fetching)
2. Read `phases.analyze.competitors` — if competitors already discovered, use them instead of re-discovering

### Write (after completing)
Write/merge results to `phases.analyze`:
```json
{
  "competitors": ["{comp1}", "{comp2}", "{comp3}"],
  "content_gaps": [{"keyword": "...", "competitor": "...", "competitor_position": 3, "volume": 1200}]
}
```
Do NOT overwrite fields already written by `/keyword_opportunities` — merge arrays.

### Standalone Mode
If no `strategy-state.json` exists, run fully standalone. Do NOT create the state file.
