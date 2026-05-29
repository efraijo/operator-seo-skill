# Golden Example — Product Page SEO Report

> **Source:** HempHouse Find Wunder THC Beverage — Feb 18, 2026
> **File:** `references/golden-example-proposal.tsx`
> **Live project:** `projects/hemphouse/deliverables/product-page-seo-report/`

---

## Purpose

This is the **reference standard** for all future product page SEO reports generated through the `/product-page-report` workflow. The quality critic MUST compare every new report against this golden example when reviewing.

---

## What Makes This the Golden Standard

### 1. Complete 12-Point Checklist Coverage

| # | Check | Status in Golden Example |
|---|-------|--------------------------|
| 1 | Print Fit | 7 pages, all within 8.5"×11" |
| 2 | Data Accuracy | All numbers from 10-tool audit + SERP research |
| 3 | SOP Coverage | All 16 steps scored in scorecard |
| 4 | Readability | "What This Means" on every page, business language |
| 5 | Visual Consistency | Consistent headers/footers, Lucide icons, color palette |
| 6 | Brand & Legal | © symbol, "Confidential", methodology note |
| 7 | Content Cluster | 15 articles, 5 categories, 12-week schedule, anti-spam rules |
| 8 | Narrative Flow | Cover → Audit → Spec → Technical → Cluster → Competitive → Action |
| 9 | Technical Health | H1 check, canonical, broken links, CWV, security headers |
| 10 | E-E-A-T & YMYL | YMYL flagged (THC), E-E-A-T callout with zero signals noted |
| 11 | Competitive Intel | Data source disclosed ("web search analysis"), no false Ahrefs/Semrush claims |
| 12 | Revenue Projection | 3-period ramp-up (Month 3/6/12), stated assumptions (CTR, CVR, AOV) |

### 2. Sections Every Report Must Have

**Page 1 — Cover:**
- Brand logo/mark + "Prepared For" recipient
- 4 KPI cards (Product Score, LCP, Lighthouse SEO, Tools Used)
- Executive summary with key findings + OOS warning + path forward
- "Powered By" footer with tool list

**Page 2 — Current State Audit:**
- Tools Executed list (10/10 with outputs)
- Score by Phase (6 phases with weighted bars)
- Overall Product Score with gradient bar
- 16-Step Audit Score Card (4×4 grid, color-coded PASS/WARN/FAIL)

**Page 3 — SEO Specification:**
- On-Page Elements (URL, Title, Meta, H1 with char counts + warnings)
- LLM Optimization Blocks (AI Definition Block + Quick Answer Block)
- Image Specification (6 images with filenames, alt text, types)

**Page 4 — Schema & Technical SEO:**
- Required Schema Stack (6 types with PRESENT/MISSING badges)
- Core Web Vitals (4 metrics with pass/fail vs targets)
- Security Headers (5 headers with check/X icons)
- **OOS Warning callout** (red box — OutOfStock detected)
- **E-E-A-T / YMYL Flag** (purple box — zero trust signals)

**Page 5 — Content Authority Cluster:**
- 15 articles across 5 categories (table: title, words, volume, KD, week)
- Anti-Spam Publication Rules (5-column dark grid)

**Page 6 — Competitive Landscape:**
- Keyword Opportunities table (5 keywords: volume, KD, intent, position, gap)
- Competitive Reality grid (4 metrics: yours vs theirs + verdict)
- **Projected Revenue Impact** (3-period ramp-up with assumptions)

**Page 7 — Action Plan & Timeline:**
- 3 priority tiers (Critical / High / Medium) with effort + impact
- 90-Day Implementation Roadmap (3 phases: Week 1-2 / 3-4 / 5-12)
- CTA block ("Let's Get Started")
- Methodology footer

### 3. Data Integrity Rules Demonstrated

- Title tag ≤ 60 chars (validated, shortened from original 82)
- Article count consistent: 15 in cluster plan = 15 in action items = 15 in roadmap
- Tool claims match tools actually run (no false Ahrefs/Semrush attribution)
- © symbol in footer (not empty space)
- Platform-specific recommendations (Shopify: Dawn theme, lazy-load, CDN, app bloat)
- OOS status from Product schema flagged in executive summary + technical page

### 4. Key Patterns the Critic Should Verify

**Every "What This Means" callout must:**
- Use plain English (no unexplained jargon)
- State the business impact (not just the technical finding)
- Reference specific numbers from the audit

**Every action item must:**
- Include estimated effort (time)
- Include business impact (why it matters)
- Be platform-specific if performance-related

**Revenue projection must:**
- State all assumptions explicitly
- Use realistic CTR curves (not 100% of search volume)
- Account for ramp-up period (content doesn't rank instantly)
- Note it's conservative / single-product attribution

---

## How the Critic Should Use This

1. **Read this file** before reviewing any new report
2. **Open `golden-example-proposal.tsx`** side-by-side with the new report
3. **Compare section by section** — is every section present? Same quality?
4. **Check the 12-point checklist** against both reports
5. **Flag any section** where the new report falls below the golden standard

---

## Revision History

| Date | Change | Reason |
|------|--------|--------|
| 2026-02-18 | Initial golden example (HempHouse) | First complete 12-point audit |
| 2026-02-18 | Added E-E-A-T, OOS, revenue projection, platform detection | Post-audit CMO review revealed gaps |
