---
description: Run a comprehensive SEO audit — technical, content, schema, performance, and AI search readiness
argument-hint: "<url or domain>"
---

# /seo-audit

Run a full SEO audit on a website. Evaluates technical SEO, content quality, schema markup, Core Web Vitals, sitemap health, and AI search readiness (GEO).

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/seo-audit — Comprehensive SEO audit (technical + content + schema + CWV + GEO)

USAGE:  /seo-audit <url or domain> [--focus technical|content|geo]

INPUTS:
  url/domain    (required)  Site to audit
  focus         (optional)  Specific area to emphasize
  competitors   (optional)  Domains to benchmark against

OUTPUT:
  📊 Full SEO audit report (markdown)
     — Technical SEO health
     — Content quality assessment
     — Schema markup validation
     — Core Web Vitals scores
     — Sitemap health
     — AI search readiness (GEO)
     — Prioritized action items

TIME:   ~15-25 minutes
COST:   ~$0.75 (2-4 Apify calls + free tools)

EXAMPLES:
  /seo-audit acme.com
  /seo-audit https://maxkickusa.com --focus technical
```

## Trigger

User runs `/seo-audit` or asks for a full SEO audit, comprehensive SEO review, or site health check.

## Inputs

1. **URL or domain** — the site to audit
2. **Focus areas** (optional) — specific areas to emphasize (technical, content, GEO, etc.)
3. **Competitors** (optional) — domains to benchmark against

## Process

1. Read `skills/orchestrator/seo-orchestrator/SKILL.md` for routing and quality gates
2. Read `skills/audits/seo-audit/SKILL.md` for the full audit process
3. **Run ALL mandatory tools (see below) — collect data FIRST, analyze SECOND**
4. **Run Tool Verification Gate (see below) — MUST pass before writing the audit report**
5. Analyze across all 6 categories (technical, content, on-page, schema, performance, GEO)
6. Score each category, calculate overall SEO Health Score
7. Produce prioritized action plan

## Mandatory Tools (ALL required — do not skip any)

| # | Tool | Command | What It Provides |
|---|------|---------|------------------|
| 1 | web_fetch | `web_fetch({ url: "{url}" })` | Rendered content, word count, readability |
| 2 | curl (HTML) | `curl -sL "{url}" > /tmp/seo-page.html` | Raw HTML, meta tags, schema, canonical |
| 3 | curl (headers) | `curl -sI -L "{url}"` | Security headers, redirect chain |
| 4 | curl (robots) | `curl -sL "{url}/robots.txt"` | Crawler directives, AI bot rules |
| 5 | curl (sitemap) | `curl -sL "{url}/sitemap.xml"` | Declared URL inventory |
| 6a | Lighthouse (run 1) | `skills/scripts/run-lighthouse.sh {url} /tmp/seo-lh-1` | Perf, SEO, A11y, Best Practices + CWV (run 1 of 3) |
| 6b | Lighthouse (run 2) | `skills/scripts/run-lighthouse.sh {url} /tmp/seo-lh-2` | Same (run 2 of 3) |
| 6c | Lighthouse (run 3) | `skills/scripts/run-lighthouse.sh {url} /tmp/seo-lh-3` | Same (run 3 of 3) |
| 7 | broken-link-checker | `skills/scripts/run-broken-links.sh {url} /tmp/seo-blc.txt` | Broken internal links |
| 8 | pa11y | `skills/scripts/run-accessibility.sh {url} /tmp/seo-a11y.json` | WCAG2AA errors and warnings |
| 9 | sitemap-generator | `skills/scripts/run-sitemap-gen.sh {url} /tmp/seo-sitemap.xml` | Crawled pages (compare vs declared sitemap) |
| 10 | web_search (site:) | `web_search({ query: "site:{domain}" })` | Index coverage |
| 11 | web_search (brand) | `web_search({ query: "{brand name}" })` | Brand SERP presence |

## Lighthouse 3x Averaging Protocol (MANDATORY)

Lighthouse scores are **highly variable** due to server load, CDN cache state, and network conditions. A single run can swing 30+ points between attempts. To produce reliable scores:

1. Run Lighthouse **3 times** against the same URL, saving each output separately (`/tmp/seo-lh-1`, `-2`, `-3`)
2. Extract the numeric scores from each run:
   ```
   Run 1: Perf=__, SEO=__, A11y=__, BP=__, LCP=__, CLS=__, TBT=__
   Run 2: Perf=__, SEO=__, A11y=__, BP=__, LCP=__, CLS=__, TBT=__
   Run 3: Perf=__, SEO=__, A11y=__, BP=__, LCP=__, CLS=__, TBT=__
   ```
3. Report the **median** of each metric (not the average — median is more robust to outliers)
4. Log ALL 3 runs in the execution log with individual scores
5. If any single run deviates by >20 points from the median, note it as an outlier

**In the audit report**, present the median score and note the range:
```
Performance: 71/100 (median of 48, 71, 73 across 3 runs)
```

**Why median, not average**: if runs produce 48, 71, 73, the average (64) is pulled down by the outlier. The median (71) better represents steady-state performance.

**In the execution log**, the Verification Checksums table must show:
```
| Performance | 71/100 (median) | Lighthouse (3 runs: 48, 71, 73) |
```

---

## Tool Verification Gate (MANDATORY — run after all tools, before writing report)

After running all tools, STOP and self-check before proceeding. Walk through this checklist:

```
TOOL VERIFICATION GATE
======================
For each of the 11 mandatory tools, answer YES or NO:

 #  | Tool                 | Actually ran? | Has raw output? | Logged in execution log?
----|----------------------|---------------|-----------------|-------------------------
  1 | web_fetch            |               |                 |
  2 | curl (HTML)          |               |                 |
  3 | curl (headers)       |               |                 |
  4 | curl (robots)        |               |                 |
  5 | curl (sitemap)       |               |                 |
 6a | Lighthouse (run 1)   |               |                 |
 6b | Lighthouse (run 2)   |               |                 |
 6c | Lighthouse (run 3)   |               |                 |
  7 | broken-link-checker  |               |                 |
  8 | pa11y                |               |                 |
  9 | sitemap-generator    |               |                 |
 10 | web_search (site:)   |               |                 |
 11 | web_search (brand)   |               |                 |

LIGHTHOUSE MEDIAN: Perf=__ SEO=__ A11y=__ LCP=__ CLS=__ TBT=__
RESULT: __ / 13 tool runs  |  __ / 13 have raw output  |  __ / 13 logged
```

### Gate Rules

- **11/11 = PASS** — proceed to analysis and report writing.
- **9-10/11 = CONDITIONAL PASS** — proceed ONLY if the missing tool genuinely cannot run (e.g., site blocks headless Chrome). Document the failure reason in the execution log with the exact error message. Never say "inferred from another tool" or "used previous baseline."
- **<9/11 = FAIL** — do NOT proceed. Retry failed tools first. If a tool fails twice, log the exact error and flag to the user.

### What Counts as "Actually Ran"

- **YES**: You executed the command/script and received output (even if the output was an error).
- **NO**: You skipped it, used data from a previous run, inferred the result from another tool, or described what it would have returned.

### Banned Patterns

These are NOT acceptable substitutes for running a tool:

| Pattern | Why It Fails | What to Do Instead |
|---------|-------------|-------------------|
| "Verified manually / using previous baseline" | Stale data, not a fresh measurement | Run the tool. If it times out, increase timeout and retry. |
| "Inferred from Lighthouse accessibility score" | Different tool, different methodology | Run `pa11y` directly. If Chrome fails, try `--chromeLaunchConfig` flags. |
| "Parsed sitemap.xml" (for sitemap-gen) | Reading the declared sitemap != crawling the site | Run the crawler script. The whole point is comparing declared vs discovered. |
| "Previous run showed X" | Data may have changed. Audits must use fresh data. | Run the tool again. Every audit is a fresh snapshot. |

## Output

Save TWO files:

1. **Audit report**: `projects/{project}/research/seo/audit-{domain}-{YYYY-MM-DD}.md`
2. **Execution log**: `projects/{project}/research/seo/execution-log-audit-{YYYY-MM-DD}.md`

The execution log follows the schema at `skills/references/execution-log-schema.md`. It MUST include:
- Every tool invocation with exact command, status, duration, and key output
- Every script call with path, arguments, and output file
- Every Apify run with actor name, run ID, and cost
- A Verification Checksums table mapping raw tool values to report values
- A summary with tool count, missing tools, and errors

### Audit Report MUST include:
1. **Data Sources table** at the top (list every tool, status, key output)
2. **Raw Data Collected** section with evidence from each tool
3. Executive summary, health score, category breakdown
4. Prioritized issues and action plan

### Naming Convention

Use `audit-{domain}-{YYYY-MM-DD}.md` (not `full-audit-`). The domain in the filename should match the audited domain (e.g., `audit-www.acme.com-2026-04-14.md`).
