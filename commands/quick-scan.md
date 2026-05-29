---
description: Fast 2-minute SEO health check — basic meta tags, content quality, and obvious issues
argument-hint: "<url>"
---

# /quick-scan

Run a fast SEO health check on a page or site. Uses only web_fetch and curl for a rapid assessment. Best for quick sanity checks before deeper audits.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/quick-scan — Fast 2-minute SEO health check (no Apify needed)

USAGE:  /quick-scan <url>

INPUTS:
  url           (required)  Page or homepage URL to scan

OUTPUT:
  📋 Quick scan report (markdown)
     — Title, meta, canonical, H1, schema check
     — Redirect chain + HTTPS + security headers
     — Top 3-5 issues with severity
     — Recommendation: deeper audit needed?

TIME:   ~2 minutes
COST:   FREE (web_fetch + curl only)

EXAMPLES:
  /quick-scan https://acme.com
  /quick-scan https://maxkickusa.com/products/zyn
```

## Trigger

User runs `/quick-scan` or asks for a "quick check", "fast scan", "quick SEO look", or "is my site okay".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no URL argument**, ask before starting:

```
What URL should I quick-scan? (e.g. https://acme.com)
```

Then confirm and start:
```
Got it! Running a quick SEO health check on {url}. This is free and takes ~2 minutes.
```

If the URL was provided as an argument, skip the question and start immediately.

## Inputs

1. **URL** — the page or homepage to scan
2. **What to check** (optional) — specific concern (title, meta, speed, etc.)

## Process

1. Read `skills/orchestrator/seo-orchestrator/SKILL.md` for quality gates
2. **Run ALL mandatory tools (see below) — collect data FIRST, analyze SECOND**
3. Identify the top 3-5 most impactful issues
4. Produce a concise report with immediate action items

## Mandatory Tools (ALL required — do not skip any)

| # | Tool | Command | What It Provides |
|---|------|---------|------------------|
| 1 | web_fetch | `web_fetch({ url: "{url}" })` | Rendered content, word count, structure |
| 2 | curl (HTML) | `curl -sL "{url}" > /tmp/seo-quick.html` | Raw HTML, title, meta desc, canonical, H1, schema |
| 3 | curl (headers) | `curl -sI -L "{url}"` | Redirect chain, HTTPS, basic security headers |

## Output

Save to: `projects/{project}/research/seo/quick-scan-{YYYY-MM-DD}.md`

Report MUST include:
1. **Data Sources table** at the top (list every tool, status, key output)
2. Top 3-5 findings with severity (critical/high/medium)
3. Immediate action items (what to fix first)
4. Recommendation: whether a deeper audit is needed and which type
