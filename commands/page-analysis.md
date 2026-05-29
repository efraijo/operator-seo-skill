---
description: Deep single-page SEO analysis — on-page elements, content quality, schema, images, and performance signals
argument-hint: "<url>"
---

# /page-analysis

Analyze a single page's SEO health in depth. Covers on-page SEO, content quality, technical meta tags, schema markup, images, and Core Web Vitals signals.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/page-analysis — Deep single-page SEO analysis (on-page, content, schema, images, CWV)

USAGE:  /page-analysis <url> [target-keyword]

INPUTS:
  url           (required)  Page URL to analyze
  keyword       (optional)  Primary keyword the page should rank for

OUTPUT:
  📋 Page analysis report (markdown)
     — On-page SEO (title, meta, H1, canonical, OG tags)
     — Content quality (word count, readability, keyword density)
     — Schema markup validation
     — Image optimization (alt tags, file sizes, lazy loading)
     — Core Web Vitals signals

TIME:   ~5-10 minutes
COST:   FREE (web_fetch + curl + Lighthouse)

EXAMPLES:
  /page-analysis https://acme.com/features/analytics
  /page-analysis https://maxkickusa.com/products/zyn "nicotine pouches"
```

## Trigger

User runs `/page-analysis` or asks to "analyze this page", "check page SEO", or provides a single URL for SEO review.

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no URL argument**, ask before starting:

```
What page URL should I analyze? (e.g. https://acme.com/features/analytics)
```

Then confirm and start:
```
Got it! Running deep single-page SEO analysis on {url}. Takes ~10-15 min.
```

If the URL was provided as an argument, skip the question and start immediately.

## Inputs

1. **URL** — the page to analyze
2. **Target keyword** (optional) — primary keyword the page should rank for

## Process

1. Read `skills/audits/seo-page/SKILL.md` for the full analysis process
2. **Run ALL mandatory tools (see below) — collect data FIRST, analyze SECOND**
3. Analyze: on-page SEO, content quality, technical elements, schema, images, CWV signals
4. Score each category, produce Page Score Card
5. Run quality self-check (verify Data Sources table has 4+ tools)

## Mandatory Tools (ALL required — do not skip any)

| # | Tool | Command | What It Provides |
|---|------|---------|------------------|
| 1 | web_fetch | `web_fetch({ url: "{url}" })` | Rendered content, word count, readability |
| 2 | curl (HTML) | `curl -sL "{url}" > /tmp/seo-page.html` | Raw HTML, title, meta, canonical, H1, schema, OG tags |
| 3 | Lighthouse | `skills/scripts/run-lighthouse.sh {url} /tmp/seo-lh` | Perf, SEO, A11y scores + CWV data |
| 4 | web_search | `web_search({ query: "site:{domain} {page title}" })` | Is the page indexed? How does it appear in SERPs? |

## Output

Save to: `projects/{project}/research/seo/page-analysis-{slug}-{YYYY-MM-DD}.md`

Report MUST include:
1. **Data Sources table** at the top (list every tool, status, key output)
2. Page Score Card with evidence citations
3. Issues by priority, recommendations
4. Ready-to-use JSON-LD schema suggestions
