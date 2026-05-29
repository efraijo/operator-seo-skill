---
description: Performance and Core Web Vitals focused check — Lighthouse scores, LCP, CLS, INP analysis
argument-hint: "<url>"
---

# /speed-check

Run a focused performance and Core Web Vitals audit. Best for diagnosing slow pages, poor Lighthouse scores, or CWV failures.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/speed-check — Performance & Core Web Vitals audit (LCP, CLS, INP)

USAGE:  /speed-check <url> [--device mobile|desktop|both]

INPUTS:
  url           (required)  Page URL to check
  device        (optional)  "mobile", "desktop", or "both" (default: both)

OUTPUT:
  📋 Performance report (markdown)
     — Lighthouse scores (Performance, SEO, A11y, Best Practices)
     — Core Web Vitals (LCP, CLS, INP) with pass/fail
     — Resource loading waterfall analysis
     — Specific bottleneck identification
     — Fix recommendations with estimated impact

TIME:   ~3-5 minutes
COST:   FREE (Lighthouse + PageSpeed only)

EXAMPLES:
  /speed-check https://acme.com
  /speed-check https://maxkickusa.com --device mobile
```

## Trigger

User runs `/speed-check` or asks about "site speed", "page speed", "Core Web Vitals", "LCP", "CLS", "why is my site slow", or "performance check".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no URL argument**, ask before starting:

```
What URL should I check for performance? (e.g. https://acme.com)
```

Then confirm and start:
```
Got it! Running performance & Core Web Vitals check on {url}. Takes ~5-10 min.
```

If the URL was provided as an argument, skip the question and start immediately.

## Inputs

1. **URL** — the page to check
2. **Device focus** (optional) — "mobile" or "desktop" (default: both)

## Process

1. Read `skills/technical/seo-technical/SKILL.md` (CWV section) for thresholds and analysis framework
2. **Run ALL mandatory tools (see below) — collect data FIRST, analyze SECOND**
3. Identify the specific resources causing performance issues
4. Produce actionable fix recommendations with expected impact
5. Run quality self-check (verify Data Sources table has 3+ tools)

## Mandatory Tools (ALL required — do not skip any)

| # | Tool | Command | What It Provides |
|---|------|---------|------------------|
| 1 | Lighthouse | `skills/scripts/run-lighthouse.sh {url} /tmp/seo-lh` | Perf score, LCP, CLS, TBT, Speed Index, FCP |
| 2 | curl (headers) | `curl -sI -L "{url}"` | Caching headers, compression, redirect chain |
| 3 | curl (HTML) | `curl -sL "{url}" > /tmp/seo-speed.html` | Page weight, render-blocking resources, image sizes |
| 4 | web_fetch | `web_fetch({ url: "{url}" })` | JS rendering check (does content require JS?) |

## Output

Save to: `projects/{project}/research/seo/speed-check-{slug}-{YYYY-MM-DD}.md`

Report MUST include:
1. **Data Sources table** at the top (list every tool, status, key output)
2. **CWV Summary Table** (LCP, CLS, TBT/INP with pass/fail status and targets)
3. **Root Cause Analysis** (what specific resource causes each CWV failure)
4. **Fix Recommendations** ordered by expected performance impact
5. Estimated score improvement per fix
