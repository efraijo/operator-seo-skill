---
description: Full product page SEO pipeline — audit, spec, cluster plan, print-ready proposal report with quality review and delivery
argument-hint: "<url> [competitor1] [competitor2] ..."
---

# /product-page-report

End-to-end product page SEO report generation. Takes a product URL and produces a client-facing, print-ready PDF proposal covering audit findings, optimization spec, content cluster plan, and implementation roadmap.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/product-page-report — Full product page SEO pipeline → print-ready PDF proposal

USAGE:  /product-page-report <url> [competitor1 competitor2 ...]

INPUTS:
  url           (required)  Product page URL
  competitors   (optional)  Competitor product pages or domains

OUTPUT:
  📊 Print-ready PDF proposal (Next.js app)
     — Audit findings (16-step SOP scorecard)
     — Optimization spec (keywords, meta, headings, schema)
     — Content cluster plan (12-20 articles)
     — Implementation roadmap
  📁 Saved to: projects/{project}/deliverables/seo-report/

TIME:   ~45-75 minutes (fully autonomous)
COST:   ~$2.50 (8-12 Apify calls)

EXAMPLES:
  /product-page-report https://acme.com/products/modular-workbench-starter
  /product-page-report https://example.com/products/widget rockler.com rogue.com
```

## Trigger

User runs `/product-page-report {url}` or asks for "full product page review", "product SEO report", "product page proposal".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no URL argument**, ask questions **one at a time**:

**Q1:**
```
What product page URL should I review? (e.g. https://acme.com/products/modular-workbench-starter)
```

**Q2 (optional):**
```
Any competitors I should include in the analysis? (e.g. competitor1.com competitor2.com)

Or say "find them" and I'll auto-discover via Ahrefs.
```

Then confirm and start:
```
Got it! Running the full product page SEO pipeline for {url} — audit, spec, cluster plan, and print-ready proposal report. Takes ~45-60 min.
```

If the URL was provided as an argument, skip the questions and start immediately.

## Quick Reference

**Full skill**: `skills/product/seo-product-page/SKILL.md`
**Report generator pattern**: `skills/reporting/seo-report-generator/SKILL.md`
**Golden example**: `skills/product/seo-product-page/references/GOLDEN-EXAMPLE.md` + `golden-example-proposal.tsx`
**Quality checklist**: `skills/product/seo-product-page/references/product-page-checklist.md` (12-point)
**Plan template**: `skills/product/seo-product-page/references/plan-template.md`
**Plan tracking**: `projects/{project}/deliverables/product-seo-report/plan.md`

## Inputs

| Input | Required | Default | Example |
|-------|----------|---------|---------|
| URL | Yes | — | `https://acme.com/products/modular-workbench` |
| Competitors | No | Auto-discover via Ahrefs | `rockler.com leevalley.com` |
| Primary keyword | No | Infer from page | `modular workbench` |
| Project name | No | Derive from domain | `acme` |

## Execution Pipeline

> **⚠️ TOKEN EFFICIENCY:** Use `yieldMs: 120000` for Apify scripts, chain sequential scripts in one `exec`, NEVER poll. See `skills/orchestrator/seo-orchestrator/SKILL.md` § "Script Execution Pattern".

```
Phase 0: Pre-Audit Checks (2-3 min) — MANDATORY FIRST
  Tools: Platform detection, YMYL/E-E-A-T check, OOS detection
  Run: Lighthouse desktop + mobile, Ahrefs authority, Semrush DA
  If APIFY_API_TOKEN missing → log WARNING, use web_search fallback
  Save flags to: plan.md notes

Phase 1: Product Research & Keyword Intelligence (10-15 min)
  Agent: Self (SEO)
  Tools: Apify Ahrefs (keywords + competitors) + SERP (PAA + features)
  Save to: projects/{project}/research/seo/product-spec-{product}-{date}.md

Phase 2: Product Page Audit (10-15 min)
  Agent: Self (SEO)
  Tools: 16+ tools (Lighthouse desktop+mobile, broken-links, pa11y, curl,
         web_fetch, schema, headings, security headers, JSON-LD, robots.txt,
         canonical, OOS check, platform detection, Ahrefs, Semrush)
  Save to: projects/{project}/research/seo/product-audit-{product}-{date}.md

Phase 3: Content Cluster Plan (5-10 min)
  Agent: Self (SEO)
  Tools: Ahrefs competitors + SERP gap analysis + estimate-revenue.sh
  Save to: projects/{project}/research/seo/cluster-plan-{product}-{date}.md

Phase 4: Report Generation (15-20 min)
  Agent: dev-coder (Flash) or prod-coder (GPT-5.4)
  Template: Golden example (references/golden-example-proposal.tsx)
  MUST include: OOS warning (if detected), E-E-A-T section (if YMYL),
    revenue projection, platform-specific recs, mobile+desktop CWV
  Save to: projects/{project}/deliverables/product-seo-report/

Phase 4.5: Automated Validation Gate (1 min)
  Tool: scripts/validate-proposal.sh <proposal.tsx> [cluster-plan.md] [plan.md]
  12 automated checks: article count, title length, ©, placeholders, OOS,
    E-E-A-T, revenue, platform recs, mobile/desktop, tool claims, data source, exec summary
  PASS (0 FAILs) → Phase 5 | FAIL → fix before submitting to critic

Phase 5: Quality Review — 12-Point Checklist (5-10 min)
  Agent: quality-critic (GPT-5.2)
  Checklist: references/product-page-checklist.md (12 checks)
  Golden example: references/GOLDEN-EXAMPLE.md (must compare against)
  Pre-gate: validate-proposal.sh must PASS before critic runs
  Max iterations: 2 (critic → coder → critic → coder → flag to user)
  PASS (0 FAILs) → Phase 6 | FAIL → coder fixes → re-review

Phase 6: Delivery (2-5 min)
  Start dev server, verify, provide preview URL + print instructions
```

## Agent Routing

| Phase | Agent | Model | Thinking |
|-------|-------|-------|----------|
| 0-3 | Self / seo-analyst | Pro | high |
| 4 | dev-coder (simple) or prod-coder (complex) | Flash / GPT-5.4 | high / xhigh |
| 5 | quality-critic | GPT-5.2 | xhigh |
| 6 | Coordinator (Flash) | Flash | medium |

## Plan Tracking (NON-NEGOTIABLE)

Create and maintain `plan.md` at:
```
projects/{project}/deliverables/product-seo-report/plan.md
```

### Plan Template

```markdown
# Product Page SEO Report Plan
> URL: {url}
> Project: {project}
> Started: {YYYY-MM-DD HH:MM}
> Status: IN PROGRESS | COMPLETE | BLOCKED

## Phases
- [ ] Phase 0: Pre-Audit Checks — IN PROGRESS
- [ ] Phase 1: Product Research
- [ ] Phase 2: Product Page Audit
- [ ] Phase 3: Content Cluster Plan
- [ ] Phase 4: Report Generation
- [ ] Phase 5: Quality Review
- [ ] Phase 6: Delivery

## Data Files
- research/seo/product-spec-{product}-{date}.md
- research/seo/product-audit-{product}-{date}.md
- research/seo/cluster-plan-{product}-{date}.md

## Blockers
(none)
```

**Update plan.md after EVERY phase completes.** Enables session resumption.

## Report Structure (8 pages, 8.5"×11" print-ready)

```
Page 1: Cover — product name, brand, exec summary, key metrics
Page 2: Current State Audit — health score, category breakdown, tool log
Page 3: Product Page SEO Spec — title, meta, H1-H3, AI blocks, FAR
Page 4: Schema & Technical — JSON-LD stack, CWV, security, accessibility
Page 5: Content Cluster Plan — 12-20 articles, categories, word counts
Page 6: Publication Schedule — 12-week cadence, interlinking rollout
Page 7: Competitive Landscape — keyword opportunities, SERP positions, ROI
Page 8: Action Plan & Timeline — prioritized fixes, 90-day roadmap, CTA
```

## Critical Rules

1. **Create plan.md FIRST** — before any data collection (use `references/plan-template.md`)
2. **Run Phase 0 pre-audit checks** — platform, YMYL, mobile LH, OOS, competitive
3. **Update plan.md after EVERY phase** — enables session resumption
4. **NEVER fabricate metrics** — all data from tool outputs
5. **NEVER claim tools that didn't run** — if Ahrefs/Semrush unavailable, state "web search only"
6. **16+ tools minimum** — all 24 tools in plan-template.md tool log
7. **Golden example** — always reference `golden-example-proposal.tsx` for layout + content patterns
8. **12-point quality checklist** — critic must compare against golden example
9. **Print-ready** — 8.5"×11", overflow:hidden, proper footer positioning (© symbol required!)
10. **Title tag ≤ 60 chars** — validate before inserting into report
11. **Article count consistency** — cluster count must match in plan, action items, and roadmap
12. **Revenue projection required** — run `estimate-revenue.sh` even if using benchmark CVR
13. **Autonomous continuation** — do NOT stop between phases, run the full pipeline

## Estimated Timeline

| Phase | Duration | Agent |
|-------|----------|-------|
| Phase 0: Pre-Audit Checks | 2-3 min | SEO |
| Phase 1: Product Research | 10-15 min | SEO |
| Phase 2: Product Audit | 10-15 min | SEO |
| Phase 3: Cluster Plan | 5-10 min | SEO |
| Phase 4: Report Generation | 15-20 min | dev-coder |
| Phase 5: Quality Review | 5-10 min | quality-critic |
| Phase 6: Delivery | 2-5 min | Coordinator |
| **Total** | **~45-75 min** | |
