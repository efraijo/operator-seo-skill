---
description: Strategic SEO planning — competitive analysis, content strategy, technical roadmap, and implementation timeline
argument-hint: "<domain or project>"
---

# /seo-plan

Create a comprehensive SEO strategy with competitive analysis, content calendar, technical priorities, and a phased implementation roadmap.

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/seo-plan — Strategic SEO planning with competitive analysis & implementation roadmap

USAGE:  /seo-plan <domain> [competitor1 competitor2 ...]

INPUTS:
  domain        (required)  Site to plan for
  competitors   (optional)  Known competitors
  goals         (optional)  Business goals / success metrics
  budget        (optional)  Resource constraints

OUTPUT:
  📋 SEO strategy plan (markdown)
     — Competitive landscape analysis
     — Content strategy & calendar
     — Technical priority roadmap
     — Phased implementation timeline

TIME:   ~20-30 minutes
COST:   ~$1.00 (3-5 Apify calls)

EXAMPLES:
  /seo-plan acme.com
  /seo-plan maxkickusa.com zyn.com rogue-nicotine.com
```

## Trigger

User runs `/seo-plan` or asks for "SEO strategy", "SEO roadmap", "keyword strategy", or "content plan for SEO".

> **Telegram UX:** Slash commands send immediately with no arguments. Handle bare invocations gracefully.

## Bare Command Flow

If invoked with **no domain argument**, ask before starting:

```
What domain or project should I create an SEO plan for? (e.g. acme.com)
```

Then confirm and start:
```
Got it! Creating an SEO roadmap for {domain}. I'll analyze your site and build a prioritized action plan.
```

If the domain was provided as an argument, skip the question and start immediately.

## Inputs

1. **Domain or project** — the site/business to plan for
2. **Business goals** (optional) — what success looks like
3. **Competitors** (optional) — known competitors to analyze
4. **Budget/resources** (optional) — constraints

## Process

> **⚠️ TOKEN EFFICIENCY:** Use `yieldMs: 120000` for Apify scripts, chain sequential scripts in one `exec`, NEVER poll. See `skills/orchestrator/seo-orchestrator/SKILL.md` § "Script Execution Pattern".

1. Read `skills/strategy/seo-plan/SKILL.md` for the full planning process
2. Discovery: baseline assessment, goals, audience
3. Competitive analysis: 3-5 competitors
4. Architecture design using industry template
5. Content strategy: topic clusters, calendar
6. Technical foundation assessment
7. Build 4-phase implementation roadmap

## Output

Save to: `projects/{project}/research/seo/seo-strategy-{YYYY-MM-DD}.md`

Additional deliverables: competitor analysis, content calendar, implementation roadmap, site structure.
