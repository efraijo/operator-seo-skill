---
description: Generate a complete client-facing SEO audit report (PDF) for any domain — orchestrates technical audit, competitive analysis, report coding, quality review, and delivery
argument-hint: "<domain> [competitor1] [competitor2] ..."
---

# /generate-seo-report

End-to-end SEO report generation. Takes a domain and produces a 7-page, print-ready PDF proposal.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/generate-seo-report — Generate a client-facing SEO audit report (print-ready PDF)

USAGE:  /generate-seo-report <domain> [competitor1 competitor2 ...]

INPUTS:
  domain        (required)  Target website (e.g. example.com)
  competitors   (optional)  Competitor domains to benchmark against

OUTPUT:
  📊 7-page PDF proposal (Next.js app, print-ready)
     — Cover, Technical, On-Page, AI/A11y, Action Plan, Competitive, SERP/ROI
  📁 Saved to: projects/{project}/deliverables/seo-report/

PHASES:
  1. Technical SEO Audit    (~10-15 min, 12 core tools)
  2. Competitive Analysis   (~10-15 min, Ahrefs + Semrush + SERP)
  3. Report Generation      (~15-20 min, dev-coder builds report)
  4. Quality Review         (~5-10 min, critic checks 7-point checklist)
  5. Refinement             (~5-10 min, if needed — max 2 iterations)
  6. Delivery               (~2-5 min, preview + PDF)

TIME:   ~45-75 minutes (fully autonomous)
COST:   ~$3.00 (12+ Apify calls)

EXAMPLES:
  /generate-seo-report acme.com
  /generate-seo-report maxkickusa.com zyn.com
```

## Trigger

User runs `/generate-seo-report {domain}` or asks for "full SEO review on {site}", "prepare me an SEO report", "generate SEO report for {domain}".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no domain argument**, ask before starting:

```
What domain should I generate an SEO report for? (e.g. acme.com)
```

Optionally ask:
```
Any specific competitors to include in the analysis? (e.g. competitor1.com competitor2.com)

Or say "find them" and I'll auto-discover.
```

Then confirm and start:
```
Got it! Generating a full SEO audit report for {domain}. This includes technical, content, schema, and competitive analysis — delivered as a print-ready PDF. Takes ~45-60 min.
```

If the domain was provided as an argument, skip the question and start immediately.

## Quick Reference

**Full skill**: `skills/reporting/seo-report-generator/SKILL.md`
**Gold standard template**: `projects/acme/deliverables/seo-report/app/proposal.tsx`
**Plan tracking**: `projects/{project}/deliverables/seo-report/plan.md`

## Execution Summary

> **⚠️ TOKEN EFFICIENCY:** Use `yieldMs: 120000` for Apify scripts, chain sequential scripts in one `exec`, NEVER poll. See `skills/orchestrator/seo-orchestrator/SKILL.md` § "Script Execution Pattern".

```
Phase 0: Plan Creation (1 min)
  → Create plan.md from template BEFORE any data collection
  → Save to: projects/{project}/deliverables/seo-report/plan.md
  → ⛔ DO NOT proceed to Phase 1 without plan.md existing

Phase 1: Technical SEO Audit (10-15 min)
  → Run ALL 11 mandatory tools (Lighthouse, broken-links, pa11y, curl, web_fetch, web_search, etc.)
  → Run Tool Verification Gate (see /seo-audit § Tool Verification Gate)
  → Save audit to: projects/{project}/research/seo/audit-{domain}-{date}.md
  → Save execution log to: projects/{project}/research/seo/execution-log-audit-{date}.md
  → Update plan.md: Step 1 status, result, file registry
  → ⛔ GATE 1: Tool Verification Gate must show 11/11 (or 9+/11 with documented failures)
  → ⛔ DO NOT proceed to Phase 2 if <9/11 tools ran

Phase 2: Competitive Analysis (10-15 min)
  → Run Apify Ahrefs + Semrush + SERP scrapers
  → Auto-discover or use provided competitors
  → Append Apify runs to execution log (with run IDs and costs)
  → Save to: projects/{project}/research/seo/competitor-seo-{date}.md
  → Update plan.md: Step 2 status, result, file registry
  → ⛔ GATE 2: Execution log must contain Verification Checksums table
  →   mapping every metric that will appear in the report to a raw tool value.
  →   Complete the checksums table NOW, before Phase 3.
  → ⛔ DO NOT proceed to Phase 3 without verified execution log

Phase 3: Report Generation (15-20 min)
  → Spawn dev-coder with gold standard template + collected data
  → Creates Next.js app at: projects/{project}/deliverables/seo-report/
  → Pages: Cover, Technical, On-Page, AI/A11y, Action Plan, Competitive, SERP/ROI
  → Page count is driven by content density — expect 7-10 pages, NOT forced to 7
  → Update plan.md: Step 3 status, result, file registry
  → ⛔ GATE 3: `npm run build` must exit 0
  → ⛔ GATE 3: Every data constant in proposal.tsx must trace to execution log

Phase 4: Quality Review — Critic → Coder Feedback Loop (5-10 min)
  → Spawn quality-critic with 10-point checklist (see report-plan-template.md § Step 4)
  → Critic MUST read execution log to verify data accuracy
  → Critic saves structured review with FAIL/WARN/PASS tables + line references
  → PASS (0 FAILs) → Phase 6 | FAIL → Phase 5
  → Update plan.md: Step 4 status, result, file registry

Phase 5: Refinement — Coder Fixes from Critic Feedback (5-10 min, if needed)
  → Spawn dev-coder with critic's review file (exact issue table + fix descriptions)
  → Coder fixes all FAIL + WARN items, saves fix log
  → Re-run critic (iteration 2) → PASS → Phase 6 | FAIL → flag to user
  → Max 2 critic→coder iterations
  → Update plan.md: Step 5 status, iteration tracking, result

Phase 6: Delivery (2-5 min)
  → Start dev server, verify, provide preview URL
  → User prints to PDF via browser
  → Update plan.md: Step 6 status, final PDF path, COMPLETE status
```

## Agent Routing

| Phase | Agent | Model | Thinking |
|-------|-------|-------|----------|
| 1-2 | Self / seo-analyst | — | — |
| 3 | dev-coder (simple) or prod-coder (complex) | Flash / GPT-5.4 | high / xhigh |
| 4 | quality-critic | Pro | high |
| 5 | dev-coder | Flash | high |

## Critical Rules

1. **Create plan.md FIRST** — before any data collection. Use template: `skills/references/report-plan-template.md`
2. **Update plan.md after EVERY phase** — change status emoji, fill result field, update file registry
3. **Produce an execution log** — every tool/script/Apify call must be logged per `skills/references/execution-log-schema.md`
4. **NEVER fabricate metrics** — all data from tool outputs, verified via execution log Verification Checksums table
5. **12+ tools minimum** — 11 core audit tools + 3 competitive (Ahrefs, Semrush, SERP). Missing tools = FAIL.
6. **Gold standard template** — always reference the Acme report for layout patterns
7. **Print-ready is a HARD GATE** — 8.5"×11", every page must fit within 1123px content height. Overflow on ANY page = FAIL quality review. Do NOT ship with overflow and suggest "scale to 90%".
8. **Density rules are enforced** — max 6 KPI cards, max 2 tables, max 3 charts per page. See `GOLDEN-RULE-LEARNINGS.md`. If content exceeds 85% page height, SPLIT into two pages. Pages expand (7→9→10) to fit content — never compress content to fit 7 pages.
9. **Quality critic reads execution log** — the critic verifies data accuracy by cross-referencing the execution log, not by trusting the report at face value

## Data Provenance Rule (CRITICAL)

**Every number in the report MUST trace to a tool output in the execution log.** See `skills/references/execution-log-schema.md § Data Provenance Rule` for full details.

Quick reference for the coder building `proposal.tsx`:

- **If a metric is in the execution log** → use the exact raw value
- **If a metric is NOT in the execution log** → omit it OR label it "(estimated)" in the visible PDF
- **NEVER** include traffic dollar values (e.g., "$2.1M/mo") unless the Ahrefs tool returned a "traffic value" field
- **NEVER** include keyword volumes or KD scores unless a keyword research tool was run and logged
- **NEVER** silently round a number to make it look cleaner (e.g., "$2,629,210" → "$2.1M")

The quality critic will cross-reference every data constant against the execution log. Unsourced numbers = FAIL.

---

## Pipeline Artifacts

Every `/generate-seo-report` run MUST produce these files:

| Artifact | Path | Produced By |
|----------|------|-------------|
| Plan | `projects/{project}/deliverables/seo-report/plan.md` | Phase 0 (before any work) |
| Execution Log | `projects/{project}/research/seo/execution-log-audit-{date}.md` | Phases 1-2 (updated incrementally) |
| Technical Audit | `projects/{project}/research/seo/audit-{domain}-{date}.md` | Phase 1 |
| Competitor Analysis | `projects/{project}/research/seo/competitor-seo-{date}.md` | Phase 2 |
| Report App | `projects/{project}/deliverables/seo-report/app/proposal.tsx` | Phase 3 |
| Quality Review | `projects/{project}/research/seo/report-review-{date}-it{N}.md` | Phase 4 |
| Final PDF | `projects/{project}/deliverables/seo-report/{slug}-{date}.pdf` | Phase 6 |
