---
description: Technical SEO audit — crawlability, indexability, security, Core Web Vitals, JS rendering, and AI crawlers
argument-hint: "<url or domain>"
---

# /technical-audit

Run a technical SEO audit covering crawlability, indexability, security headers, URL structure, mobile optimization, Core Web Vitals, structured data, JavaScript rendering, and AI crawler management.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/technical-audit — Technical SEO audit (crawl, index, security, CWV, JS, AI crawlers)

USAGE:  /technical-audit <url or domain> [--focus crawl|security|cwv|schema]

INPUTS:
  url/domain    (required)  Site to audit
  focus         (optional)  Specific technical area to emphasize

OUTPUT:
  📊 Technical audit report (markdown)
     — Crawlability (robots.txt, sitemap, index coverage)
     — Indexability (canonical, noindex, hreflang)
     — Security (HTTPS, headers, CSP)
     — URL structure (hierarchy, redirects, broken links)
     — Core Web Vitals (Lighthouse + PageSpeed)
     — Structured data (JSON-LD validation)
     — JS rendering (hydration, client-side content)
     — AI crawler management (GPTBot, ClaudeBot directives)

TIME:   ~10-20 minutes
COST:   ~$0.25 (1 Apify call + free tools)

EXAMPLES:
  /technical-audit acme.com
  /technical-audit https://maxkickusa.com --focus security
```

## Trigger

User runs `/technical-audit` or asks for "technical SEO", "crawl issues", "robots.txt check", "Core Web Vitals", "site speed", or "security headers".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no domain/URL argument**, ask before starting:

```
What domain or URL should I run a technical SEO audit on? (e.g. acme.com)
```

Then confirm and start:
```
Got it! Running technical SEO audit on {domain} — crawlability, indexability, security, Core Web Vitals, JS rendering, and AI crawlers. Takes ~20-30 min.
```

If the domain was provided as an argument, skip the question and start immediately.

## Inputs

1. **URL or domain** — the site to audit
2. **Focus area** (optional) — specific category (crawlability, security, CWV, etc.)

## Process

> **⚠️ TOKEN EFFICIENCY:** Use `yieldMs: 120000` for Apify scripts, chain sequential scripts in one `exec`, NEVER poll. See `skills/orchestrator/seo-orchestrator/SKILL.md` § "Script Execution Pattern".

1. Read `skills/technical/seo-technical/SKILL.md` for the full technical audit process
2. **Run ALL mandatory tools (see below) — collect data FIRST, analyze SECOND**
3. Analyze across 9 categories using collected evidence
4. Score each category, identify issues by severity
5. Run quality self-check (verify Data Sources table has 6+ tools)

## Mandatory Tools (ALL required — do not skip any)

| # | Tool | Command | What It Provides |
|---|------|---------|------------------|
| 1 | Lighthouse | `skills/scripts/run-lighthouse.sh {url} /tmp/seo-lh` | Perf, SEO, A11y, Best Practices + CWV |
| 2 | broken-link-checker | `skills/scripts/run-broken-links.sh {url} /tmp/seo-blc.txt` | Broken internal links (recursive) |
| 3 | pa11y | `skills/scripts/run-accessibility.sh {url} /tmp/seo-a11y.json` | WCAG2AA errors and warnings |
| 4 | curl (HTML + headers + robots + sitemap) | See seo-technical SKILL.md | Meta tags, security headers, crawl directives |
| 5 | web_fetch | `web_fetch({ url: "{url}" })` | JS rendering check (compare vs raw HTML) |
| 6 | web_search | `web_search({ query: "site:{domain}" })` | Index coverage |

## Output

Save to: `projects/{project}/research/seo/technical-audit-{YYYY-MM-DD}.md`

Report MUST include:
1. **Data Sources table** at the top (list every tool, status, key output)
2. Technical Score with category breakdown
3. Critical/high/medium/low issues with evidence citations
4. Specific fixes with code snippets where applicable
