# Execution Log Schema

> Standard format for traceable agent grading across all SEO pipelines.
> Every skill that runs tools MUST produce an execution log alongside its output.

---

## Purpose

An execution log is the **audit trail** that lets a reviewer (human or agent) verify:

1. **What tools were called** — by name, with the exact command or function signature
2. **What inputs were provided** — URLs, domains, script paths, arguments
3. **What outputs were produced** — file paths, key metrics, raw data references
4. **Whether the tool succeeded or failed** — status code, error message if applicable
5. **When it ran** — timestamp for ordering and freshness checks
6. **How long it took** — for budget and performance tracking

Without an execution log, a report's data is **unverifiable**. The reviewer must trust that tools were actually run rather than metrics being fabricated or carried over from a previous session.

---

## Schema

### File Location

```
projects/{project}/research/seo/execution-log-{slug}-{YYYY-MM-DD}.md
```

### Required Sections

```markdown
# Execution Log: {title}
> Pipeline: {skill name} | Domain: {domain} | Date: {YYYY-MM-DD HH:MM}
> Agent: {agent ID or model} | Session: {session ID if available}

## Tool Execution

| # | Tool | Command / Call | Target | Status | Duration | Key Output |
|---|------|---------------|--------|--------|----------|------------|
| 1 | {tool name} | {exact command or function call} | {URL or domain} | {OK/FAIL/WARN} | {Xs or Xms} | {1-line summary of result} |
| 2 | ... | ... | ... | ... | ... | ... |

## Script Execution

| # | Script | Path | Arguments | Status | Duration | Output File |
|---|--------|------|-----------|--------|----------|-------------|
| 1 | {script name} | {relative path from workspace root} | {arguments passed} | {OK/FAIL} | {Xs} | {output file path} |
| 2 | ... | ... | ... | ... | ... | ... |

## Apify Actor Runs

| # | Actor | Input | Run ID | Status | Duration | Cost | Output File |
|---|-------|-------|--------|--------|----------|------|-------------|
| 1 | {actor name} | {key inputs} | {run ID} | {OK/FAIL} | {Xs} | {$X.XX} | {output path} |
| 2 | ... | ... | ... | ... | ... | ... | ... |

## Data Files Produced

| # | File | Path | Size | Produced By |
|---|------|------|------|-------------|
| 1 | {description} | {relative path} | {size} | Tool #{N} |
| 2 | ... | ... | ... | ... |

## Verification Checksums

| Metric | Source Tool | Raw Value | Used In Report | Match? |
|--------|-----------|-----------|----------------|--------|
| {metric name} | Tool #{N} | {raw value from tool output} | {value as it appears in report} | {YES/NO} |
| ... | ... | ... | ... | ... |

## Summary

- **Tools called**: {N} of {M} required
- **Scripts called**: {N}
- **Apify runs**: {N} (total cost: ${X.XX})
- **Files produced**: {N}
- **Verification**: {N}/{M} metrics cross-checked
- **Missing tools**: {list any required tools that were NOT run, or "none"}
- **Errors**: {list any failures, or "none"}
```

---

## Rules

### MUST

1. **Log EVERY tool invocation** — even if it fails. Failed tools are more important to log than successful ones.
2. **Use exact commands** — not paraphrases. If you ran `curl -sI -L https://acme.com`, log that exact string, not "checked headers".
3. **Record the output file path** — every tool that produces a file must have its output path logged.
4. **Cross-check metrics** — the Verification Checksums table maps raw tool output to what appears in the final report. At minimum, verify: health score, performance score, indexed page count, broken link count, and any competitor DR/traffic numbers.
5. **Log timing** — duration per tool. This helps identify bottlenecks and validates that scripts were actually awaited (not skipped).
6. **Include Apify run IDs** — these are the only way to trace back to raw scraper output after the session ends.

### MUST NOT

1. **Do not fabricate entries** — if a tool wasn't run, don't add a row for it. Leave it in "Missing tools" in the Summary.
2. **Do not round-trip from report to log** — the log feeds the report, never the reverse. If the report says "DR 76" but the tool output said "DR 75.8", log the raw value.
3. **Do not omit failures** — a tool that returned a 500 or timed out MUST appear with Status = FAIL and the error message in Key Output.

---

## Tool Failure & Retry Protocol

When a mandatory tool fails, follow this protocol BEFORE marking it as skipped:

### Retry Sequence

```
1. FIRST ATTEMPT: Run the tool with standard arguments
   → If OK: log and proceed
   → If FAIL: read the error message, then go to step 2

2. DIAGNOSE: Identify the failure category:
   a) Timeout        → increase timeout (e.g., yieldMs: 120000 for Apify)
   b) Chrome/browser → try alternative flags (--no-sandbox, --chromeLaunchConfig)
   c) Network error  → wait 30s, retry once
   d) Tool not found → check script path, run `which` or `ls` to verify
   e) Auth/API error → check credentials, log the error, escalate

3. SECOND ATTEMPT: Run with adjusted arguments based on diagnosis
   → If OK: log both attempts (first failure + second success)
   → If FAIL: go to step 4

4. ALTERNATIVE TOOL (if available):
   - broken-link-checker fails → try `npx linkinator {url} --format json`
   - pa11y fails              → try `npx axe-cli {url} --stdout`
   - sitemap-gen fails        → try `npx sitemap-generator-cli {url} --filepath /tmp/seo-sitemap.xml`
   - Lighthouse fails         → try PageSpeed Insights API
   → If alternative succeeds: log BOTH the original failure AND the alternative
   → If alternative fails: go to step 5

5. ESCALATE: Log the failure with:
   - Exact error message from BOTH attempts
   - What you tried to fix it
   - Mark as FAIL in execution log
   - Continue with remaining tools (don't block the entire audit)
   - Flag to user at the end: "N tools failed — see execution log for details"
```

### What Is NEVER Acceptable

| Banned Pattern | Why | What the Log Should Say Instead |
|----------------|-----|-------------------------------|
| "Used previous baseline" | Stale data | `FAIL: tool not run. Previous data from {date} exists but audit requires fresh snapshot.` |
| "Inferred from Lighthouse" | Different methodology | `FAIL: pa11y could not run. Error: {exact error}. Lighthouse a11y score (77) is NOT a substitute.` |
| "Parsed sitemap.xml" for sitemap-gen | Declared != discovered | `FAIL: sitemap-gen not run. Error: {exact error}. Sitemap.xml was read but crawl comparison is missing.` |
| "Verified manually" | Unverifiable claim | `FAIL: tool not run. No automated verification performed.` |
| Silently omitting the tool | Hides the gap | Tool MUST appear in the log with Status = FAIL |

### Impact on Audit Report

If a mandatory tool fails (even after retries), the audit report MUST:

1. **Note the gap explicitly** in the relevant section (e.g., "Accessibility score unavailable — pa11y failed, see execution log")
2. **NOT use data from a previous run** as if it were fresh
3. **NOT infer results** from a different tool's output
4. **Reduce confidence** in the Health Score — if a category tool failed, that category score should be marked as "estimated" or "incomplete"

---

## Data Provenance Rule

**Every number in a report MUST trace to a specific tool output in the execution log.**

This is the single most important rule in the pipeline. If a metric appears in the final PDF/report and cannot be traced to a tool output, it is **fabricated** — regardless of whether the number is plausible or correct.

### What Requires Provenance

| Data Type | Example | Must Trace To |
|-----------|---------|---------------|
| Performance scores | "Lighthouse: 48/100" | Lighthouse JSON output in exec log |
| CWV metrics | "LCP: 5.8s" | Lighthouse JSON output |
| Broken link counts | "61 broken links" | broken-link-checker output |
| Index counts | "1 page indexed" | web_search site: result |
| Authority metrics | "DR 76" | Apify Ahrefs output with run ID |
| Traffic estimates | "~24,756/mo" | Apify Ahrefs output with run ID |
| **Traffic dollar values** | "$2.1M/mo" | **Apify Ahrefs "traffic value" field, or BANNED** |
| Keyword volumes | "2,400 searches/mo" | **Apify keyword tool output, or mark "estimated"** |
| Keyword difficulty | "KD: 65" | **Apify keyword tool output, or mark "estimated"** |
| SERP positions | "grin.co #1" | Apify SERP output with run ID |

### Banned: Unsourced Numeric Claims

These patterns indicate fabricated or estimated data passed off as factual:

| Pattern | Why It's Dangerous | Fix |
|---------|-------------------|-----|
| Traffic dollar values without Ahrefs "traffic value" field | Dollar values vary wildly by methodology. If not from the tool, it's made up. | Remove from report, or source explicitly from Ahrefs. |
| Keyword volumes without a keyword research tool | Volumes change monthly and vary by data provider. Guessing is misleading. | Remove vol/KD columns, or run `run-apify-ahrefs.sh` with keyword mode. |
| "~" prefix on numbers that aren't in the exec log | The tilde suggests "approximately from a source" but masks a guess. | Only use `~` on numbers that are actually approximate from the tool output. |
| Rounded competitor metrics | "$2.1M" when the tool said "$2,629,210" | Use the raw number. Rounding hides provenance. |

### How the Coder Should Handle Missing Data

When building `proposal.tsx` data constants, the coder MUST:

1. **For every numeric constant**: check if a matching value exists in the exec log
2. **If the value is in the exec log**: use the exact raw value
3. **If the value is NOT in the exec log**: either
   - Omit it from the report entirely, OR
   - Include it with an explicit "(estimated)" label visible in the PDF, OR
   - Add a comment in the code: `// NOT IN EXEC LOG — estimated from [source]`
4. **Never silently round, adjust, or fabricate** a number to make the report look more polished

### How the Critic Should Verify

The quality critic MUST:

1. Read the Verification Checksums table in the execution log
2. For every metric in `proposal.tsx` data constants, confirm it appears in the checksums
3. Flag any metric that is NOT in the checksums as `FAIL: unsourced data`
4. Check for "estimated" labels — if a metric says "estimated", verify it has a `// NOT IN EXEC LOG` comment in the code

---

## Grading Rubric

When reviewing an agent's work, score the execution log on these dimensions:

| Dimension | Weight | 5 (Excellent) | 3 (Adequate) | 1 (Poor) |
|-----------|--------|---------------|---------------|----------|
| **Completeness** | 30% | All required tools logged, zero missing | 80%+ tools logged, 1-2 missing with explanation | <80% tools logged, no explanation for gaps |
| **Accuracy** | 25% | All metrics in Verification table match, raw values preserved | Minor rounding differences only | Metrics don't match or verification table missing |
| **Traceability** | 20% | Every report metric traceable to a specific tool # | Most metrics traceable, some gaps | No verification table, metrics untraceable |
| **Command Fidelity** | 15% | Exact commands logged, script paths correct | Commands logged but some paraphrased | Vague descriptions instead of commands |
| **Error Handling** | 10% | Failures logged with error details, retries documented | Failures logged but sparse detail | Failures omitted or hidden |

**Scoring:**
- **4.0+ (A)** — Report is fully trustworthy, every number is traceable
- **3.0-3.9 (B)** — Report is mostly trustworthy, minor gaps
- **2.0-2.9 (C)** — Report has verification gaps, some metrics unverifiable
- **Below 2.0 (F)** — Report cannot be trusted without re-running tools

---

## Integration Points

- **`/seo-audit`** — MUST produce an execution log alongside the audit report
- **`/generate-seo-report`** — execution log is a Phase 1-2 deliverable, feeds into plan.md
- **`/seo-strategy`** — each phase checkpoint updates the execution log
- **`/competitor-seo`** — MUST log all Apify actor runs with run IDs and costs
- **Quality Critic** — reads execution log to verify data accuracy (checks Verification Checksums)

---

*Created: 2026-04-14 | Version: 3.0*
*v2.0: Added Tool Failure & Retry Protocol with banned patterns and alternative tool fallbacks*
*v3.0: Added Data Provenance Rule — every report metric must trace to execution log*
