# operator-seo-skill

A reference architecture for SEO agent workflows. 32 sub-skills organized into 10 categories, governed by a 14-article constitution, with multi-tool audits, drift monitoring, and a 7-phase strategy pipeline — all built around the conviction that an SEO agent should cite tool outputs, not vibe-check.

> Built and used in production by Operator Mode. Shared as a knowledge base you can study, adopt wholesale, or selectively borrow from — for Claude Code, OpenClaw, or any agentic system you're composing.

---

## How to use this repo

Three usage modes, in increasing levels of investment:

### 1. Read it as a knowledge base
You don't need to install anything. The most valuable parts of this repo are the **architectural decisions** — read them and apply the patterns to your own system:

| Read | To learn |
|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | How the 3-layer model (Governance / Orchestration / Atomics) keeps responsibilities clean |
| [references/constitution.md](references/constitution.md) | 14 articles that make agent output auditable (critic ≠ generator, deterministic aggregation, cited claims) |
| [references/quality-gates.md](references/quality-gates.md) | Fail-closed quality minimums — how to encode "don't ship slop" as runtime rules |
| [skills/orchestrator/seo-orchestrator/SKILL.md](skills/orchestrator/seo-orchestrator/SKILL.md) | A real orchestrator routing table — 23 task types mapped to specialized sub-skills with mandatory tool-call minimums |
| [skills/monitoring/seo-drift/SKILL.md](skills/monitoring/seo-drift/SKILL.md) | SQLite-backed drift detection — how to make agent monitoring reproducible |
| [references/strategy-state-schema.json](references/strategy-state-schema.json) | A multi-phase state file that lets one pipeline span days and survive resumption |

### 2. Compose it into your own agent system
Borrow the pieces that fit. Each sub-skill folder is self-contained (one SKILL.md + optional references/commands). To incorporate into your own setup:

| You're building | Take from this repo |
|---|---|
| Your own SEO orchestrator | [skills/orchestrator/](skills/orchestrator/) + [references/](references/) — the routing pattern and governance layer |
| A drift monitor for your domain | [skills/monitoring/seo-drift/](skills/monitoring/seo-drift/) + [scripts/drift_*.py](scripts/) — the SQLite baselines and 17-rule comparator |
| Quality gates for any agent | [references/constitution.md](references/constitution.md) + [references/quality-gates.md](references/quality-gates.md) — the patterns generalize beyond SEO |
| Multi-phase pipelines with state | [skills/strategy/seo-strategy/](skills/strategy/seo-strategy/) + [references/strategy-state-schema.json](references/strategy-state-schema.json) — 7-phase pattern with resumable state |
| An OpenClaw integration | The `seo` plugin manifest in [.claude-plugin/plugin.json](.claude-plugin/plugin.json) — same shape OpenClaw uses to register skill packs |
| A skill pack of your own | The whole layout. Fork this repo, swap SEO for your domain (legal, finance, ops), keep the orchestrator + constitution patterns. |

**Composer's note:** you don't need every sub-skill. Most users will adopt 3–6 categories. Drop the rest — but if you remove categories the orchestrator references in its routing table, edit `skills/orchestrator/seo-orchestrator/SKILL.md` to remove those rows too, otherwise the orchestrator will try to dispatch to a skill that isn't there.

### 3. Install it directly
Drop-in install with `git clone ~/.claude/skills/seo` — full setup including API keys, service accounts, and first run is in [INSTALL.md](INSTALL.md). Best if you want an end-to-end SEO agent without porting anything.

---

## What's in here

**32 sub-skills across 10 categories:**

| Category | Purpose | Skills |
|---|---|---|
| **[orchestrator/](skills/orchestrator/)** | Task routing hub. Reads intent, dispatches to atomic skills, enforces minimum tool counts. | `seo-orchestrator` |
| **[strategy/](skills/strategy/)** | Multi-phase planning pipelines with persistent state. | `seo-strategy`, `seo-plan`, `seo-geo` |
| **[audits/](skills/audits/)** | Atomic and user-invocable audit commands. | `seo-audit`, `seo-page`, `deep-audit`, `quick-scan`, `page-analysis`, `technical-audit`, `speed-check`, `geo-analysis` |
| **[content/](skills/content/)** | Content quality, clustering, keyword discovery. | `seo-content`, `content-cluster`, `keyword-opportunities` |
| **[technical/](skills/technical/)** | Technical SEO atomics (schema, sitemap, programmatic). | `seo-technical`, `seo-schema`, `seo-sitemap`, `seo-hreflang`, `seo-images`, `seo-programmatic` |
| **[product/](skills/product/)** | Product page SEO suite. | `seo-product-page`, `product-page-audit`, `product-page-spec`, `product-page-report` |
| **[monitoring/](skills/monitoring/)** | Drift detection + Google Search Console / GA4 / CrUX integration. | `seo-drift`, `seo-google` |
| **[competitive/](skills/competitive/)** | Apify-powered competitor analysis. | `competitor-seo`, `seo-competitor-pages` |
| **[reporting/](skills/reporting/)** | Final report assembly. | `generate-seo-report`, `seo-report-generator` |
| **[utility/](skills/utility/)** | Help / discovery. | `seo-help` |

**Plus infrastructure:**

- **38 scripts** in [scripts/](scripts/) — 9 Apify actors, 6 Google API integrations, 8 OSS CLI wrappers (Lighthouse, broken-links, etc.), 4 drift utilities, and shared helpers
- **Reusable governance** in [references/](references/) — constitution, quality gates, E-E-A-T framework, CWV thresholds, JSON schemas for state files
- **Next.js PDF templates** in [templates/](templates/) — strategy reports, content clusters, keyword opportunities
- **Hooks** in [hooks/](hooks/) — automatic drift baselines on blog publish
- **Examples** in [examples/](examples/) — sample state file, execution log, drift report, project config

---

## What makes it different

1. **A constitution.** [references/constitution.md](references/constitution.md) — 14 articles enforcing critic-separate-from-generator, deterministic aggregation, cited baselines on every drift alert, cannibalization thresholds, and quality gates that fail closed.
2. **Quality gates that fail closed.** [references/quality-gates.md](references/quality-gates.md) — content minimums by page type, doorway-page hard stops (≥50 location pages with only city swapped = blocked), AI-slop pattern detection.
3. **Multi-tenant by design.** Every script reads `.seo-config.json` at the project root. Drop the pack into any repo, add a 10-line config, and the same skills run for `acme.com`, `widgets.co`, or anything else — isolated cache dirs per slug.
4. **Drift detection that's reproducible.** SQLite baselines on canonical URLs only (constitution Article 14), 17 comparator rules, every alert cites baseline ID + timestamp.
5. **Real tool use, not vibes.** The orchestrator enforces minimum tool counts per task (7 for a full audit, 3 for a quick scan). No "I think your title is fine" — every claim cites a tool output.

---

## Architecture at a glance

```
                    ┌─────────────────────┐
   User prompt ──── │  seo-orchestrator   │  ← routes 23 task types
                    └──────────┬──────────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        ▼                      ▼                      ▼
  ┌──────────┐          ┌──────────────┐       ┌─────────────┐
  │ Atomics  │          │  Strategic   │       │ Monitoring  │
  │ (audits, │          │  pipelines   │       │  + drift    │
  │ content, │          │  (strategy,  │       │ (drift,     │
  │ technical│          │  plan, geo)  │       │  google)    │
  │ product) │          │              │       │             │
  └────┬─────┘          └──────┬───────┘       └──────┬──────┘
       │                       │                      │
       └───────────────────────┴──────────────────────┘
                               │
                  ┌────────────▼────────────┐
                  │  Quality gates +        │
                  │  Constitution           │
                  │  (fail-closed checks)   │
                  └────────────┬────────────┘
                               │
                  ┌────────────▼────────────┐
                  │  Tools layer            │
                  │  • Apify (9 actors)     │
                  │  • Google APIs (6)      │
                  │  • Lighthouse / OSS (7) │
                  │  • Firecrawl + Brave    │
                  └─────────────────────────┘
```

Detailed flow + agent spawning: see [ARCHITECTURE.md](ARCHITECTURE.md).

---

## Repo layout

```
operator-seo-skill/
├── README.md              ← you are here
├── INSTALL.md             ← end-to-end install for direct use
├── ARCHITECTURE.md        ← orchestrator flow, phase pipeline, spawning
├── CONTRIBUTING.md        ← how to add skills + tools
├── CHANGELOG.md           ← version history
├── LICENSE                ← MIT
├── TEST-PLAN.md           ← original validation harness
├── .env.example           ← required API keys
├── .claude-plugin/        ← plugin manifest + NOTICE
│
├── skills/                ← 32 sub-skills in 10 categories
│   ├── orchestrator/      ←   the routing hub
│   ├── strategy/          ←   3 skills — multi-phase planning
│   ├── audits/            ←   8 skills — full-site + page audits
│   ├── content/           ←   3 skills — content quality, clusters
│   ├── technical/         ←   6 skills — schema, sitemap, programmatic
│   ├── product/           ←   4 skills — product page SEO suite
│   ├── monitoring/        ←   2 skills — drift + Google APIs
│   ├── competitive/       ←   2 skills — competitor analysis
│   ├── reporting/         ←   2 skills — PDF report assembly
│   └── utility/           ←   1 skill — /seo-help
│
├── commands/              ← user-invocable slash command bodies
├── references/            ← governance: constitution, quality gates, schemas
├── scripts/               ← 38 scripts (Apify, Google, Lighthouse, drift)
├── templates/             ← Next.js PDF scaffolds + golden examples
├── hooks/                 ← Claude Code hooks (drift auto-baseline)
└── examples/              ← sample .seo-config, state file, drift report
```

The split between **governance** (references/), **routing** (skills/orchestrator/), and **execution** (other skills/ + scripts/) is intentional — each layer can be borrowed independently.

---

## Slash commands

If you install the pack into Claude Code (usage mode 3), these become available:

| Command | What it runs |
|---|---|
| `/quick-scan <url>` | 3-tool snapshot of a single URL |
| `/page-analysis <url>` | Full atomic page audit |
| `/seo-audit <domain>` | Standard full-site audit |
| `/deep-audit <domain>` | Multi-tool full-site audit, 11 mandatory tools |
| `/technical-audit <domain>` | Technical-only (schema, sitemap, hreflang, CWV) |
| `/speed-check <url>` | Lighthouse + PageSpeed + CrUX |
| `/competitor-seo <domain> vs <competitor>` | Apify-powered competitive analysis |
| `/keyword-opportunities <domain>` | Revenue-projected keyword discovery |
| `/content-cluster <topic>` | Cluster plan with interlinking strategy |
| `/seo-plan <domain>` | Strategic roadmap (no full pipeline) |
| `/seo-strategy <domain>` | Full 7-phase strategy pipeline (writes state file) |
| `/seo-remediation-2b <domain>` | Conditional Phase 2B remediation if Gate A fails |
| `/geo-analysis <domain>` | AI-search / LLM citation analysis |
| `/product-page-audit <url>` | Audit a product page against the 12-point checklist |
| `/product-page-spec <url>` | Generate a product page spec |
| `/product-page-report <url>` | Assemble a product page report |
| `/generate-seo-report` | Assemble final PDF report from collected data |
| `/seo-help` | List all available commands |

Each command lives in [commands/](commands/) and dispatches to one or more sub-skills via the orchestrator.

---

## Credits & license

MIT licensed. See [LICENSE](LICENSE) and [.claude-plugin/NOTICE](.claude-plugin/NOTICE).

Vendors Google API scripts from [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) (MIT).

Built by [Elioth Fraijó](https://github.com/clawdwork) for Operator Mode.

---

## Episode reference

This package is the artifact discussed in **Operator Mode** — the weekly YouTube show on operator-builder bridge methodology. The episode walks through how the orchestrator routes tasks, why the constitution exists, and how to compose the pack into your own agent system.
