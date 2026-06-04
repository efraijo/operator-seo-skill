# Architecture

How the orchestrator routes tasks, how the quality gates fail closed, and how to extend the pack.

---

## Three layers

```
┌──────────────────────────────────────────────────────────────┐
│  Layer 1 — Governance                                        │
│  references/constitution.md     (14 articles, fail-closed)   │
│  references/quality-gates.md    (content + safety minimums)  │
│  references/eeat-framework.md   (E-E-A-T scoring rubric)     │
└──────────────────────────────────────────────────────────────┘
            ▲                                ▲
            │ enforced by                    │ enforced by
            │                                │
┌──────────────────────────────────────────────────────────────┐
│  Layer 2 — Orchestration                                     │
│  skills/orchestrator/seo-orchestrator/SKILL.md                                   │
│    • 23 task types → 20+ sub-skill dispatches                │
│    • mandatory minimum tool counts per task                  │
│    • multi-phase pipelines (strategy = 7 phases)             │
└──────────────────────────────────────────────────────────────┘
            ▲                                ▲
            │ dispatches to                  │ dispatches to
            │                                │
┌──────────────────────────────────────────────────────────────┐
│  Layer 3 — Atomic sub-skills + tools                         │
│  • Atomic skills: seo-page, seo-content, seo-schema, ...     │
│  • Tools: Apify, Google APIs, Lighthouse, Firecrawl, Brave   │
│  • Config: scripts/project_config.py (.seo-config.json)      │
└──────────────────────────────────────────────────────────────┘
```

The whole point: **Layer 1 is policy, Layer 2 routes, Layer 3 executes.** Sub-skills don't know about each other. The orchestrator knows which to call and in what order. The constitution decides what's acceptable to ship.

---

## Layer 1 — Governance

### Constitution (`references/constitution.md`)

14 articles, every Claude run that touches this skill MUST read them before acting. Highlights:

| Article | Rule | Why it matters |
|---|---|---|
| 1 | Critic reads intake before scoring | Prevents drive-by judgments |
| 2 | Aggregate phase is deterministic | No LLM on raw GSC/CrUX JSON — pure code, reproducible |
| 4 | Drift alerts cite baseline ID + timestamp | Auditable claims |
| 8 | Critic model ≠ generator model | DeepSeek/Gemini generates, GPT-5.4 critiques |
| 11 | Cannibalization threshold: cosine ≥0.85 = HIGH | Numeric, not vibes |
| 14 | Drift baselines on canonical URLs only | No comparing variants |

### Quality gates (`references/quality-gates.md`)

Hard floors per page type:

| Page type | Word min | Title chars | Meta chars |
|---|---|---|---|
| Homepage | 500 | 30–60 | 120–160 |
| Service / category | 800 | 30–60 | 120–160 |
| Product | 600 | 30–60 | 120–160 |
| Blog / article | 1500 | 30–60 | 120–160 |
| Location | 600 | 30–60 | 120–160 |

Plus safety matrices:

- **Programmatic SEO**: integration / template pages safe at scale; location pages with only the city swapped trigger ⚠️ at 30+, 🛑 at 50+ (doorway page protection)
- **AI-generated content**: pattern-detect AI slop ("delve into", "in today's digital landscape", "moreover") and flag, but don't reject legitimate AI-assisted writing

### E-E-A-T framework (`references/eeat-framework.md`)

Scoring rubric for content quality. Every content sub-skill runs the page through it before approval.

---

## Layer 2 — Orchestration

### The hub: `skills/orchestrator/seo-orchestrator/SKILL.md`

Routes by intent. Examples from the routing table:

| User intent | Dispatches to | Min tools |
|---|---|---|
| "Quick scan this URL" | `seo-page` + `speed-check` | 3 |
| "Full SEO audit of this domain" | `deep-audit` → 11 sub-skills | 11 |
| "Why are we losing rankings?" | `seo-drift` + `seo-google` | 4 |
| "Competitor analysis vs X" | `competitor-seo` + `seo-competitor-pages` | 6 |
| "Build an SEO strategy" | `seo-strategy` (7-phase pipeline) | 15+ |
| "Find keyword opportunities" | `keyword-opportunities` | 5 |
| "Optimize for AI search" | `seo-geo` | 4 |

### Mandatory tool floors

The orchestrator refuses to skip data collection. A "deep audit" must call ≥11 distinct tools before any analysis. This is enforced in `skills/orchestrator/seo-orchestrator/SKILL.md` as a checklist the agent must satisfy. The goal: no analytical claims without underlying tool output to cite.

### The 7-phase strategy pipeline

`/seo-strategy <domain>` runs the canonical pipeline. Phase names match [references/strategy-state-schema.json](references/strategy-state-schema.json):

```
Phase 0  — Intake       (domain, goals, competitors via .seo-config.json + Q&A)
   ▼
Phase 1  — Acquire      (seed keywords, competitor resolution, Brave + Ahrefs)
   ▼
Phase 2  — Discover     (Apify + Google + Firecrawl baseline → raw_files[])
   ▼
Phase 3  — Analyze      (competitor + keyword analysis, LLM allowed)
   ▼
Phase 4  — Aggregate    (DETERMINISTIC code, no LLM — Article 2 of constitution)
   ▼   ── Gate A validates here ──
Phase 2B — Remediation  (conditional — only if Gate A fails)
   ▼
Phase 5  — Plan         (prioritized roadmap with revenue projections)
   ▼
Phase 6  — Deliver      (Next.js PDF via templates/strategy-report/)
   ▼
Phase 7  — Report       (final assembled package, archived state file)
```

State persists across phases in a JSON file conforming to [references/strategy-state-schema.json](references/strategy-state-schema.json). You can resume a strategy run by pointing the orchestrator at an existing state file.

### Multi-agent spawning + the Critic role

For Phase 2 (Discover) the orchestrator spawns N parallel sub-agents — one per data source (Apify-Ahrefs, Apify-Semrush, GSC, CrUX, Firecrawl) — running concurrently.

Constitution Article 8 mandates that any critic pass be run by a different model than the generator. In the live pipeline this is **enforced inline within phases** — the test plan spawns a critic-model agent to grade Plan output — not via a separate `seo-critic` agent in your host's agent manifest. If you're composing this into your own system and want stricter enforcement, define a dedicated critic agent or add a hook that fails the phase when generator and critic models match.

The spawn pattern is documented in `skills/orchestrator/seo-orchestrator/SKILL.md` and exercised in `TEST-PLAN.md` under each phase's "Spawn directive."

### The content pipeline (blog-orchestrator)

The second orchestrator at `skills/orchestrator/blog-orchestrator/SKILL.md` handles the content side. Unlike the SEO orchestrator (which routes to atomic sub-skills), the blog orchestrator **spawns leaf agents** with personalities loaded from [agents/](agents/):

| Leaf agent | Personality file | Used in phase |
|---|---|---|
| `blog-researcher` | [agents/blog-researcher.md](agents/blog-researcher.md) | Brief → Research |
| `blog-writer` | [agents/blog-writer.md](agents/blog-writer.md) | Outline → Draft |
| `blog-rewriter` | [agents/blog-rewriter.md](agents/blog-rewriter.md) | Iterate / depth tuning |
| `blog-seo` | [agents/blog-seo.md](agents/blog-seo.md) | Post-write validation |
| `blog-reviewer` | [agents/blog-reviewer.md](agents/blog-reviewer.md) | Quality grading + AI-detect |

The orchestrator runs at depth 0; it spawns leaves at depth 1 with `maxSpawnDepth=1` (leaves cannot spawn further — hard deny). Each leaf reads its personality file and follows the role's constraints.

**Content pipeline phases:**

```
Brief    → Outline   → Write    → Review     → Factcheck → Cannibalization → Schema → Publish → Audio → Repurpose
(brief)    (outline)   (writer)   (reviewer)   (factcheck) (cannib check)    (schema) (finalize) (audio) (repurpose)
```

Each phase has a Hard Iteration Cap of 3 (constitution Article 20). After 3 fails, escalate to human review — do not auto-iterate further.

**Cross-pipeline handoff:** Publish (Article 24) triggers SEO drift baseline capture (Article 14). Blog reads from `research/seo/strategy-state*.json` to know which silos to write into (Article 23). The two orchestrators don't call each other — they hand off via the filesystem and the constitution.

---

## Layer 3 — Atomic sub-skills + tools

### Sub-skill anatomy

Every sub-skill folder has the same shape, regardless of category:

```
skills/<category>/seo-<name>/
├── SKILL.md           ← what it does, when to invoke, output contract
├── commands/          ← (optional) slash commands it provides
└── references/        ← (optional) sub-skill-specific reference docs
```

Example: `skills/audits/seo-page/`, `skills/monitoring/seo-drift/`, `skills/technical/seo-schema/`.

Atomic sub-skills (e.g. `seo-page`, `seo-schema`) do one thing and return structured output. Command sub-skills (e.g. `deep-audit`, `quick-scan`) are user-invocable wrappers that compose atomics.

### Why the apparent duplication

You'll notice pairs like:
- `seo-page` (atomic, bundled, not user-invocable) vs `page-analysis` (user-invocable command wrapper)
- `seo-technical` vs `technical-audit`
- `seo-audit` vs `deep-audit`

The atomic version is the implementation; the command version is the slash-command surface. The orchestrator dispatches atomics; users invoke commands. Keeping them separate lets the orchestrator chain atomics without spawning extra command-shell overhead.

### Tools layer

| Category | Count | Examples |
|---|---|---|
| Apify actors | 9 | Ahrefs, Semrush, Moz, Ubersuggest, SERP, Trends, rank-checker, autocomplete, SEO Ranking |
| OSS CLI wrappers | 8 | Lighthouse, Unlighthouse, PageSpeed, broken-link-checker, accessibility, sitemap-gen, schema-validator, seo-crawl |
| Google APIs | 6 | GSC query, GSC inspect, Indexing notify, CrUX history, GA4 report, Google auth |
| Drift (SQLite) | 4 | baseline, compare, report, history |
| Blog pipeline | 10 | blog_finalize, blog_preflight, blog_validate, blog_source_verify, blog_vocab_analyze, blog_pipeline, analyze_blog, ai_detect, seo_check, strategy_progress |
| Data processing | 6 | fetch_page, parse_html, analyze_visual, seo-aggregate, project_config |
| Utilities | 8 | extract-headings, generate-interlink-map, generate-schema, estimate-revenue, validate-proposal |

All tool scripts are in `scripts/`. None are sub-skill-specific — they're shared infrastructure called by multiple sub-skills.

---

## Multi-tenancy

The skill is designed to run for many projects from a single install. Three mechanisms make this work:

### 1. `project_config.py` discovery

Every script imports `from project_config import load_config`. Discovery order:

1. `--project-root <path>` CLI flag
2. `$SEO_PROJECT_ROOT` env var
3. Walk up from `cwd` looking for `.seo-config.json`
4. Stub config (errors surface at use sites)

### 2. Slug-derived cache dirs

The `slug` field in `.seo-config.json` controls everything namespace-related:

```
slug = "acme"     →    cache_dir = ~/.config/acme-seo/
                       drift db   = ~/.config/acme-seo/drift/baselines.db
                       google     = ~/.config/acme-seo/google-api.json
                       svc acct   = ~/.config/acme-seo/service_account.json
```

Two projects on the same machine never collide because they have different slugs.

### 3. Per-project drift baselines

`seo-drift` writes its SQLite baselines to the project-scoped cache dir. Running drift detection against `acme.com` will never compare to baselines from `widgets.co`.

---

## Hooks

`hooks/hooks.json` defines Claude Code hooks the skill expects:

| Event | Matcher | Action |
|---|---|---|
| `PostToolUse` (planned) | Bash command touching `content/blog/published/*` | `python3 scripts/drift_baseline.py --auto` |

The Phase 2D drift-baseline hook is currently a placeholder. To activate, copy `hooks/hooks.json` into your `~/.claude/hooks/` dir and uncomment the live hooks block.

---

## Extending the pack

### Add a new atomic sub-skill

1. Choose a category folder under `skills/` (`audits/`, `content/`, `technical/`, `product/`, `monitoring/`, `competitive/`, `reporting/`, `strategy/`, `utility/`) — or create a new one if nothing fits.
2. Create `skills/<category>/seo-<name>/SKILL.md` with the standard frontmatter:
   ```yaml
   ---
   name: seo-<name>
   description: One-line purpose
   user-invocable: false
   ---
   ```
3. Document inputs, outputs, and required tools in SKILL.md
4. Add a routing entry to `skills/orchestrator/seo-orchestrator/SKILL.md` so the orchestrator knows when to dispatch
5. (Optional) Add scripts to `scripts/`

### Add a new user-invocable command

1. Create `commands/<name>.md` — the slash command body
2. Inside it, document which atomics to dispatch and the minimum tool count
3. Reference the constitution + quality gates explicitly (orchestrator enforces this, but make it obvious)

### Add a new tool integration

1. Drop the script in `scripts/` (Python or shell)
2. Import `project_config` for paths + slug
3. Load API keys from `$SEO_ENV_FILE` (default `~/.config/seo-skill/.env`)
4. Document the env var in `.env.example` and INSTALL.md §3
5. List the script in the relevant sub-skill's SKILL.md tool list

### Modify the constitution

This is intentionally rare. Constitution changes ripple through every sub-skill's behavior. When you do:

1. Edit `references/constitution.md`
2. Add an entry to a CHANGELOG (create one if needed)
3. Re-run `TEST-PLAN.md` Gate A + Gate B to verify no regression

---

## Where to dig deeper

| Topic | File |
|---|---|
| Routing decisions | [skills/orchestrator/seo-orchestrator/SKILL.md](skills/orchestrator/seo-orchestrator/SKILL.md) |
| Quality philosophy | [references/constitution.md](references/constitution.md) |
| Strategy state file | [references/strategy-state-schema.json](references/strategy-state-schema.json) |
| Page classification | [references/classification-config-schema.json](references/classification-config-schema.json) |
| Audit logging | [references/execution-log-schema.md](references/execution-log-schema.md) |
| Test harness | [TEST-PLAN.md](TEST-PLAN.md) |
| Multi-tenant config | [scripts/project_config.py](scripts/project_config.py) |
