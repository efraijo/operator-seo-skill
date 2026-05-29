# Gate Inventory

This is the single source of truth for every quality gate in the pack. If a sub-skill claims to "fail closed" or a script "blocks publishing," it traces back to one of the gates documented here.

**Headline numbers:**
- **6 pipeline gates** — places where execution halts pending verdict
- **26 constitutional articles** — the rules each gate checks against
- **9 automatic hard-fail conditions** — sub-set that auto-fail any gate
- **2 scoring rubrics** with ~25+ thresholds (page-type minimums + 100-point blog rubric)
- **1 iteration cap** — meta-gate that prevents infinite remediation loops (3-strike rule)

---

## 1. Pipeline gates (where execution halts)

There are **6 places** in the pipeline where work stops and waits for a verdict. Each runs a critic against the constitution; a Hard Fail (§3) blocks progress.

| # | Gate | Pipeline | When it fires | What it checks | Defined in |
|---|---|---|---|---|---|
| 1 | **Gate A** | SEO strategy | After Phase 4 (Aggregate) | Data completeness, raw_files integrity, sanity of aggregated metrics | [TEST-PLAN.md](TEST-PLAN.md) §Stage 1 |
| 2 | **Gate B** | SEO strategy | After Phase 5 (Plan) | Plan quality, revenue uplift sanity, critic approval (constitution Art 8) | [TEST-PLAN.md](TEST-PLAN.md) §Stage 1 |
| 3 | **Preflight** | Blog | Before write begins | Mandatory files present, intake read, strategy context loaded (Art 1, 22) | [skills/orchestrator/blog-orchestrator/SKILL.md](skills/orchestrator/blog-orchestrator/SKILL.md) Step 1, [scripts/blog_preflight.py](scripts/blog_preflight.py) |
| 4 | **Factcheck** | Blog | After draft v1 | Claim extraction, URL verification, source-tier classification, cross-model critic (Art 16, 19) | [skills/monitoring/blog-factcheck/SKILL.md](skills/monitoring/blog-factcheck/SKILL.md), [scripts/blog_source_verify.py](scripts/blog_source_verify.py) |
| 5 | **Cannibalization** | Blog | After draft v1, before move to intermediate | Cosine similarity vs. existing posts; ≥0.85 = HIGH = block (Art 11, 21) | [skills/monitoring/blog-cannibalization/SKILL.md](skills/monitoring/blog-cannibalization/SKILL.md) |
| 6 | **Finalize / Publish** | Blog | Before move to `published/` | Banned language, voice, schema, drift baseline capture, indexing dry-run (Art 4, 14, 18, 23, 24, 25, 26) | [skills/orchestrator/blog-orchestrator/SKILL.md](skills/orchestrator/blog-orchestrator/SKILL.md) Step 6, [scripts/blog_finalize.py](scripts/blog_finalize.py) |

**Cross-pipeline note:** Finalize (Gate 6) triggers an SEO drift baseline capture (Art 14). That's the bridge between the content and SEO sides of the pipeline — Article 24 makes it explicit.

---

## 2. Constitutional articles (the rule set)

26 articles across two parts. The full text is in [references/constitution.md](references/constitution.md). One-line summary:

### Part 1 — SEO pipeline (Articles 1–14)

| # | Article | Hard Fail? |
|---|---|---|
| 1 | Critic reads intake first | ✅ |
| 2 | Aggregate phase is deterministic (no LLM on raw JSON) | — |
| 3 | Raw archive accumulates (never overwrite) | — |
| 4 | Evidence rules (every claim cites tool output) | ✅ |
| 5 | Atomic sub-skills (each does one thing) | — |
| 6 | Token budgets per phase | — |
| 7 | Indexing API submissions run dry-run first | ✅ |
| 8 | Cross-model critic (generator ≠ critic family) | ✅ |
| 9 | Backlink-gap analysis cites referring domains | — |
| 10 | Drift compare cites 17 rules + baseline ID | — |
| 11 | Cannibalization threshold (cosine ≥0.85 = HIGH) | — |
| 12 | Strategy state file is the source of truth | — |
| 13 | Spawned sub-agents read constitution first | — |
| 14 | Drift baselines on canonical URLs only | ✅ |

### Part 2 — Content pipeline (Articles 15–26)

| # | Article | Hard Fail? |
|---|---|---|
| 15 | Specificity ≥7 entities per 100 words | — |
| 16 | Sourced claims (unsourced stat = factcheck fail) | ✅ |
| 17 | Distinctive POV (voice.json) | — |
| 18 | No banned language (forbidden phrases hard fail) | ✅ |
| 19 | Cross-model critic for content (references Art 8) | ✅ |
| 20 | Hard iteration cap = 3 per gate | — |
| 21 | Cannibalization for content (references Art 11) | — |
| 22 | Files registered in PROJECT.md within same turn | — |
| 23 | URL silo routing (`/blog/<silo>/<slug>`) | ✅ |
| 24 | Auto-submit on publish (Indexing API + drift baseline + PROJECT.md update) | — |
| 25 | Audio versioning discipline (one canonical mp3) | ✅ |
| 26 | Locked published directory (no direct edits) | ✅ |

---

## 3. Hard-fail conditions (auto-fail any gate)

These 9 conditions trigger an automatic gate failure. No score aggregation, no remediation — just block. They are stated in the constitution but listed here for quick reference.

| # | Condition | Article | Where it fires |
|---|---|---|---|
| 1 | No intake read before scoring | Art 1 | Every SEO gate |
| 2 | Unsourced stat in body | Art 4, 16 | Factcheck (Gate 4) |
| 3 | Live Indexing API call without dry-run | Art 7 | Finalize (Gate 6) |
| 4 | Same model family used as both generator and critic | Art 8, 19 | Gate B (Gate 2), Factcheck (Gate 4) |
| 5 | Drift baseline captured against non-canonical URL | Art 14 | Finalize (Gate 6) |
| 6 | Banned phrase from voice.json hit | Art 18 | Finalize (Gate 6) |
| 7 | URL doesn't follow `/blog/<silo>/<slug>` | Art 23 | Preflight (Gate 3), Finalize (Gate 6) |
| 8 | More than one canonical audio file in `published/` | Art 25 | Finalize (Gate 6) |
| 9 | Direct edit on a file already in `published/` | Art 26 | Preflight (Gate 3) |

A gate that hits any of these halts immediately and writes a remediation report to the state file. Article 20 caps total remediation attempts at 3 per gate.

---

## 4. Scoring rubrics (threshold gates)

Where the binary hard-fails don't apply, gates use scoring rubrics. Two rubrics exist:

### 4a. Page-type minimums — [references/quality-gates.md](references/quality-gates.md)

Hard floors per page type:

| Page type | Word min | Title chars | Meta chars |
|---|---|---|---|
| Homepage | 500 | 30–60 | 120–160 |
| Service / category | 800 | 30–60 | 120–160 |
| Product | 600 | 30–60 | 120–160 |
| Blog / article | 1500 | 30–60 | 120–160 |
| Location | 600 | 30–60 | 120–160 |
| (4 more page types) | … | … | … |

Plus location-page safety thresholds:
- **30+ pages** → ⚠️ Warning (review for doorway-page risk)
- **50+ pages** → 🛑 Hard Stop (block deployment)

Programmatic-page safety matrix and image alt-text / internal-link / freshness signals are documented in the same file.

### 4b. Blog 100-point rubric — [references/blog/quality-scoring.md](references/blog/quality-scoring.md)

| Category | Points |
|---|---|
| Content Quality | 30 |
| SEO Optimization | 25 |
| E-E-A-T Signals | 15 |
| Technical Elements | 15 |
| AI Citation Readiness | 15 |
| **Total** | **100** |

Scoring bands map to priority:
- **<60** → Critical (must fix before publishing)
- **60–74** → High priority
- **75–89** → Medium priority
- **90+** → Low priority / ship

The rubric runs in [scripts/analyze_blog.py](scripts/analyze_blog.py) (~1,879 LOC). It's a deterministic pass before the LLM critic evaluates against the constitution.

---

## 5. Iteration cap (meta-gate)

**Constitution Article 20** — any gate that fails 3× escalates to human review. The orchestrator does not auto-iterate further. The counter lives in `state.gates.{preflight,factcheck,cannibalization}.iteration` in the strategy state file.

This exists because [Reflexion (Shinn et al.)](https://arxiv.org/pdf/2303.11366) shows diminishing returns past 3–5 iterations. Letting agents loop indefinitely on a failing gate wastes tokens and produces increasingly desperate remediation. Hard-cap and escalate.

---

## How to add a new gate

If you're extending the pack and need a new gate:

1. **Decide which pipeline.** If it touches SEO data, it lives between Phases in the strategy pipeline. If it touches content, it lives between Steps in the blog orchestrator.
2. **Reference the constitution.** Don't invent new principles. If your gate enforces something not covered in Articles 1–26, propose a new article via PR first ([CONTRIBUTING.md](CONTRIBUTING.md)).
3. **Cite Hard Fail conditions.** Be explicit which of §3's 9 conditions (or new ones) trigger automatic fail.
4. **Use the iteration cap.** Every gate inherits the 3-strike rule from Article 20. Don't override it.
5. **Update this file.** New gates must appear in §1's table. New hard fails appear in §3.

---

## How a viewer should read this in the episode

- **§1** is the headline — "the pack has 6 gates."
- **§2** is the rule set — "and 26 articles govern them."
- **§3** is the teeth — "9 conditions auto-fail any gate. No exceptions."
- **§4** is the nuance — "scoring rubrics handle the gray area where binary hard-fails don't apply."
- **§5** is the safety valve — "after 3 strikes, humans take over. Agents don't infinite-loop."

That's the auditable headline. The pack treats agent quality as a governance problem, not a prompting problem.
