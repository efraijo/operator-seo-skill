---
description: Scan a domain for quick wins, low-hanging fruit keywords, content gaps, and prioritized opportunities with trend signals
argument-hint: "<domain>"
---

# /keyword-opportunities

Scan an entire domain to find the fastest, highest-ROI keyword opportunities. Produces a prioritized action plan with quick wins, low-hanging fruit, content gaps, and ready-to-write content briefs.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/keyword-opportunities — Find quick wins, low-hanging fruit, content gaps & rising trends → client-ready PDF

USAGE:  /keyword-opportunities <domain> [competitor1 competitor2 ...]

INPUTS:
  domain        (required)  Target website (e.g. maxkickusa.com)
  competitors   (optional)  Competitor domains (auto-discovered if omitted)

OUTPUT:
  📊 Keyword opportunities report (markdown + PDF)
     — Quick wins (positions 11-30, specific actions per keyword)
     — Low-hanging fruit (KD < 30, vol > 100)
     — Content gap matrix (competitor keywords you don't rank for)
     — Rising trends (Google Trends ↑50%+)
     — Long-tail expansion (Autocomplete, 50-100+ suggestions)
     — Priority rankings (all opportunities scored)
     — Top 10 content briefs (ready to write)
     — Revenue projection (traffic × CVR × AOV)
  📄 Client-ready PDF export (print-ready, shareable)

TIME:   ~20-30 minutes (fully autonomous)
COST:   ~$1.25 (5-8 Apify calls)

EXAMPLES:
  /keyword-opportunities maxkickusa.com
  /keyword-opportunities acme.com aspire.io creatoriq.com
```

**Reference SOPs:**
- `skills/references/product-seo-llm-sop-2026.md` — heading uniqueness, cannibalization rules
- `skills/references/product-publication-schedule.md` — anti-spam cadence

**PDF Report Template:**
- `skills/templates/keyword-opportunities/GOLDEN-EXAMPLE.md` — data contract + page composition
- `skills/templates/keyword-opportunities/golden-example-keyword-opportunities.tsx` — 6-page TSX template
- `skills/templates/keyword-opportunities/generate-keyword-report.sh` — scaffold script

## Trigger

User runs `/keyword-opportunities {domain}` or asks "what should I write next?", "keyword opportunities", "quick wins", "low-hanging fruit", "content gaps", "find easy keywords".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no domain argument**, ask before starting:

```
What domain should I analyze for keyword opportunities? (e.g. acme.com)
```

After the user provides a domain, confirm and start:
```
Got it! Scanning {domain} for keyword opportunities. This takes ~20-30 min and runs autonomously. I'll share the report when done.
```

If the domain was provided as an argument, skip the question and start immediately.

## Inputs

| Input | Required | Default | Example |
|-------|----------|---------|---------|
| Domain | Yes | — | `maxkickusa.medusajs.site` |
| Competitors | No | Auto-discover via Ahrefs | `zyn.com rogue-nicotine.com` |

## Process

> **⚠️ TOKEN EFFICIENCY:** Use `yieldMs: 120000` for Apify scripts, chain sequential scripts in one `exec`, NEVER poll. See `skills/orchestrator/seo-orchestrator/SKILL.md` § "Script Execution Pattern".

1. **Existing content audit** — crawl sitemap to know what pages already exist
2. **Current keyword positions** — Ahrefs keywords for the domain
3. **Competitor discovery** — Ahrefs competitors (or use provided list)
4. **Competitor keyword inventory** — Ahrefs keywords for top 2-3 competitors
5. **Long-tail expansion** — Google Autocomplete for top 5 seed keywords
6. **Trend analysis** — Google Trends for top 10 keywords (rising/falling signal)
7. **Quick wins validation** — Rank Checker for keywords at positions 11-30
8. **SERP feature analysis** — Google SERP for top opportunities (PAA, featured snippets)
9. **Priority scoring** — score all opportunities
10. **Content brief generation** — top 10 briefs following SOP cannibalization rules

## Mandatory Tools

| # | Tool | Purpose | Script | Cost |
|---|------|---------|--------|------|
| 1 | SEO Crawl | Existing content inventory + H1/title/meta audit + cannibalization baseline | `run-seo-crawl.sh "https://{domain}" --max-pages 50` | FREE |
| 2 | Ahrefs Keywords | Current positions + volumes + top keywords | `run-apify-ahrefs.sh {domain} keywords us` | ~$0.25 |
| 3 | Ahrefs Keyword Ideas | Expanded keyword ideas + questions with volume/difficulty | `run-apify-ahrefs.sh {domain} keyword_ideas us "{seed_kw}"` | ~$0.25 |
| 4 | Ahrefs Competitors | Auto-discover competitors (DR, traffic, common keywords) | `run-apify-ahrefs.sh {domain} competitors us` | ~$0.25 |
| 5 | Google Autocomplete | Long-tail keyword expansion (50+ per seed, FREE) | `run-apify-autocomplete.sh "{seed1}" "{seed2}"` | FREE |
| 6 | Google Trends | Rising/falling trend signal for top keywords | `run-apify-trends.sh "{kw1}" "{kw2}"` | FREE |
| 7 | Rank Checker | Real-time position validation for quick-win candidates | `run-apify-rank-checker.sh {domain} "{kw1}" "{kw2}"` | ~$0.25 |
| 8 | Google SERP | SERP features, PAA questions, organic results | `run-apify-serp.sh "{kw}"` | ~$0.25 |
| 9 | Schema Validator | Check structured data for Rich Results eligibility | `run-schema-validator.sh "https://{domain}"` | FREE |
| 10 | Web Search | Indexed page count | `web_search site:{domain}` | FREE |

**Ahrefs response field paths (for parsing):**
- `type:"traffic"` → `website_traffic_top_keywords[]` (keyword, position, traffic)
- `type:"traffic"` → `website_traffic` (trafficMonthlyAvg, costMontlyAvg)
- `type:"authority"` → `website_authority` (domainRating, backlinks, refdomains)
- `type:"keywords"` → `keyword_ideas[]` (keyword, volume, difficultyLabel)
- `type:"keywords"` → `keyword_ideas_questions[]` (keyword, volume)
- `type:"competitors"` → `competitors[]` (domain, domain_rating, traffic, keywords_common)

### Cost-Saving Rules

To minimize Apify spend while maximizing value:
- **Autocomplete:** Run with top 5 seed keywords only (not all keywords)
- **Trends:** Run with top 10 candidate keywords only (not all keywords)
- **Rank Checker:** Run with top 20 quick-win candidates only (positions 11-30 from Ahrefs)
- **SERP:** Run with top 5-10 priority keywords only
- **Competitor Keywords:** Limit to top 2 competitors (not all)

## Priority Scoring Formula

```
Priority = (Volume × CTR_estimate × Trend_multiplier × PPC_bonus) / (KD × Effort)
```

| Factor | Source | Values |
|--------|--------|--------|
| **Volume** | Ahrefs | Raw monthly search volume |
| **CTR_estimate** | SERP features | 0.30 (no features) / 0.15 (PAA/snippets present) / 0.05 (AI overview) |
| **Trend_multiplier** | Google Trends | Rising = 1.5x / Stable = 1.0x / Falling = 0.7x |
| **PPC_bonus** | Competitor PPC data (optional — SpyFu not yet available) | Competitor pays for keyword = 1.3x / No PPC = 1.0x / Default 1.0x if unavailable |
| **KD** | Ahrefs | Keyword difficulty 0-100 (minimum 1 to avoid division by zero). **If difficultyLabel="Unknown"**, use KD=15 (treat as low-hanging fruit — Ahrefs hasn't scored it because it's not heavily competed). Map labels: Easy=10, Medium=35, Hard=70. |
| **Effort** | Heuristic | 1 (optimize existing page) / 2 (short article <1500w) / 3 (long article >2000w) / 5 (build silo) |

### Opportunity Tiers

| Tier | Definition | Why High Priority |
|------|-----------|-------------------|
| **Quick Win** | Already ranking 11-30 | Minimal effort — optimize title, add H2, or write 1 supporting article |
| **Low-Hanging Fruit** | KD < 30, Vol > 100 | Easy to rank for with new content |
| **Content Gap** | Competitor ranks, we don't | Proven demand — competitor validates the keyword |
| **Rising Trend** | Google Trends rising >50% | Early mover advantage before competition catches up |

## Output

Save to: `projects/{project}/research/seo/keyword-opportunities-{YYYY-MM-DD}.md`

### Mandatory Output Template

```markdown
# Keyword Opportunities: {domain}
> Generated: {date} | Project: {project}
> Competitors analyzed: {competitor1}, {competitor2}
> Tools used: Ahrefs, Google Trends, Autocomplete, Rank Checker, SERP

## Domain Baseline
| Metric | Value | Source |
|--------|-------|--------|
| Indexed pages | {n} | site: search |
| Estimated organic traffic | {n}/mo | Ahrefs |
| Current keyword count | {n} | Ahrefs |
| Top keyword | "{kw}" (pos {n}, vol {n}) | Ahrefs |

## 1. Quick Wins (Positions 11-30)
Keywords you already rank for on page 2-3. Minimal effort to push to page 1.

| # | Keyword | Position | Volume | KD | Trend | Action | Est. Traffic Gain |
|---|---------|----------|--------|-----|-------|--------|-------------------|
| 1 | {keyword} | {pos} | {vol} | {kd} | {↑↓→} | {optimize title / add H2 / write supporting article} | +{n}/mo |

## 2. Low-Hanging Fruit (KD < 30, Vol > 100)
Easy keywords with decent volume. Sorted by volume/difficulty ratio.

| # | Keyword | Volume | KD | Trend | Topic Cluster | Effort | Priority Score |
|---|---------|--------|-----|-------|--------------|--------|---------------|
| 1 | {keyword} | {vol} | {kd} | {↑↓→} | {cluster} | {1-5} | {score} |

## 3. Content Gap Matrix
Keywords competitors rank for that you have zero coverage on.

| # | Keyword | Volume | KD | Competitor | Comp. Position | Topic |
|---|---------|--------|-----|-----------|---------------|-------|
| 1 | {keyword} | {vol} | {kd} | {competitor} | {pos} | {topic} |

## 4. Rising Trends (Google Trends ↑50%+)
Keywords with significant upward momentum.

| # | Keyword | Volume | KD | Trend Change | Related Rising Queries |
|---|---------|--------|-----|-------------|----------------------|
| 1 | {keyword} | {vol} | {kd} | +{n}% | {query1}, {query2} |

## 5. Long-Tail Expansion (Google Autocomplete)
Real user queries generated from seed keywords.

| # | Long-Tail Keyword | Parent Seed | Est. Volume | KD |
|---|-------------------|-------------|-------------|-----|
| 1 | {suggestion} | {seed} | {vol} | {kd} |

## 6. Priority Rankings (All Opportunities)
All opportunities scored and ranked.

| Rank | Keyword | Tier | Volume | KD | Trend | Priority Score | Recommended Action |
|------|---------|------|--------|-----|-------|---------------|-------------------|
| 1 | {keyword} | Quick Win | {vol} | {kd} | ↑ | {score} | {action} |
| 2 | {keyword} | Low-Hanging | {vol} | {kd} | → | {score} | {action} |

## 7. Content Brief Queue (Top 10 — Ready to Write)
Following SOP cannibalization rules: unique H1, unique meta, no duplicate headings.

| # | H1 (UNIQUE) | URL Slug | Target Keyword | Vol | KD | Words | Meta Description (UNIQUE) |
|---|-------------|----------|---------------|-----|-----|-------|--------------------------|
| 1 | {unique H1} | /{category}/{slug}/ | {kw} | {vol} | {kd} | {words} | {unique meta 150-160 chars} |

### Cannibalization Check
| Check | Status |
|-------|--------|
| All 10 H1s unique (vs each other + existing site pages) | PASS/FAIL |
| All 10 meta descriptions unique | PASS/FAIL |
| No keyword overlap with existing pages | PASS/FAIL |

## 8. Revenue Projection (Top 20 Opportunities)
| Keyword | Est. Monthly Traffic | CVR (est.) | AOV (est.) | Monthly Revenue |
|---------|---------------------|-----------|-----------|----------------|
| {keyword} | {traffic} | {cvr}% | ${aov} | ${revenue} |
| **TOTAL** | **{total}** | | | **${total}** |

Assumptions: CTR from SERP position estimates, CVR = {n}% (industry avg), AOV = ${n}
```

## State File Integration (Optional — used when called from `/seo_strategy`)

**Path:** `projects/{project}/research/seo/strategy-state.json`
**Schema:** `skills/references/strategy-state-schema.json`

### Read (before starting)
If `strategy-state.json` exists in the project directory:
1. Read `phases.discover.baseline` — use `existing_h1s`, `existing_titles`, `existing_metas` for cannibalization checking
2. Read `phases.discover.baseline.domain_rating`, `backlinks`, `estimated_traffic` — skip Ahrefs authority call
3. Read `phases.discover.baseline.technical_issues` — cross-reference with keyword opportunities

### Write (after completing)
Write results to `phases.analyze`:
```json
{
  "status": "complete",
  "completed_at": "{ISO datetime}",
  "competitors": ["{domain1}", "{domain2}"],
  "top_keywords": [{"keyword": "...", "position": 14, "traffic": 890}],
  "quick_wins": [{"keyword": "...", "position": 14, "volume": 890, "action": "optimize title"}],
  "low_hanging_fruit": [{"keyword": "...", "volume": 450, "kd": 18, "difficulty_label": "Easy"}],
  "content_gaps": [{"keyword": "...", "competitor": "...", "competitor_position": 3, "volume": 1200}],
  "keyword_ideas": [{"keyword": "...", "volume": 1000, "difficulty_label": "Hard", "source": "ahrefs"}],
  "trend_signals": [{"keyword": "...", "trend": "rising", "change_pct": 347}],
  "tools_used": ["run-apify-ahrefs.sh", "run-apify-serp.sh", "run-apify-trends.sh", "run-apify-autocomplete.sh"],
  "output_files": ["projects/{project}/research/seo/keyword-opportunities-{date}.md"]
}
```

### Standalone Mode
If no `strategy-state.json` exists, run fully standalone. Do NOT create the state file — only `/seo_strategy` creates it.

## Autonomous Continuation

This command runs fully autonomously. Do NOT stop between steps. Execute all 10 process steps in sequence without prompting the user.
