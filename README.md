# operator-seo-skill

A reference architecture for an end-to-end SEO + content agent pipeline. **51 sub-skills** organized into **11 categories**, governed by a **26-article constitution**, covering everything from competitive research and strategy through writing, audit, publishing, drift monitoring, repurposing, and audio narration.

> Built and used in production by Operator Mode. Shared as a knowledge base you can study, adopt wholesale, or selectively borrow from — for Claude Code, OpenClaw, or any agentic system you're composing.

In this repo, "SEO" is the umbrella for the whole pipeline — research → strategy → write → audit → publish → monitor → repurpose → audio. Content is the vehicle; SEO is the customer outcome. One pipeline, one constitution.

---

## How to use this repo

Three usage modes, in increasing levels of investment:

### 1. Read it as a knowledge base
You don't need to install anything. The most valuable parts of this repo are the **architectural decisions** — read them and apply the patterns to your own system:

| Read | To learn |
|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | How the 3-layer model (Governance / Orchestration / Atomics) holds across two orchestrators |
| [GATES.md](GATES.md) | **The auditable headline** — 6 pipeline gates, 26 constitutional articles, 9 hard-fail conditions, 2 scoring rubrics, 1 iteration cap. Read this if you want to understand how quality is enforced. |
| [references/constitution.md](references/constitution.md) | 26 articles in two parts (SEO + content) — what makes agent output auditable (critic ≠ generator, deterministic aggregation, cited claims, voice authenticity, AI-slop hard fails) |
| [references/quality-gates.md](references/quality-gates.md) | Fail-closed quality minimums — how to encode "don't ship slop" as runtime rules |
| [skills/orchestrator/seo-orchestrator/SKILL.md](skills/orchestrator/seo-orchestrator/SKILL.md) | A real orchestrator routing table — 23 task types with mandatory tool-call minimums |
| [skills/orchestrator/blog-orchestrator/SKILL.md](skills/orchestrator/blog-orchestrator/SKILL.md) | The content-side orchestrator — spawns leaf agents (researcher, writer, SEO, reviewer) per phase |
| [skills/monitoring/seo-drift/SKILL.md](skills/monitoring/seo-drift/SKILL.md) | SQLite-backed drift detection — reproducible agent monitoring |
| [skills/audio/blog-audio/SKILL.md](skills/audio/blog-audio/SKILL.md) | Podcast-style TTS pipeline (Gemini Flash TTS or MiniMax via Replicate, ~$0.50 per audio typical) |
| [references/strategy-state-schema.json](references/strategy-state-schema.json) | A multi-phase state file that lets one pipeline span days and survive resumption |
| [agents/](agents/) | 5 leaf-agent personality definitions (researcher, writer, rewriter, SEO, reviewer) the orchestrator spawns into |

### 2. Compose it into your own agent system
Borrow the pieces that fit. Each sub-skill folder is self-contained (one SKILL.md + optional references/commands). To incorporate into your own setup:

| You're building | Take from this repo |
|---|---|
| Your own SEO orchestrator | [skills/orchestrator/seo-orchestrator/](skills/orchestrator/seo-orchestrator/) + [references/](references/) — routing pattern + governance |
| A content pipeline (research → write → audit → publish) | [skills/orchestrator/blog-orchestrator/](skills/orchestrator/blog-orchestrator/) + [agents/](agents/) — leaf-agent spawn pattern |
| A drift monitor for your domain | [skills/monitoring/seo-drift/](skills/monitoring/seo-drift/) + [scripts/drift_*.py](scripts/) — SQLite baselines + 17-rule comparator |
| Quality gates for any agent | [references/constitution.md](references/constitution.md) + [references/quality-gates.md](references/quality-gates.md) — patterns generalize beyond SEO/content |
| Multi-phase pipelines with state | [skills/strategy/seo-strategy/](skills/strategy/seo-strategy/) + [references/strategy-state-schema.json](references/strategy-state-schema.json) — 7-phase pattern with resumable state |
| Cross-model factcheck or critic | [skills/monitoring/blog-factcheck/](skills/monitoring/blog-factcheck/) + constitution Article 19 — Gemini ≠ GPT-5.4 enforcement pattern |
| AI-slop detection | [scripts/ai_detect.py](scripts/ai_detect.py) — statistical AI-tell detector (burstiness, TTR, trigger words), 460 LOC, standalone |
| Audio / podcast generation | [skills/audio/blog-audio/](skills/audio/blog-audio/) — MDX → dialogue → Gemini Flash TTS or MiniMax via Replicate (~$0.50 per audio typical) |
| An OpenClaw integration | The `seo` plugin manifest in [.claude-plugin/plugin.json](.claude-plugin/plugin.json) — the shape OpenClaw uses to register skill packs |
| A skill pack of your own | The whole layout. Fork this repo, swap SEO + blog for your domain (legal, finance, ops), keep the orchestrator + constitution + leaf-agent patterns. |

**Composer's note:** you don't need every sub-skill. Most users will adopt 4–7 categories. Drop the rest — but if you remove categories an orchestrator references in its routing table, edit `skills/orchestrator/{seo,blog}-orchestrator/SKILL.md` to remove those rows too, otherwise the orchestrator will try to dispatch to a skill that isn't there.

### 3. Install it directly
Drop-in install with `git clone ~/.claude/skills/seo` — full setup including API keys, service accounts, and first run is in [INSTALL.md](INSTALL.md). Best if you want an end-to-end agent without porting anything.

---

## What's in here

**51 sub-skills across 11 categories:**

| Category | Purpose | Skills |
|---|---|---|
| **[orchestrator/](skills/orchestrator/)** (2) | Task routing hubs for the two pipeline sides. | `seo-orchestrator`, `blog-orchestrator` |
| **[strategy/](skills/strategy/)** (6) | Multi-phase planning + editorial calendars + progress tracking. | `seo-strategy`, `seo-plan`, `seo-geo`, `blog-strategy`, `blog-calendar`, `blog-strategy-progress` |
| **[audits/](skills/audits/)** (11) | Atomic + user-invocable audit commands across SEO + content. | `seo-audit`, `seo-page`, `deep-audit`, `quick-scan`, `page-analysis`, `technical-audit`, `speed-check`, `geo-analysis`, `blog-audit`, `blog-analyze`, `blog-seo-check` |
| **[content/](skills/content/)** (7) | Content quality, clustering, writing, briefs, outlines. | `seo-content`, `content-cluster`, `keyword-opportunities`, `blog-brief`, `blog-outline`, `blog-write`, `blog-rewrite` |
| **[technical/](skills/technical/)** (9) | Technical SEO + content schema + visualization. | `seo-technical`, `seo-schema`, `seo-sitemap`, `seo-hreflang`, `seo-images`, `seo-programmatic`, `blog-schema`, `blog-chart`, `blog-geo` |
| **[product/](skills/product/)** (4) | Product page SEO suite. | `seo-product-page`, `product-page-audit`, `product-page-spec`, `product-page-report` |
| **[monitoring/](skills/monitoring/)** (5) | Drift detection + GSC/GA4/CrUX + content factcheck + cannibalization. | `seo-drift`, `seo-google`, `blog-google`, `blog-factcheck`, `blog-cannibalization` |
| **[competitive/](skills/competitive/)** (2) | Apify-powered competitor analysis. | `competitor-seo`, `seo-competitor-pages` |
| **[reporting/](skills/reporting/)** (3) | Report assembly + cross-platform repurposing. | `generate-seo-report`, `seo-report-generator`, `blog-repurpose` |
| **[audio/](skills/audio/)** (1) | Podcast-style TTS pipeline. | `blog-audio` |
| **[utility/](skills/utility/)** (1) | Help / discovery. | `seo-help` |

**Plus infrastructure:**

- **49 scripts** in [scripts/](scripts/) (26 Python + 22 shell + 1 requirements) — 9 Apify actors, 6 Google API integrations, 8 OSS CLI wrappers (Lighthouse, broken-links, etc.), 4 drift utilities, 10 blog pipeline scripts (factcheck, AI-detect, preflight, finalize, source-verify, vocab-analyze, validate, pipeline, analyze, seo-check), plus shared helpers
- **Unified governance** in [references/](references/) — 26-article constitution (Part 1: SEO, Part 2: content), quality gates, E-E-A-T framework, CWV thresholds, JSON schemas. Blog-side governance under [references/blog/](references/blog/) (15 docs: quality-scoring, geo-optimization, content-rules, platform-guides, schema-stack, etc.)
- **5 leaf-agent personalities** in [agents/](agents/) — researcher, writer, rewriter, SEO, reviewer
- **Templates** in [templates/](templates/) — Next.js PDF scaffolds (strategy, content-cluster, keyword) + 12 blog content templates under [templates/blog/](templates/blog/) (how-to, listicle, case-study, comparison, pillar-page, etc.)
- **Hooks** in [hooks/](hooks/) — SEO drift baselines + blog publish triggers
- **Examples** in [examples/](examples/) — sample strategy state, execution log, drift report, project configs

---

## What makes it different

1. **A unified constitution + 6 enforcement gates.** [references/constitution.md](references/constitution.md) — 26 articles in two parts. Part 1 (SEO) enforces critic-separate-from-generator, deterministic aggregation, cited baselines, cannibalization thresholds, canonical-only drift. Part 2 (content) adds specificity (≥7 entities per 100 words), sourced claims with tiered evidence, distinctive POV, banned-language hard fails, hard iteration cap (3), URL silo routing, auto-submit on publish, audio versioning, locked published directory. [GATES.md](GATES.md) is the single-page inventory: **6 gates, 26 articles, 9 hard fails, 2 scoring rubrics, 1 iteration cap.**
2. **Two orchestrators, one pipeline.** `seo-orchestrator` handles audits, strategy, and monitoring; `blog-orchestrator` handles research → write → audit → publish with leaf-agent spawning. They share the constitution, project config, scripts, and templates — and they hand off via the filesystem (blog reads from `research/seo/`, blog publish triggers SEO drift baselines).
3. **Quality gates that fail closed.** [references/quality-gates.md](references/quality-gates.md) + [references/blog/quality-scoring.md](references/blog/quality-scoring.md) — content minimums by page type, doorway-page hard stops (≥50 location pages with only city swapped = blocked), 100-point quality rubric for blog posts, AI-slop pattern detection.
4. **Multi-tenant by design.** Every script reads `.seo-config.json` at the project root. Drop the pack into any repo, add a 10-line config, and the same skills run for `acme.com`, `widgets.co`, or anything else — isolated cache dirs per slug.
5. **Drift detection that's reproducible.** SQLite baselines on canonical URLs only (constitution Article 14), 17 comparator rules, every alert cites baseline ID + timestamp.
6. **Real tool use, not vibes.** Orchestrators enforce minimum tool counts per task (7 for a full audit, 3 for a quick scan). No "I think your title is fine" — every claim cites a tool output.

---

## Architecture at a glance

```
                ┌──────────────────────┐         ┌──────────────────────┐
   User ─────── │  seo-orchestrator    │  ←──→   │  blog-orchestrator   │ ──── User
                │  (routes 23 tasks)   │ handoff │  (spawns leaf agents)│
                └──────────┬───────────┘         └──────────┬───────────┘
                           │                                │
        ┌──────────────────┼──────────┐         ┌───────────┼──────────────┐
        ▼                  ▼          ▼         ▼           ▼              ▼
   ┌─────────┐      ┌──────────┐  ┌─────────┐  ┌──────┐  ┌──────────┐  ┌───────┐
   │ Atomics │      │ Strategic│  │Monitoring│  │Writing│  │ QA / FC  │  │ Audio │
   │ (audits)│      │ pipelines│  │ + drift  │  │ +brief│  │+canniba- │  │ (TTS) │
   └────┬────┘      └─────┬────┘  └────┬─────┘  └──┬───┘  │ lization │  └───┬───┘
        │                 │            │           │      └────┬─────┘      │
        └─────────────────┴────────────┴───────────┴───────────┴────────────┘
                                       │
                          ┌────────────▼────────────┐
                          │  Constitution (26 art.) │
                          │  + quality gates        │
                          │  (fail-closed checks)   │
                          └────────────┬────────────┘
                                       │
                          ┌────────────▼────────────┐
                          │  Tools layer            │
                          │  • Apify (9 actors)     │
                          │  • Google APIs (6)      │
                          │  • Lighthouse / OSS (8) │
                          │  • Firecrawl + Brave    │
                          │  • Gemini Flash TTS /   │
                          │    MiniMax (Replicate)  │
                          └─────────────────────────┘
```

Detailed flow + leaf-agent spawning: see [ARCHITECTURE.md](ARCHITECTURE.md).

---

## Repo layout

```
operator-seo-skill/
├── README.md              ← you are here
├── INSTALL.md             ← end-to-end install for direct use
├── ARCHITECTURE.md        ← orchestrator flow, leaf agents, phase pipelines
├── CONTRIBUTING.md        ← how to add skills + tools
├── CHANGELOG.md           ← version history
├── LICENSE                ← MIT
├── TEST-PLAN.md           ← original SEO validation harness
├── .env.example           ← required API keys
├── .claude-plugin/        ← plugin manifest + NOTICE
│
├── skills/                ← 51 sub-skills in 11 categories
│   ├── orchestrator/      (2)  seo-orchestrator, blog-orchestrator
│   ├── strategy/          (6)  seo-strategy, seo-plan, seo-geo, blog-strategy, blog-calendar, blog-strategy-progress
│   ├── audits/            (11) seo + blog audit skills
│   ├── content/           (7)  seo + blog content + writing skills
│   ├── technical/         (9)  schema, sitemap, images, programmatic, charts, GEO
│   ├── product/           (4)  product page SEO suite
│   ├── monitoring/        (5)  drift, GSC/GA4, factcheck, cannibalization
│   ├── competitive/       (2)  competitor analysis
│   ├── reporting/         (3)  report assembly + repurposing
│   ├── audio/             (1)  blog-audio (Gemini Flash TTS or MiniMax via Replicate, ~$0.50/audio typical)
│   └── utility/           (1)  seo-help
│
├── agents/                ← 5 leaf-agent personalities (researcher, writer, rewriter, SEO, reviewer)
├── commands/              ← user-invocable slash command bodies
├── references/            ← unified governance: constitution (26 articles), quality gates, schemas
│   └── blog/              ←   15 content-specific reference docs
├── scripts/               ← 49 scripts (Apify, Google, Lighthouse, drift, blog pipeline)
├── templates/             ← Next.js PDF scaffolds + golden examples
│   └── blog/              ←   12 content templates (how-to, listicle, case-study, etc.)
├── hooks/                 ← Claude Code hooks (drift baseline + blog publish)
└── examples/              ← sample state file, drift report, project configs
    └── project-configs/   ←   sample .seo-config + acme.json blog config
```

The split between **governance** (references/), **routing** (skills/orchestrator/), and **execution** (other skills/ + scripts/) is intentional — each layer can be borrowed independently.

---

## Slash commands

If you install the pack into Claude Code (usage mode 3), these become available:

| Command | Pipeline | What it runs |
|---|---|---|
| `/quick-scan <url>` | SEO | 3-tool snapshot of a single URL |
| `/page-analysis <url>` | SEO | Full atomic page audit |
| `/seo-audit <domain>` | SEO | Standard full-site audit |
| `/deep-audit <domain>` | SEO | Multi-tool full-site audit, 11 mandatory tools |
| `/technical-audit <domain>` | SEO | Technical-only (schema, sitemap, hreflang, CWV) |
| `/speed-check <url>` | SEO | Lighthouse + PageSpeed + CrUX |
| `/competitor-seo <domain> vs <competitor>` | SEO | Apify-powered competitive analysis |
| `/keyword-opportunities <domain>` | SEO | Revenue-projected keyword discovery |
| `/content-cluster <topic>` | SEO | Cluster plan with interlinking strategy |
| `/seo-plan <domain>` | SEO | Strategic roadmap (no full pipeline) |
| `/seo-strategy <domain>` | SEO | Full 7-phase strategy pipeline (writes state file) |
| `/seo-remediation-2b <domain>` | SEO | Conditional Phase 2B remediation if Gate A fails |
| `/geo-analysis <domain>` | SEO | AI-search / LLM citation analysis |
| `/product-page-audit <url>` | SEO | Audit a product page against the 12-point checklist |
| `/product-page-spec <url>` | SEO | Generate a product page spec |
| `/product-page-report <url>` | SEO | Assemble a product page report |
| `/generate-seo-report` | SEO | Assemble final PDF report from collected data |
| `/seo-help` | SEO | List all available commands |

Plus blog-orchestrator-invoked workflows (spawned, not slash-command-fronted today): blog research → brief → outline → write → review → factcheck → cannibalization → schema → publish → audio → repurpose.

Each SEO command lives in [commands/](commands/) and dispatches to one or more sub-skills via the orchestrator. Blog flows are orchestrated end-to-end by `blog-orchestrator` reading from research outputs.

---

## Credits & license

MIT licensed. See [LICENSE](LICENSE) and [.claude-plugin/NOTICE](.claude-plugin/NOTICE).

Vendors Google API scripts from [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) (MIT).

Built by [Elioth Fraijó](https://github.com/clawdwork) for Operator Mode.

---

## Episode reference

This package is the artifact discussed in **Operator Mode** — the weekly YouTube show on operator-builder bridge methodology. The episode walks through how the two orchestrators share a constitution, how leaf agents are spawned, and how to compose the pack into your own agent system.
