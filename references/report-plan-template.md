# {Report Title}
> Pipeline: /generate-seo-report | Domain: {domain} | Project: {project}
> Skill: skills/commands/generate-seo-report.md
> Started: {YYYY-MM-DD HH:MM} | Status: {IN PROGRESS / COMPLETE / BLOCKED}

## Steps

### Step 1: Technical SEO Audit — {status emoji} {status}
- **agentId**: seo-analyst (self)
- **thinking**: high
- **input**:
  - Domain: {domain}
  - Focus: full audit (technical + content + schema + CWV + GEO)
- **tools required**: 11 mandatory (web_fetch, curl HTML, curl headers, curl robots.txt, curl sitemap.xml, Lighthouse, broken-link-checker, pa11y, sitemap-gen, web_search site:, web_search brand)
- **output**:
  - projects/{project}/research/seo/audit-{domain}-{date}.md
  - projects/{project}/research/seo/execution-log-audit-{date}.md
- **gate**: All 11 tools logged in execution log. Zero fabricated metrics. Health score calculated with weighted formula.
- **result**: _(fill after completion — include health score and critical findings count)_

---

#### GATE 1: Tool Verification Checkpoint

**⛔ STOP HERE. Do NOT proceed to Step 2 until this gate passes.**

Fill in this table by reviewing the execution log you just wrote:

```
TOOL VERIFICATION GATE — Step 1
================================
 #  | Tool                 | Ran? | Has output? | In exec log?
----|----------------------|------|-------------|-------------
  1 | web_fetch            |      |             |
  2 | curl (HTML)          |      |             |
  3 | curl (headers)       |      |             |
  4 | curl (robots)        |      |             |
  5 | curl (sitemap)       |      |             |
  6 | Lighthouse           |      |             |
  7 | broken-link-checker  |      |             |
  8 | pa11y                |      |             |
  9 | sitemap-generator    |      |             |
 10 | web_search (site:)   |      |             |
 11 | web_search (brand)   |      |             |

PASS: __ / 11 ran  |  __ / 11 have output  |  __ / 11 logged
VERDICT: {PASS / CONDITIONAL PASS / FAIL}
```

**Rules:**
- 11/11 = PASS — proceed to Step 2
- 9-10/11 = CONDITIONAL PASS — proceed only if failures are documented with exact error messages. "Inferred from another tool" or "used previous baseline" = FAIL, not conditional pass.
- <9/11 = FAIL — retry failed tools before proceeding. If tool fails twice, escalate to user.

---

### Step 2: Competitive Analysis — {status emoji} {status}
- **agentId**: seo-analyst (self)
- **thinking**: high
- **input**:
  - Domain: {domain}
  - Competitors: {list or "auto-discover"}
- **tools required**: Apify Ahrefs (domain + competitors), Apify Semrush, Apify SERP (3+ keywords)
- **output**:
  - projects/{project}/research/seo/competitor-seo-{date}.md
  - Execution log entries appended to: projects/{project}/research/seo/execution-log-audit-{date}.md
- **gate**: Competitor data sourced from Apify runs (not fabricated). Run IDs logged. At least 3 competitors benchmarked. 8+ keyword opportunities identified.
- **result**: _(fill after completion — include competitor count, DR range, keyword count)_

---

#### GATE 2: Execution Log Completeness Checkpoint

**⛔ STOP HERE. Do NOT proceed to Step 3 until this gate passes.**

Before generating the report, verify the execution log is complete:

```
EXECUTION LOG COMPLETENESS — Step 2
=====================================
1. [ ] Execution log file exists at expected path
2. [ ] All Step 1 tools logged (11 entries minimum)
3. [ ] All Step 2 Apify runs logged with run IDs and costs
4. [ ] Verification Checksums table is present and populated
5. [ ] Every metric that will appear in the report has a checksum row
6. [ ] Summary section shows total tools, missing tools, and errors

VERDICT: {PASS / FAIL}
```

**Rules:**
- All 6 checks must pass to proceed.
- If Verification Checksums table is missing, STOP and create it now. Do NOT proceed to report generation without it — the critic will reject the report.

---

### Step 3: Report Generation — {status emoji} {status}
- **agentId**: dev-coder
- **thinking**: high
- **input**:
  - Audit report from Step 1
  - Competitor report from Step 2
  - Gold standard template: projects/acme/deliverables/seo-report/app/proposal.tsx
  - Golden rules: skills/seo/deliverables/seo-report/GOLDEN-RULE-LEARNINGS.md
- **output**:
  - projects/{project}/deliverables/seo-report/app/proposal.tsx
  - projects/{project}/deliverables/seo-report/ (full Next.js app)
- **density rules** (from GOLDEN-RULE-LEARNINGS.md):
  - Max 6 KPI cards per page
  - Max 3 charts per page
  - Max 2 tables (8 rows each) per page
  - Max 4 text paragraphs per page
  - Split trigger: if content exceeds 85% of page height, split into two pages
  - Nothing below 7px font size
- **gate**: `npm run build` succeeds. Data constants match audit + competitor report values exactly. Page count accommodates density rules (expect 7-10 pages, not forced to 7).
- **result**: _(fill after completion — include page count and build status)_

---

#### GATE 3: Build & Data Integrity Checkpoint

**⛔ STOP HERE. Do NOT proceed to Step 4 until this gate passes.**

```
BUILD & DATA INTEGRITY — Step 3
=================================
1. [ ] `npm run build` exits 0 (no errors)
2. [ ] Page count: __ pages (document actual count, not target)
3. [ ] Per-page density check:
       Page 1: __ cards, __ tables, __ charts — within limits? [ ]
       Page 2: __ cards, __ tables, __ charts — within limits? [ ]
       (repeat for each page)
4. [ ] Spot-check 5 metrics in proposal.tsx against execution log:
       Metric 1: {name} — proposal says __ , exec log says __ — match? [ ]
       Metric 2: {name} — proposal says __ , exec log says __ — match? [ ]
       Metric 3: {name} — proposal says __ , exec log says __ — match? [ ]
       Metric 4: {name} — proposal says __ , exec log says __ — match? [ ]
       Metric 5: {name} — proposal says __ , exec log says __ — match? [ ]

VERDICT: {PASS / FAIL}
```

**Rules:**
- Build must succeed. No "build fails but the HTML looks fine."
- If any density limit is exceeded, split that page NOW before sending to critic.
- If any metric doesn't match, fix proposal.tsx NOW.

---

### Step 4: Quality Review — {status emoji} {status}
- **agentId**: quality-critic
- **thinking**: high
- **input**:
  - Generated report: projects/{project}/deliverables/seo-report/app/proposal.tsx
  - Audit report from Step 1
  - Competitor report from Step 2
  - Execution log from Steps 1-2
- **output**:
  - projects/{project}/research/seo/report-review-{date}-it{N}.md
- **checklist** (7-point + 3 new):
  1. Print Fit — every page renders within 8.5"×11" (1123px height). HARD GATE: overflow on ANY page = FAIL.
  2. Data Accuracy — every metric in proposal.tsx traced to execution log via Verification Checksums
  3. Readability — "What This Means" callout on every data-heavy page
  4. Visual Consistency — headers, footers, fonts, colors, icons match brand
  5. Brand & Legal — correct spelling, colors, copyright, methodology footer
  6. Narrative Flow — coherent story arc with clear CTA on final page
  7. Spacing & Alignment — no orphan cards, consistent padding, no visual breaks
  8. **Execution Log Verification** (NEW) — critic reads execution log, confirms all required tools were run, flags any missing tools
  9. **Density Compliance** (NEW) — critic counts cards/tables/charts per page against golden rule limits
  10. **Data Source Traceability** (NEW) — every competitor metric traced to an Apify run ID in execution log
- **gate**: 0 FAIL items AND 0 density violations AND execution log verified
- **result**: _(fill after completion — include PASS/FAIL verdict, FAIL count, WARN count)_

### Step 5: Refinement — {status emoji} {status}
- **agentId**: dev-coder
- **thinking**: high
- **input**:
  - Critic review from Step 4 (FAIL + WARN items with line references)
  - Original data files from Steps 1-2
- **output**:
  - Updated proposal.tsx
  - projects/{project}/research/seo/report-review-{date}-it{N}.md (re-review)
- **gate**: All FAIL items resolved. Print fit verified per-page (content height <= 1123px). Max 2 critic-coder iterations — if still failing after 2 rounds, escalate to user.
- **iteration tracking**:
  - Iteration 1: _(date, FAIL count before → after)_
  - Iteration 2: _(date, FAIL count before → after, or "not needed")_
- **result**: _(fill after completion — include final FAIL/WARN counts)_

### Step 6: Delivery — {status emoji} {status}
- **agentId**: coordinator
- **thinking**: low
- **input**:
  - Approved proposal.tsx from Step 5
- **output**:
  - PDF via browser print: projects/{project}/deliverables/seo-report/{slug}-{date}.pdf
  - Preview URL for user confirmation
- **gate**: PDF opens correctly, all pages render on letter-size paper without scaling, footer visible on every page.
- **result**: _(fill after completion — include PDF file path and page count)_

## File Registry

| Step | File | Path | Status |
|------|------|------|--------|
| 1 | Technical Audit | projects/{project}/research/seo/audit-{domain}-{date}.md | {status} |
| 1-2 | Execution Log | projects/{project}/research/seo/execution-log-audit-{date}.md | {status} |
| 2 | Competitor Analysis | projects/{project}/research/seo/competitor-seo-{date}.md | {status} |
| 3 | Report App | projects/{project}/deliverables/seo-report/app/proposal.tsx | {status} |
| 4 | Quality Review (it1) | projects/{project}/research/seo/report-review-{date}-it1.md | {status} |
| 5 | Quality Review (it2) | projects/{project}/research/seo/report-review-{date}-it2.md | {status} |
| 6 | Final PDF | projects/{project}/deliverables/seo-report/{slug}-{date}.pdf | {status} |

## Quality Gates Checklist

### Hard Gates (any failure = BLOCK delivery)
- [ ] **Print Fit** — every page within 8.5"×11" frame (1123px max content height)
- [ ] **Data Accuracy** — 100% of report metrics match execution log raw values
- [ ] **Tool Completeness** — all 11+ required tools logged in execution log
- [ ] **No Fabricated Data** — every number traceable to a tool output
- [ ] **Build Success** — `npm run build` exits 0

### Soft Gates (flag but don't block)
- [ ] **Readability Callouts** — "What This Means" on data-heavy pages
- [ ] **Visual Consistency** — brand colors, fonts, icon sizing
- [ ] **Narrative Flow** — logical page order with CTA
- [ ] **Density Compliance** — within golden rule limits per page
- [ ] **Font Minimums** — nothing below 7px

## Blockers
_(update as discovered)_

## Lessons Learned
_(fill at end — document pipeline learnings for future runs)_

---

*Template version: 2.0 | Source: skills/references/report-plan-template.md*
*v2.0: Added inter-phase gate checkpoints (GATE 1, GATE 2, GATE 3) with fill-in verification tables*
