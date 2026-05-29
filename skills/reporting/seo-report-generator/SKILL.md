---
name: seo-report-generator
description: >
user-invocable: false
  End-to-end SEO report generation skill. Takes a domain name and produces a client-facing,
  print-ready PDF proposal (Next.js/Tailwind). Orchestrates data collection, competitive analysis,
  report coding, quality review, and delivery. Fully replicable — same input produces same quality output.
metadata:
  {
    "openclaw":
      {
        "emoji": "📊",
        "requires": { "tools": ["bash", "read_file", "write_file", "sessions_spawn"] },
      },
  }
---

# SEO Report Generator

Produces a client-facing, print-ready SEO audit report as a Next.js application (PDF via browser print).
This skill orchestrates the full pipeline: data collection → competitive analysis → report generation → quality review → delivery.

---

## ⚠️ CRITICAL: Plan Tracking (NON-NEGOTIABLE)

**You MUST create and maintain a `plan.md` file throughout execution.** This is your tracking artifact — it survives session breaks and enables resumption.

### Plan File Location

```
${AGENT_WORKSPACE:-$HOME/.claude/workspace}/projects/{project}/deliverables/seo-report/plan.md
```

### Plan Format

```markdown
# SEO Report Generation Plan
> Domain: {domain}
> Project: {project}
> Started: {YYYY-MM-DD HH:MM}
> Status: IN PROGRESS | COMPLETE | BLOCKED

## Phases
- [x] Phase 1: Technical SEO Audit — DONE ({date})
- [x] Phase 2: Competitive Analysis — DONE ({date})
- [ ] Phase 3: Report Generation — IN PROGRESS
- [ ] Phase 4: Quality Review
- [ ] Phase 5: Refinement
- [ ] Phase 6: Delivery

## Data Files
- research/seo/audit-{domain}-{date}.md — Technical audit findings
- research/seo/competitor-seo-{date}.md — Competitive analysis
- /tmp/seo-*.json — Raw Apify data (ephemeral)

## Blockers
(none)

## Notes
{any important context for resumption}
```

**Update plan.md after EVERY phase completes.** If a session breaks, the next session reads plan.md to resume.

---

## ⚠️ CRITICAL: Autonomous Continuation (NON-NEGOTIABLE)

**The coordinator MUST NOT end its turn or wait for user input between phases.** When a subagent completes and announces its result:

1. Read the subagent's output file (the path is in plan.md)
2. Verify the completion gate passed
3. Update plan.md (mark phase DONE, mark next phase IN PROGRESS)
4. Brief the user: "Phase N complete. Starting Phase N+1."
5. **Immediately spawn the next phase** — do NOT stop

The entire 6-phase pipeline runs as one continuous orchestration. The user triggered it once; you finish it.

**If the session breaks mid-workflow**, the heartbeat (every 30m) checks HEARTBEAT.md which scans for stalled plan.md files and resumes them.

---

## Trigger

User says any of:
- "full SEO review on {site}"
- "prepare me an SEO report for {site}"
- "generate SEO report for {domain}"
- `/generate-seo-report {domain}`

## Inputs

| Input | Required | Default | Example |
|-------|----------|---------|---------|
| Domain | Yes | — | `acme.com` |
| Competitors | No | Auto-discover via Ahrefs | `grin.co aspire.io creatoriq.com` |
| Target keywords | No | Infer from site content/niche | `creator intelligence platform` |
| Project name | No | Derive from domain | `acme` |

---

## Phase 1: Technical SEO Audit

**Agent**: Self (SEO analyst) or spawn `seo-analyst` agent
**Skill**: `skills/audits/seo-audit/SKILL.md`
**Save to**: `projects/{project}/research/seo/audit-{domain}-{YYYY-MM-DD}.md`

### Steps

Run ALL of these tools (no shortcuts):

```bash
# Core tools (Steps 1-11)
web_fetch({ url: "https://{domain}" })                    # Rendered content
curl -sL "https://{domain}" > /tmp/seo-page.html          # Raw HTML
curl -sI "https://{domain}"                                # Security headers
curl -sL "https://{domain}/robots.txt"                     # Robots directives
curl -sL "https://{domain}/sitemap.xml"                    # Sitemap
curl -sL "https://{domain}/llms.txt"                       # AI search check
skills/scripts/run-lighthouse.sh "https://{domain}"    # Lighthouse scores + CWV
skills/scripts/run-broken-links.sh "https://{domain}"  # Broken links
skills/scripts/run-accessibility.sh "https://{domain}" # WCAG2AA audit
skills/scripts/run-sitemap-gen.sh "https://{domain}"   # Crawl-generated sitemap
web_search({ query: "site:{domain}" })                     # Index coverage
web_search({ query: "{brand name}" })                      # Brand SERP presence
```

### Mandatory Output Template

Your audit file MUST include ALL of the following sections. The dev-coder in Phase 3 reads this file to populate report constants — if a section is missing, the report will have gaps. **Copy this template and fill in every field.**

```markdown
# Technical SEO Audit: {domain}
> Generated: {date} | Domain: {domain} | Project: {project}

## Summary
{1-2 paragraph executive summary of key findings}

## Health Score
**Overall: {score}/100** (weighted: Performance 25%, On-Page 20%, Technical 20%, Content 15%, Security 10%, Accessibility 10%)

| Category | Score | Weight | Weighted |
|----------|-------|--------|----------|
| Performance | {0-100} | 25% | {calculated} |
| On-Page SEO | {0-100} | 20% | {calculated} |
| Technical | {0-100} | 20% | {calculated} |
| Content Quality | {0-100} | 15% | {calculated} |
| Security | {0-100} | 10% | {calculated} |
| Accessibility | {0-100} | 10% | {calculated} |

## Tool Execution Log
| # | Tool | Status | Key Output |
|---|------|--------|------------|
| 1 | web_fetch | ✅/❌ | {1-line summary} |
| 2 | curl (raw HTML) | ✅/❌ | {size, status code} |
| 3 | curl -sI (headers) | ✅/❌ | {key headers found/missing} |
| 4 | curl robots.txt | ✅/❌ | {allow/disallow rules} |
| 5 | curl sitemap.xml | ✅/❌ | {page count} |
| 6 | curl llms.txt | ✅/❌ | {found/missing} |
| 7 | Lighthouse | ✅/❌ | {perf score mobile/desktop} |
| 8 | Broken link checker | ✅/❌ | {total checked, broken count} |
| 9 | pa11y (a11y) | ✅/❌ | {score, critical issues} |
| 10 | Sitemap-gen (crawl) | ✅/❌ | {pages discovered} |
| 11 | web_search site:{domain} | ✅/❌ | {indexed page count} |
| 12 | web_search "{brand}" | ✅/❌ | {SERP position, featured?} |

## Performance & Core Web Vitals
| Metric | Mobile | Desktop | Status |
|--------|--------|---------|--------|
| Performance Score | {}/100 | {}/100 | {emoji} |
| LCP | {}s | {}s | {emoji} |
| CLS | {} | {} | {emoji} |
| TBT | {}ms | {}ms | {emoji} |
| Speed Index | {}s | {}s | {emoji} |
| FCP | {}s | {}s | {emoji} |

{Key performance issues paragraph}

## On-Page SEO (Per-Page Breakdown)
| Page | URL | Title | Meta Description | H1 | Status |
|------|-----|-------|-----------------|-----|--------|
| Homepage | / | {title text} | {meta text} | {h1 text} | ✅/⚠️/❌ |
| {Page 2} | /{path} | {title} | {meta} | {h1} | ✅/⚠️/❌ |
{...repeat for all pages in sitemap}

**Title tag lengths**: {range}
**Meta description lengths**: {range}
**Duplicate titles**: {count}
**Missing H1s**: {count}

## E-E-A-T Signals
| Signal | Present? | Evidence |
|--------|----------|----------|
| Author attribution | ✅/❌ | {details} |
| About page | ✅/❌ | {details} |
| Contact info | ✅/❌ | {details} |
| Trust signals (reviews, certifications) | ✅/❌ | {details} |
| Content freshness indicators | ✅/❌ | {details} |
| External citations/references | ✅/❌ | {details} |

## Schema / JSON-LD
```json
{paste any JSON-LD blocks found, or "None detected"}
```
**Schema types found**: {list or "None"}
**Recommended schemas**: {Organization, Product, LocalBusiness, FAQ, etc.}

## Security Headers
| Header | Status | Value |
|--------|--------|-------|
| HTTPS | ✅/❌ | {details} |
| HSTS | ✅/❌ | {max-age value} |
| Content-Security-Policy | ✅/❌ | {value or "Missing"} |
| X-Frame-Options | ✅/❌ | {value or "Missing"} |
| X-Content-Type-Options | ✅/❌ | {value or "Missing"} |
| Referrer-Policy | ✅/❌ | {value or "Missing"} |

## Broken Links
**Total checked**: {count}
**Broken**: {count}
| URL | Status Code | Found On |
|-----|-------------|----------|
| {url} | {code} | {page} |

## Accessibility
**Score**: {}/100
**Standard**: WCAG2AA
| Issue | Severity | Count | Details |
|-------|----------|-------|---------|
| {issue} | {Critical/Serious/Moderate} | {n} | {details} |

## GEO / AI Search Readiness
| Check | Status | Details |
|-------|--------|---------|
| robots.txt allows AI crawlers | ✅/❌ | {details} |
| llms.txt present | ✅/❌ | {details} |
| Brand ranks for brand name | ✅/❌ | {SERP position} |
| Structured data for AI extraction | ✅/❌ | {details} |

## Sitemap Comparison
| Source | Page Count | Pages |
|--------|-----------|-------|
| Declared (sitemap.xml) | {n} | {list} |
| Crawled (sitemap-gen) | {n} | {list} |
| Indexed (site: search) | {n} | {list} |

**Gap**: {n} pages in sitemap but not indexed

## Action Items

### Critical (Fix within 7 days)
1. {action} — {reason}

### High Priority (Fix within 30 days)
1. {action} — {reason}

### Medium Priority
1. {action} — {reason}
```

### Phase 1 Completion Gate

**Do NOT mark Phase 1 as DONE until all boxes are checked:**

- [ ] Health score calculated with 6 category scores
- [ ] All 12 tools ran and logged in the Tool Execution Log
- [ ] Per-page on-page SEO breakdown (title, meta, H1 for each page)
- [ ] E-E-A-T signals table filled in
- [ ] Schema/JSON-LD section filled in (even if "None detected")
- [ ] Sitemap comparison table has all 3 rows (declared, crawled, indexed)
- [ ] Action items have at least 1 item per priority tier
- [ ] File saved to correct path: `projects/{project}/research/seo/audit-{domain}-{date}.md`

**Update plan.md**: Mark Phase 1 as DONE, list the saved file path.

---

## Phase 2: Competitive Analysis

**Agent**: Self or spawn `seo-analyst` agent
**Skill**: `commands/competitor-seo.md`
**Save to**: `projects/{project}/research/seo/competitor-seo-{YYYY-MM-DD}.md`

### ⚠️ CRITICAL: Use Apify Tools — NOT web_search

**You MUST use the Apify Ahrefs, Semrush, and SERP scripts for competitive data.** Do NOT substitute `web_search` for Apify tools. `web_search` produces estimates; Apify produces verified metrics. If an Apify tool fails, log the failure and retry once. Only fall back to `web_search` if the Apify tool fails twice — and mark data as "Estimated" in the output.

### Steps

```bash
# Step 1: Your site — Ahrefs full overview (MANDATORY — provides DR, backlinks, traffic)
skills/scripts/run-apify-ahrefs.sh {domain} full us "" /tmp/seo-your-ahrefs.json

# Step 2: Your site — Semrush authority (MANDATORY — provides Authority Score)
skills/scripts/run-apify-semrush-da.sh {domain} --preset authority --output /tmp/seo-your-semrush.json

# Step 3: Auto-discover competitors (or use provided list)
# Parse competitors from Ahrefs response, supplement with web_search

# Step 4: Bulk Semrush comparison (MANDATORY — cross-validates authority)
skills/scripts/run-apify-semrush-da.sh {domain} {comp1} {comp2} {comp3} --preset authority --output /tmp/seo-bulk-semrush.json

# Step 5: Ahrefs authority + traffic for each competitor (MANDATORY)
for comp in {comp1} {comp2} {comp3}; do
  skills/scripts/run-apify-ahrefs.sh $comp authority us "" /tmp/seo-$comp-auth.json
  skills/scripts/run-apify-ahrefs.sh $comp traffic us "" /tmp/seo-$comp-traffic.json
done

# Step 6: SERP position check (MANDATORY — 3-5 target keywords)
skills/scripts/run-apify-serp.sh "{kw1}" "{kw2}" "{kw3}" --country us --output /tmp/seo-serp.json
```

### Mandatory Output Template

Your competitive analysis file MUST include ALL of the following sections. The dev-coder in Phase 3 reads this file to populate Pages 5-7 — if a section is missing, the report will have gaps. **Copy this template and fill in every field.**

```markdown
# Competitive SEO Analysis: {domain}
> Generated: {date} | Domain: {domain} | Project: {project}

## Summary
{1-2 paragraph overview of competitive position}

## Your Site Baseline
| Metric | Value | Source |
|--------|-------|--------|
| Domain Rating (DR) | {0-100} | Ahrefs |
| Authority Score | {0-100} | Semrush |
| Organic Traffic (monthly) | {number} | Ahrefs |
| Referring Domains | {number} | Ahrefs |
| Backlinks | {number} | Ahrefs |
| Traffic Value ($/mo) | ${number} | Ahrefs |

## Competitor Comparison
| Metric | {Your Domain} | {Comp 1} | {Comp 2} | {Comp 3} |
|--------|--------------|----------|----------|----------|
| DR | {} | {} | {} | {} |
| Authority Score | {} | {} | {} | {} |
| Organic Traffic | {} | {} | {} | {} |
| Referring Domains | {} | {} | {} | {} |
| Backlinks | {} | {} | {} | {} |
| Traffic Value | ${} | ${} | ${} | ${} |
| Top Country | {} | {} | {} | {} |

## Industry Benchmarks
| Metric | Your Site | Industry Avg | Gap |
|--------|-----------|-------------|-----|
| DR | {} | {} | {} |
| Authority Score | {} | {} | {} |
| Organic Traffic | {} | {} | {} |
| Referring Domains | {} | {} | {} |

## Keyword Opportunities (8-10 keywords)
| # | Keyword | Monthly Volume | Difficulty | Your Position | Top Competitor | Gap |
|---|---------|---------------|------------|--------------|----------------|-----|
| 1 | {keyword} | {vol} | {KD 0-100} | {pos or "Not ranking"} | {domain @ pos} | {analysis} |
| 2 | {keyword} | {vol} | {KD} | {pos} | {domain @ pos} | {analysis} |
{...8-10 rows}

## SERP Positions
| Keyword | Pos 1 | Pos 2 | Pos 3 | Your Position |
|---------|-------|-------|-------|--------------|
| {kw1} | {domain} | {domain} | {domain} | {pos or "Not ranking"} |
| {kw2} | {domain} | {domain} | {domain} | {pos} |
| {kw3} | {domain} | {domain} | {domain} | {pos} |

## Traffic Value & ROI Projection
| Scenario | Timeline | Projected Traffic | Est. Value |
|----------|----------|-------------------|------------|
| Current state | Now | {traffic} | ${value}/mo |
| Quick wins (fix critical issues) | 3 months | {traffic} | ${value}/mo |
| Full optimization | 6-12 months | {traffic} | ${value}/mo |

**ROI basis**: {explain calculation — e.g., "Based on {industry} avg CPC of ${X}, reaching competitor avg traffic of {Y} would be worth ${Z}/mo in equivalent ad spend"}

## Data Sources
| # | Tool | Target | Status |
|---|------|--------|--------|
| 1 | Apify Ahrefs | {domain} (full) | ✅/❌ |
| 2 | Apify Semrush | {domain} (authority) | ✅/❌ |
| 3 | Apify Ahrefs | {comp1} (authority + traffic) | ✅/❌ |
| 4 | Apify Ahrefs | {comp2} (authority + traffic) | ✅/❌ |
| 5 | Apify Ahrefs | {comp3} (authority + traffic) | ✅/❌ |
| 6 | Apify Semrush | Bulk comparison | ✅/❌ |
| 7 | Apify SERP | {n} keywords | ✅/❌ |
```

### Phase 2 Completion Gate

**Do NOT mark Phase 2 as DONE until all boxes are checked:**

- [ ] Your site baseline metrics filled in (DR, Authority, Traffic, Backlinks, Ref Domains, Traffic Value)
- [ ] 3-5 competitors identified with full comparison table
- [ ] Industry benchmarks calculated with gap analysis
- [ ] 8-10 keyword opportunities with volume, difficulty, and positions
- [ ] SERP positions for 3+ target keywords
- [ ] Traffic value and ROI projection with 3 scenarios
- [ ] **Apify tools actually executed** — Data Sources table must show Apify Ahrefs, Apify Semrush, and Apify SERP runs (NOT just web_search). If any Apify tool was unavailable, log the failure reason and mark the metric as "Estimated (fallback)"
- [ ] File saved to correct path: `projects/{project}/research/seo/competitor-seo-{date}.md`

**Update plan.md**: Mark Phase 2 as DONE.

---

## Phase 3: Report Generation

**Agent**: `dev-coder` (Flash) or `prod-coder` (GPT-5.4) for complex layouts
**Template**: `projects/acme/deliverables/seo-report/app/proposal.tsx` (gold standard for audit reports)

> **Note:** For strategy reports (9-page), use the golden-example template system instead:
> - `skills/templates/strategy-report/golden-example-strategy-report.tsx`
> - `skills/templates/strategy-report/GOLDEN-EXAMPLE.md` (data contract)
> - `skills/templates/strategy-report/generate-strategy-report.sh` (scaffold script)
> See `skills/commands/seo-strategy.md` Phase 6 for the full workflow.

### Spawn Instructions

```
Read skills/reporting/seo-report-generator/SKILL.md (Phase 3 section).

Create a client-facing SEO audit report as a Next.js application.

Project location: ${AGENT_WORKSPACE:-$HOME/.claude/workspace}/projects/{project}/deliverables/seo-report/

TEMPLATE: Copy the structure from projects/acme/deliverables/seo-report/ but DO NOT copy the data.
The Acme report is the gold standard for layout, styling, and structure.

DATA: Read these files and extract all metrics:
- projects/{project}/research/seo/audit-{domain}-{date}.md
- projects/{project}/research/seo/competitor-seo-{date}.md

BRAND: Update the BRAND constant with the client's branding:
- name, tagline, colors (primary, secondary, accent)

STRUCTURE (7 pages, 8.5"×11" print-ready):
- Page 1: Cover — logo, title, exec summary with competitive context, key stats
- Page 2: Data Sources & Technical — tools table, category scores, broken links, Lighthouse, CWV
- Page 3: On-Page SEO, Content & Schema — SEO elements, E-E-A-T, schema, security
- Page 4: AI Search, Accessibility & Indexation — GEO, robots, a11y, sitemap comparison
- Page 5: Action Plan — benchmarks, prioritized fixes with code snippets, score roadmap, CTA
- Page 6: Competitive Landscape — competitor table, keyword opportunities, authority gap
- Page 7: SERP Analysis & ROI — SERP positions, traffic value, ROI projections, methodology

CRITICAL REQUIREMENTS:
1. Every page has header ("Acme | SEO Audit Report") and footer ("© 2026 {Company} Inc.")
2. Print styles: height: 11in, padding: 0.35in 0.4in, overflow: hidden, page-break-after: always
3. Screen styles: Same height/padding, box-shadow for preview
4. "What This Means" callouts on Pages 2, 5, 6 — plain English for CMO audience
5. Methodology note on Page 7 — lists all tools with dates
6. All competitor data must come from the research files — NEVER fabricate
7. Use lucide-react icons, Tailwind CSS, Inter font

Save the complete proposal.tsx file. Do not create separate component files.
```

### Scaffolding (if project doesn't exist yet)

If the deliverables/seo-report directory doesn't exist, the coder must also create:
- `package.json` (next, react, react-dom, lucide-react, tailwindcss, postcss, autoprefixer)
- `next.config.mjs`
- `tailwind.config.js`
- `postcss.config.js`
- `tsconfig.json`
- `app/layout.tsx`
- `app/page.tsx` (imports proposal.tsx)
- `app/globals.css` (Tailwind directives)

Then run: `cd {project-dir}/deliverables/seo-report && npm install`

**Update plan.md**: Mark Phase 3 as DONE.

---

## Phase 4: Quality Review (Critic → Coder Feedback Loop)

**Agent**: `quality-critic`
**Skill**: `skills/quality-critic/SKILL.md`
**Pattern**: Generate → Review → Refine (from TOOLS.md)

This phase implements the mandatory critic feedback loop. The quality-critic reviews the report and produces structured, actionable feedback that feeds directly into the coder for fixes.

### Step 4a: Start Dev Server

Before spawning the critic, ensure the report is running:
```bash
cd ${AGENT_WORKSPACE:-$HOME/.claude/workspace}/projects/{project}/deliverables/seo-report && npm run dev
```

### Step 4b: Spawn Quality Critic

```
Read skills/quality-critic/SKILL.md for the general evaluation framework.
Read skills/quality-critic/references/seo-report-checklist.md for the SEO-specific 7-point checklist and output format.

Review the SEO audit report at http://localhost:3000 for client-facing quality.
This is a 7-page print-ready PDF proposal that will be shown to a CMO.

SOURCE FILES (cross-reference ALL numbers against these):
- projects/{project}/research/seo/audit-{domain}-{date}.md
- projects/{project}/research/seo/competitor-seo-{date}.md

GOLD STANDARD (compare layout/styling):
- projects/acme/deliverables/seo-report/app/proposal.tsx

REPORT FILE (the code to review):
- projects/{project}/deliverables/seo-report/app/proposal.tsx

Follow the 7-point checklist in seo-report-checklist.md exactly:
1. Print Fit, 2. Data Accuracy, 3. Readability, 4. Visual Consistency,
5. Spacing & Alignment, 6. Brand & Legal, 7. Narrative Flow

Save review to: projects/{project}/research/seo/report-review-{date}.md
Use the MANDATORY output format from the checklist (FAIL/WARN/PASS tables with line references).
```

### Step 4c: Read Critic Results

After the critic returns, read: `projects/{project}/research/seo/report-review-{date}.md`

- **If PASS (0 FAIL items)**: Skip Phase 5, proceed to Phase 6.
- **If FAIL (1+ FAIL items)**: Proceed to Phase 5 with the exact findings table.

**Update plan.md**: Mark Phase 4 as DONE with grade.

---

## Phase 5: Refinement (Critic Feedback → Coder Fixes)

**Agent**: `dev-coder`
**Trigger**: Only if Phase 4 returns FAIL
**Max iterations**: 2 (critic → coder → critic → coder → flag to user if still failing)

### Step 5a: Spawn Coder with Critic Feedback

```
Fix the SEO report based on the quality critic's review.

REVIEW FILE (read this FIRST — it contains the exact issues to fix):
projects/{project}/research/seo/report-review-{date}.md

REPORT FILE (the file to edit):
projects/{project}/deliverables/seo-report/app/proposal.tsx

INSTRUCTIONS:
1. Read the review file completely
2. Fix ALL items in the "FAIL Items" table — these are mandatory
3. Fix ALL items in the "WARN Items" table — these are recommended
4. Do NOT change anything that was marked PASS
5. For each fix, verify the change doesn't break adjacent content

After fixing, start the dev server and verify clean compilation:
cd ${AGENT_WORKSPACE:-$HOME/.claude/workspace}/projects/{project}/deliverables/seo-report && npm run dev

Save a brief fix log to: projects/{project}/research/seo/report-fixes-{date}.md
Format:
| # | Issue | Fix Applied | Status |
|---|-------|-------------|--------|
| 1 | Footer overflow on Page 2 | Reduced mb-2 to mb-1.5 | ✅ Fixed |
```

### Step 5b: Re-run Quality Review (Iteration 2)

After the coder finishes, spawn the quality-critic again with the same instructions as Step 4b, but add:

```
This is iteration 2. Previous review: projects/{project}/research/seo/report-review-{date}.md
Fix log: projects/{project}/research/seo/report-fixes-{date}.md

Focus on verifying the previously-reported FAIL items are now fixed.
Only report NEW issues if they exist.
```

### Step 5c: Decision Gate

- **Iteration 2 PASS**: Proceed to Phase 6.
- **Iteration 2 FAIL**: Flag remaining items to user with the review file path. Do not loop further — human judgment needed.

**Update plan.md**: Mark Phase 5 as DONE, note iteration count.

---

## Phase 6: Delivery

### Steps

1. Start dev server: `cd {project-dir}/deliverables/seo-report && npm run dev`
2. Verify clean compilation (no errors)
3. Provide the user with:
   - Preview URL (localhost:3000)
   - Print instructions ("Click Download PDF or Cmd+P → Save as PDF")
   - Summary of key findings

### Final plan.md Update

```markdown
## Phases
- [x] Phase 1: Technical SEO Audit — DONE
- [x] Phase 2: Competitive Analysis — DONE
- [x] Phase 3: Report Generation — DONE
- [x] Phase 4: Quality Review — PASS
- [x] Phase 5: Refinement — SKIPPED (passed review)
- [x] Phase 6: Delivery — DONE

> Status: COMPLETE
> Report: projects/{project}/deliverables/seo-report/
> Preview: http://localhost:3000
```

---

## Quality Gates

1. **NEVER fabricate data** — all metrics must trace to a tool output file
2. **Minimum 12 tools** for a complete report (9 core + 3 competitive)
3. **All 7 pages** must fit within 8.5"×11" when printed
4. **Footer on every page** — "© {year} {Company Name}"
5. **"What This Means" callouts** on at least 3 pages
6. **Methodology section** on the final page listing all tools + dates
7. **plan.md** must be updated after every phase

## Reference: Gold Standard Template

The Acme SEO report is the gold standard for layout and quality:
```
projects/acme/deliverables/seo-report/app/proposal.tsx
```

Study this file before generating any new report. Key patterns:
- **PageWrapper component** — handles header/footer/page structure
- **SectionHeader component** — consistent section titles
- **Print styles** — exact 8.5"×11" with overflow:hidden
- **Data constants** at the top — all report data in one place
- **Inline data** in JSX — for page-specific content that doesn't repeat
- **Dark sections** for high-impact data (competitors, broken links)
- **Light cards** for detailed findings
- **Gradient backgrounds** for callouts and insights

## Estimated Timeline

| Phase | Duration | Agent |
|-------|----------|-------|
| Phase 1: Technical Audit | 10-15 min | SEO analyst |
| Phase 2: Competitive Analysis | 10-15 min | SEO analyst |
| Phase 3: Report Generation | 15-20 min | dev-coder / prod-coder |
| Phase 4: Quality Review | 5-10 min | quality-critic |
| Phase 5: Refinement | 5-10 min (if needed) | dev-coder |
| Phase 6: Delivery | 2-5 min | Coordinator |
| **Total** | **~45-75 min** | |
