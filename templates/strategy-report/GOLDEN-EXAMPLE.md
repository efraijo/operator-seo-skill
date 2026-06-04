# Golden Example — SEO Strategy Report

> **Note:** This is a reference artifact preserved as the gold standard for what a 9-page strategy report should look like. The data, brand voice, and visualizations use the fictional **Acme** project (modular workshop tools, also used in `examples/strategy-state.example.json`). They're here as a gold standard you can compare your own runs against, not as a generic template. The reusable scaffold is `golden-example-strategy-report.tsx`; replace Acme-specific data with your own.

> **Source:** Acme (fictional reference project) — Feb 18-19, 2026
> **File:** `golden-example-strategy-report.tsx` (9-page base template)
> **Live golden standard:** `projects/acme/deliverables/seo-report/src/app/page.tsx` (14 pages — expanded through 4 rounds of visual critique)
> **Data:** `projects/acme/research/seo/strategy-state.json`
> **Pipeline:** `/seo_strategy` (7-phase: Acquire → Discover → Analyze → Aggregate → Plan → Deliver → Report)
> **Design rules:** `projects/acme/deliverables/seo-report/GOLDEN-RULE-LEARNINGS.md`

---

## Purpose

This is the **reference standard** for all SEO strategy reports generated through the `/seo_strategy` pipeline. The quality critic MUST compare every new report against this golden example.

---

## What Makes This the Golden Standard

### 1. Complete Pipeline Coverage

| Phase | Tools Run | Data Produced | State File Key |
|-------|----------|--------------|----------------|
| 1: Discover | Ahrefs full, Semrush authority, Lighthouse ×2, broken-links, schema-validator | Baseline metrics, CWV, broken links, schema issues | `phases.discover` |
| 2: Analyze | Ahrefs keyword_ideas ×3, SERP ×2, autocomplete ×2, Ahrefs competitors ×4 | 44 keywords, 36 questions, 4 competitor DRs | `phases.analyze` |
| 3: Prioritize | Agent-side scoring: (Vol × CTR × Trend) / (KD × Effort) | Ranked opportunities, top themes | `phases.prioritize` |
| 4: Plan | Content cluster generation, cannibalization check | 2 silos, 26 articles, pub calendar | `phases.plan` |
| 5: Deliver | Compilation + revenue projection | Strategy report, 20 briefs, 15 tech fixes | `phases.deliver` |

### 2. Pages Every Report Must Have (9-14 total)

> **Note:** The base template has 9 pages. The Acme golden standard expanded to 14 pages through iterative visual critique — splitting dense pages (P4→P4+P5), adding supplemental content (Content Strategy Deep Dive, Use Cases), and including a Deliverables page. Use the 14-page Acme report as the gold standard for comprehensive proposals.

**Page 1 — Cover:**
- Brand logo/mark + "Prepared For" recipient
- 4 KPI cards (DR, Keywords Found, Content Plan, Tools Run)
- Executive summary with key findings + path forward
- "Powered By" footer with tool list

**Page 2 — Current State Audit:**
- Tools Executed list (all tools with outputs)
- Authority & Performance metrics (vs benchmarks)
- Broken Links summary (critical 404s)
- Schema Validation results
- "What This Means" callout

**Page 3 — Competitive Landscape:**
- Competitor Authority table + DR bar chart (side-by-side)
- Keyword Dominance Matrix (dark): 8 high-value keywords × 4 competitors — shows estimated SERP positions (1-3 red, 5-10 orange, — gray) + Acme's play for each keyword
- Content Gaps grid (4 cards): per-competitor weaknesses Acme can exploit
- Keyword Landscape cards (3 categories: Modular Workbench Guides 4,700/mo, Shop Tools 2,900/mo, Maker Economy 0/mo)
- "What This Means" callout highlighting that no competitor produces educational modular-workbench content

**Page 4 — Opportunity Analysis:**
- Scoring formula parameters (5 metrics: CTR, trend, KD map, quick wins, total vol)
- All 44 keywords in 2-column layout: Modular Workbench Guides (20 kws) left, Shop Tools (20 kws) right
- Maker Economy (4 kws, dark panel) + Theme Volume cards with progress bars
- "What This Means" callout: 38/44 Unknown KD = no competition, Maker Economy reserved for Phase 2

**Page 5 — Content Roadmap:**
- Per-cluster article tables (title, volume, KD, week)
- Cannibalization Check results (4 checks, all PASS)
- Publication Rules grid (5 anti-spam rules)
- "What This Means" callout

**Page 6 — Technical Fixes:**
- 3 severity tiers (Critical/High/Medium) with issue, effort, source tool
- Quick Wins grid (under 15 min each)
- "What This Means" callout

**Page 7 — Revenue Projection & Timeline:**
- 3-period revenue projection (3/6/12 months) with assumptions
- 30/60/90 day implementation roadmap
- CTA block ("Let's Build Your Content Engine")
- Methodology footer with tool list + date

**Page 8 — Content Execution Guide:**
- Unified silo tables (2 columns): each article row shows URL slug + target keyword + word count — all 24 articles visible
- Internal linking map (dark): Article → Article (10 links with anchor text)
- Article → Product CTAs (dark): 6 links with CTA copy
- Writing Rules grid (5 rules: H1=primary KW, secondary in H2s, pillar linking, CTA pattern, meta description)

**Page 9 — Article Execution Examples:**
- 2 side-by-side worked examples (one per silo): H1 with primary KW, full H2 outline with secondary KWs bolded, Links TO/FROM, product CTA
- Anti-cannibalization checklist (dark): 4 differentiation proofs (different KWs, different intent, separate silos, no H2 overlap)
- Cannibalization Red Flags grid (4 warning signs: same primary KW, overlapping H2s, same SERP intent, cross-silo linking)

### 3. Data Integrity Rules

- All competitor DRs are real Ahrefs-verified values (not estimates)
- All technical issues cite their source tool
- Revenue assumptions are explicitly stated
- Cannibalization check is automated (not manual assertion)
- Total article count is consistent across all pages
- Tool claims match tools actually run
- © symbol in footer, "Confidential" label on every page

### 4. Key Patterns the Critic Should Verify

**Every "What This Means" callout must:**
- Use plain English (no unexplained jargon)
- State the business impact (not just the technical finding)
- Reference specific numbers from the data

**Every technical fix must:**
- Include estimated effort (time)
- Include source tool that found it
- Be grouped by severity (Critical → High → Medium)

**Revenue projection must:**
- State all assumptions explicitly (CVR, trial→paid, ARPU, CTR)
- Use realistic ramp-up periods (not instant results)
- Note it's conservative / single-channel attribution

### 5. Data Contract: strategy-state.json

The template's DATA constants map 1:1 to `strategy-state.json` fields:

```
BASELINE           ← phases.discover.baseline
LIGHTHOUSE         ← phases.discover.lighthouse
BROKEN_LINKS       ← phases.discover.broken_links
SCHEMA_VALIDATION  ← phases.discover.schema_validation
TOOLS_USED         ← phases.discover.tools_used + phases.analyze.tools_used
COMPETITORS        ← phases.analyze.competitors
KW_DOMINANCE       ← phases.analyze.keyword_dominance (agent builds from research)
COMPETITOR_GAPS    ← phases.analyze.competitor_gaps (agent writes from research)
KW_LANDSCAPE       ← phases.prioritize.top_themes
KW_IG              ← phases.prioritize.ranked_opportunities (silo A keywords — modular workbench guides)
KW_IP              ← phases.prioritize.ranked_opportunities (silo B keywords — shop tools)
KW_CE              ← phases.prioritize.ranked_opportunities (maker economy)
CLUSTERS           ← phases.plan.clusters
CANNIBALIZATION    ← phases.plan.cannibalization_check
TECHNICAL_FIXES    ← phases.deliver.technical_fixes
REVENUE_PROJ       ← phases.deliver.revenue_projection
SILO_ARTICLES      ← cluster-plan-*.md (agent extracts per-silo article tables)
LINKING_MAP        ← cluster-plan-*.md (agent extracts internal linking maps)
WORKED_EXAMPLES    ← agent writes from content-briefs-*.md
```

The `generate-strategy-report.sh` script extracts raw data to `state-data.ts`. The **agent** then:
1. Reads `state-data.ts` + research files (`seo-strategy-*.md`, `cluster-plan-*.md`, `content-briefs-*.md`)
2. Replaces golden-example constants in `page.tsx` with real data
3. Writes all analysis text ("What This Means" callouts, summaries, Page 8/9 content)

---

## Page Composition Plan

```
Page 1 (Cover): hideHeaderFooter=true
  - Logo + recipient block (top)                                    ~15%
  - Gradient divider                                                 ~2%
  - Giant title (text-[3.5rem]+)                                    ~25%
  - 4-col KPI grid                                                  ~15%
  - Dark hero bar (exec summary + key finding + path forward)       ~30%
  - Footer with data source + date                                  ~13%

Page 2 (Current State):
  [Light]  2-col: Tools list (left) + Authority metrics (right)     ~55%
  [Dark]   2-col: Broken links (left) + Schema validation (right)   ~30%
  [Accent] "What This Means" callout                                ~15%

Page 3 (Competitive):
  [Light]  2-col: Authority table (left) + DR bar chart (right)     ~20%
  [Dark]   Keyword Dominance Matrix (8 kws × 4 competitors + play)  ~30%
  [Light]  4-col competitor content gaps                             ~10%
  [Light]  3-col keyword landscape cards                             ~20%
  [Accent] "What This Means" callout                                ~20%

Page 4 (Opportunities — all 44 keywords):
  [Accent] 5-col scoring formula parameters                         ~10%
  [Light]  2-col keyword tables: Workbench Guides (20) + Shop Tools (20)  ~55%
  [Dark]   3-col: Maker Economy (4) + 2× theme volume cards         ~15%
  [Accent] "What This Means" callout                                ~20%

Page 5 (Content Roadmap):
  [Light]  Per-cluster article tables                               ~40%
  [Dark]   4-col cannibalization check grid                         ~20%
  [Light]  5-col publication rules grid                             ~20%
  [Accent] "What This Means" callout                                ~20%

Page 6 (Technical Fixes):
  [Multi]  3 severity tier boxes (red/orange/blue)                  ~55%
  [Dark]   5-col quick wins grid                                    ~30%
  [Accent] "What This Means" callout                                ~15%

Page 7 (Revenue + Timeline):
  [Light]  3-col revenue projection cards + assumptions             ~30%
  [Dark]   3-col 30/60/90 day timeline                              ~35%
  [Accent] CTA block (gradient)                                     ~20%
  [Light]  Methodology footer                                       ~15%
```

---

## How the Critic Should Use This

1. **Read this file** before reviewing any new report
2. **Open `golden-example-strategy-report.tsx`** side-by-side with the new report
3. **Compare section by section** — is every page present? Same quality?
4. **Check the data contract** — do DATA constants map to state file?
5. **Verify tool attribution** — every data point cites its source?
6. **Flag any section** where the new report falls below the golden standard

---

## Agent Workflow (Autonomous)

```
1. Agent runs /seo_strategy domain.com
   → Phases 1-5 execute autonomously
   → strategy-state.json saved to projects/{project}/research/seo/
   → Research files: seo-strategy-*.md, cluster-plan-*.md, content-briefs-*.md

2. Agent runs: generate-strategy-report.sh <state-file-path>
   → Reads strategy-state.json
   → Scaffolds Next.js project (package.json, tsconfig, layout, globals.css)
   → Extracts raw data → state-data.ts (with full constant list in header)
   → Copies golden-example template → page.tsx

3. Agent populates page.tsx with real data:
   → Page 1: BRAND (name, domain, colors from brand.json)
   → Page 2: BASELINE, TOOLS_USED, SCHEMAS (from state-data.ts)
   → Page 3: COMPETITORS, KW_DOMINANCE, COMPETITOR_GAPS, KW_LANDSCAPE
             (KW_DOMINANCE + GAPS: agent builds from seo-strategy-*.md competitive analysis)
   → Page 4: KW_IG (silo A), KW_IP (silo B), KW_CE — all keywords grouped by silo
             (agent splits ranked_opportunities by theme from cluster-plan-*.md)
   → Page 5: CLUSTERS (from state-data.ts)
   → Page 6: FIXES_CRITICAL/HIGH/MEDIUM, QUICK_WINS (from state-data.ts)
   → Page 7: REVENUE, TIMELINE (from seo-strategy-*.md)
   → Page 8: SILO_ARTICLES, LINKING_MAP (agent extracts from cluster-plan-*.md)
   → Page 9: WORKED_EXAMPLES (agent writes from content-briefs-*.md)

4. Agent writes all analysis text:
   → "What This Means" callouts on Pages 2-7 (plain English, specific numbers)
   → Page 1 exec summary, key finding, path forward
   → Page 8 writing rules
   → Page 9 anti-cannibalization checklist + red flags

5. Agent verifies rendering at localhost:3000

6. Agent deploys project
   → Client receives PDF-ready strategy report
```

---

## Revision History

| Date | Change | Reason |
|------|--------|--------|
| 2026-02-18 | Initial golden example (acme.com — fictional reference project) | First complete 5-phase pipeline E2E |
| 2026-02-18 | Page 3: Keyword Dominance Matrix + content gaps | Show what competitors rank for |
| 2026-02-18 | Page 4: All 44 keywords in 2-column silo layout | Was only showing top 10 |
| 2026-02-18 | Script: expanded state-data.ts extraction + agent workflow | Document per-page constants |
| 2026-02-19 | Live golden standard expanded to 14 pages (Acme) | 4 rounds visual critique: P4 split, Content Strategy Deep Dive, Use Cases, Deliverables pages added |
| 2026-02-19 | Golden rule learnings documented | Font hierarchy (7px min), density limits (6 cards/page), split/merge rules, iterative critique pipeline |
