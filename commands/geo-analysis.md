---
description: AI search optimization (GEO) — analyze citability, AI crawler access, llms.txt, and brand mention visibility
argument-hint: "<url or domain>"
---

# /geo-analysis

Analyze a website's readiness for AI-powered search experiences — Google AI Overviews, ChatGPT, Perplexity, and Claude.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/geo-analysis — AI search optimization (GEO) — citability, AI crawlers, llms.txt

USAGE:  /geo-analysis <url or domain> [--focus google|chatgpt|perplexity]

INPUTS:
  url/domain    (required)  Site to analyze
  focus         (optional)  Specific AI platform to focus on

OUTPUT:
  📋 GEO analysis report (markdown)
     — AI crawler access (robots.txt directives for GPTBot, ClaudeBot, etc.)
     — llms.txt presence and quality
     — Citability score (structured data, entity markup, definitions)
     — Brand mention visibility in AI responses
     — Recommendations for AI search optimization

TIME:   ~10-15 minutes
COST:   FREE (web_fetch + curl + web_search only)

EXAMPLES:
  /geo-analysis acme.com
  /geo-analysis https://maxkickusa.com --focus chatgpt
```

## Trigger

User runs `/geo-analysis` or asks about "AI search optimization", "GEO", "AI Overviews", "Perplexity visibility", or "AI citation readiness".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no domain/URL argument**, ask before starting:

```
What domain or URL should I check for AI search readiness? (e.g. acme.com)
```

Then confirm and start:
```
Got it! Checking {domain} for AI search optimization — llms.txt, AI crawler access, citability, and brand mention visibility. Takes ~15-20 min.
```

If the domain was provided as an argument, skip the question and start immediately.

## Inputs

1. **URL or domain** — the site to analyze
2. **Focus** (optional) — specific platform (Google AI Overviews, ChatGPT, Perplexity)

## Process

1. Read `skills/strategy/seo-geo/SKILL.md` for the full GEO analysis framework
2. **Run ALL mandatory tools (see below) — collect data FIRST, analyze SECOND**
3. Analyze content citability, structural readability, and brand signals
4. Score per platform, produce GEO Readiness Report
5. Run quality self-check (verify Data Sources table has 4+ tools)

## Mandatory Tools (ALL required — do not skip any)

| # | Tool | Command | What It Provides |
|---|------|---------|------------------|
| 1 | web_fetch | `web_fetch({ url: "{url}" })` | Rendered content for citability analysis |
| 2 | curl (robots + llms.txt) | `curl -sL "{url}/robots.txt"` + `curl -sL "{url}/llms.txt"` | AI crawler directives, llms.txt content |
| 3 | curl (HTML) | `curl -sL "{url}" > /tmp/seo-geo.html` | Schema markup, RSL meta tags |
| 4 | web_search (brand) | `web_search({ query: "{brand name}" })` | Brand mention visibility |
| 5 | Lighthouse | `skills/scripts/run-lighthouse.sh {url} /tmp/seo-lh` | Accessibility score (affects AI parsing) |

## Output

Save to: `projects/{project}/research/seo/geo-analysis-{YYYY-MM-DD}.md`

Report MUST include:
1. **Data Sources table** at the top (list every tool, status, key output)
2. GEO Readiness Score, platform breakdown
3. AI crawler access status (per bot), llms.txt status
4. Brand mention analysis, content citability score, and recommendations
