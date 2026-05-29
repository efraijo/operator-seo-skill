# Constitution

> **Purpose**: Constitutional principles enforced at every gate across the unified SEO + content pipeline (research → strategy → write → audit → publish → monitor → repurpose → audio).
> **Pattern**: Constitutional AI ([Bai et al.](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)) — critic scores against an explicit principle list, not threshold checks alone.
> **Created**: 2026-04-28 | **Owners**: seo-orchestrator, blog-orchestrator
> **Loaded by**: every gate prompt in the pipeline. Must be cited before any score is recorded.

This document has two parts:
- **Part 1 — SEO pipeline articles** (drift, indexation, aggregation, backlink-gap)
- **Part 2 — Content pipeline articles** (specificity, voice, sourcing, publishing discipline, audio)

Several principles are shared (cross-model critic, cannibalization threshold, file registration). They're stated once and referenced from both parts.

---

# Part 1 — SEO Pipeline

---

## Why This Document Exists

Threshold checks ("indexation rate ≥ 50%", "≥10 referring domains") create generic remediation. Constitutional checks ("does this drift alert cite a baseline ID and a canonical URL?") create useful remediation. Every gate prompt MUST cite this file before scoring.

This is short on purpose. If the list grows past ~12 articles, the value of each principle drops. Hold the line.

---

## Article 1 — Critic Reads Intake First

No SEO gate may score without first reading the article frontmatter and the strategy-state JSON for the matching silo. Verification: critic output must reference at least 2 of: the article's H1, the silo's primary cluster keyword, the canonical URL, the publication date. If the critic cites none, the gate is contaminated. Re-run.

## Article 2 — Aggregate Phase Is Deterministic

Phase 3 (post-publish aggregate analysis: drift summaries, indexation rollups, GSC trend reports) is **deterministic**. No LLM reads raw GSC JSON or raw drift database rows during aggregation — that work runs in plain Python (`gsc_query.py`, `drift_compare.py`). LLMs only read the deterministic summary output.

## Article 3 — Raw Archive Accumulates

Raw GSC, CrUX, GA4, and drift query payloads land in `~/dev/workspace/projects/acme/research/seo/raw/` (or per-project equivalent). Files are never overwritten — append a date suffix. Re-runs preserve history; aggregate scripts read the archive.

## Article 4 — Evidence Rules

Every drift alert, factcheck failure, cannibalization warning, and backlink-gap recommendation MUST cite:
- A baseline ID + timestamp (drift)
- A source URL with publish date (factcheck)
- A cosine score + 2 candidate URLs (cannibalization)
- A referring domain + DR/PA/SR + first-seen date (backlinks)

No citation = automatic gate fail. Vague "according to industry data" = automatic fail.

## Article 5 — Atomic Skills Are Independently Invocable

Every script in `skills/scripts/` runs from CLI without the orchestrator. `python gsc_query.py acme.com` works. Drift detection, factcheck, cannibalization, indexation submission — all CLI-callable. Orchestrator composes; it does not gate.

## Article 6 — Files Registered in PROJECT.md

After every script save (raw payload, drift baseline, factcheck report, backlink gap analysis), the file path is registered in the relevant `PROJECT.md` File Index within the same turn. Unregistered files are invisible to future agents. **Skill must register; orchestrator must verify.**

## Article 7 — Always Dry-Run Indexing Submissions

Indexing API submissions ALWAYS run in dry-run mode first. The dry-run output (target URL, frontmatter check, robots.txt check, canonical match) is logged. Live submission only happens after the dry-run passes. Quota waste = automatic gate fail.

## Article 8 — Cross-Model Critic for Quality Gates

The Generator (DeepSeek V4 Pro — SEO / Gemini 3 Flash — volume) and Critic (GPT-5.4 Quality Critic) MUST be different models. Same-model self-critique = false agreement. Reference: Self-Refine + AI-slop literature in [`docs/frameworks.md § 11`](../../../.system/features/seo-strategy/v2/docs/frameworks.md). Non-negotiable.

## Article 9 — Hard Iteration Cap (3)

Reflexion ([Shinn et al.](https://arxiv.org/pdf/2303.11366)) shows diminishing returns past 3–5 iterations. Hard cap: **3 per gate.** After 3 fails, escalate to human review — do not auto-iterate further.

## Article 10 — Anti-Slop Rubric in Cannibalization Output

Cannibalization detector output MUST flag generic AI-slop tells (`delve`, `tapestry`, `multifaceted`, `navigate the landscape`, `harness the power`). A 0.85+ cosine match between two posts that *both* contain slop = compounding penalty. Generic phrasing makes posts semantically indistinguishable; that's the cannibalization root cause.

## Article 11 — Cosine ≥0.85 = Cannibalization Threshold

Embedding model: `gemini-embedding-2-preview` at 768 dim (matches `social_listener` pattern). Thresholds:
- ≥0.85 → HIGH (block intermediate → published)
- 0.75–0.85 → MEDIUM (review)
- <0.75 → clean

Threshold drift requires PR + rationale.

## Article 12 — GSC URL Inspection Always Force-Fresh

`gsc_inspect.py` calls always pass `inspectionType=URL_INSPECT&forceFresh=true`. Cached results from indexable-status caches are invalid for indexation diagnosis. Stale cached responses = automatic re-run.

## Article 13 — GA4 Data-Driven Attribution

GA4 Data API queries default to **Data-Driven attribution model** (DDA), not last-click. Channel-attribution mismatches between DDA and last-click are flagged in the report, not silently averaged. Attribution model declared in every report header.

## Article 14 — Drift Baselines on Canonical URLs Only

Drift baselines (`drift_baseline.py`) capture canonical URLs only. Pagination, sort variants, UTM-tagged URLs, and `?ref=` variants are skipped. Canonical mismatches between baseline and observed = critical drift, not a re-baseline trigger.

---

## Application Order — SEO Gates

1. Read this file (Part 1)
2. Read the article frontmatter + relevant strategy-state JSON
3. Read silo-specific quality-gates.md (if applicable)
4. Apply Article-by-Article check, in order, with explicit citations
5. Aggregate score; refuse the gate if any Hard Fail (no intake read, same-model critic, no citation, live indexing without dry-run, non-canonical baseline) triggers

---

# Part 2 — Content Pipeline (blog, repurpose, audio)

These articles govern the content side of the pipeline — what gets written, how it's sourced, what's allowed in the voice, and how publishing is gated. Several articles cross-reference Part 1; where a principle is identical (cross-model critic, cannibalization cosine), the article in Part 1 is canonical.

## Article 15 — Specificity (Anti-Slop)

Every claim that survives `blog_finalize.py` MUST be specific. Specificity = `(real numbers + named entities + concrete examples)` per 100 words. **Minimum: 7 per 100 words.**

Test: "Influencer marketing is changing the landscape" → fails. "Modash dropped Reels analytics in Q3 2024; HypeAuditor's $299/month tier reinstated it as 'On request'" → passes.

## Article 16 — Sourced Claims

Every stat-bearing sentence cites an evidence URL with publish date. Tier 1 (peer-reviewed, primary platform analytics, first-party data) > Tier 2 (industry studies from Buffer/Sprout/Socialinsider/Backlinko/etc.) > Tier 3 (practitioner blogs, with attribution). **Unsourced stat = automatic factcheck fail.** Hedged language ("varies by source") is allowed only when ≥3 sources contradict.

## Article 17 — Distinctive POV

Voice = NN/g 4-D vector from `.styles/<slug>/voice.json`. A reader should be able to tell within 2 paragraphs that this is your brand's post and not a generic SEO blog post. If voice is indistinguishable, refuse the gate.

## Article 18 — No Banned Language

Hard fail on any forbidden phrase from `.styles/<slug>/voice.json#forbidden_phrases`.

Always-fail subset: "best in class", "all-in-one", "AI-powered", "leverage", "cutting-edge", "world-class", "game-changing", "paradigm shift", "in conclusion", "in today's fast-paced", "ever-evolving".

AI-slop tells from `.styles/<slug>/voice.json#ai_slop_tells`: "delve", "tapestry", "multifaceted", "navigate the landscape", "harness the power", "dive into", "in this article we will", "let's explore", "as we step into", "the world of".

## Article 19 — Cross-Model Critic (Content)

Same principle as Article 8 (SEO). Generator (Gemini 3.1 Pro / Gemini 3 Flash) and Critic (GPT-5.4) MUST be different model families for factcheck, voice scoring, and quality grading. Same-model self-critique = false agreement. Non-negotiable.

## Article 20 — Hard Iteration Cap (3)

Reflexion ([Shinn et al.](https://arxiv.org/pdf/2303.11366)) shows diminishing returns past 3–5 iterations. Hard cap: **3 per gate (preflight, factcheck, cannibalization).** After 3 fails, escalate to human review — do not auto-iterate further. Iteration counter lives in `state.gates.{preflight,factcheck,cannibalization}.iteration`.

## Article 21 — Cannibalization (Content)

Same threshold as Article 11 (SEO). Embedding model: `gemini-embedding-2-preview` at 768 dim. Cosine ≥0.85 = HIGH (block intermediate → published), 0.75–0.85 = MEDIUM (review, document siloing rationale), <0.75 = clean.

## Article 22 — Files Registered in PROJECT.md

After every blog deliverable save (intermediate MDX, factcheck report, audio file, hero image, drift baseline), the file path is registered in `projects/<slug>/PROJECT.md` File Index within the same turn. Unregistered files are invisible to future agents. **Skill must register; orchestrator must verify.**

## Article 23 — URL Silo Routing

Every blog post MUST land in `/blog/<silo>/<slug>` per the active strategy-state JSON. Bare `/blog/<slug>` URLs and unsiloed posts = preflight fail. Internal links cite the silo path; canonical URL matches.

## Article 24 — Auto-Submit on Publish

`blog_finalize.py --publish` MUST trigger:
1. Indexing API submission (dry-run first, then live)
2. Drift baseline capture for the new canonical URL (constitution Article 14 — canonical-only)
3. PROJECT.md File Index update (Article 22)

Skipping any step = pipeline fail. The publish gate is the bridge from Content to SEO; it cannot be bypassed.

## Article 25 — Audio Versioning Discipline

Each post has exactly **one canonical audio file** at `published/<slug>.mp3`. Re-narrations move the previous file to `archive/audio-versions/<slug>-<timestamp>.mp3` and update `AUDIO-PLAN.md`. Multiple competing audio files in `published/` = automatic finalize fail.

## Article 26 — Locked Published Directory

`content/blog/published/` is governance-locked: no agent edits a published MDX file without the orchestrator opening a "republish" workflow (preflight + factcheck + drift re-baseline + Indexing API re-submit). Direct edits = constitutional violation. Move to intermediate first; only re-publish through the gate.

---

## Application Order — Content Gates

1. Read this file (Part 2, and Part 1 if a publish gate that touches indexing/drift)
2. Read the article frontmatter + active strategy-state JSON for the silo
3. Read `.styles/<slug>/voice.json`
4. Apply Article-by-Article check, in order, with explicit citations
5. Aggregate score; refuse the gate if any Hard Fail (banned language, no source for stats, same-model critic, non-siloed URL, edit on locked published) triggers

---

*v2 — extended to cover the unified SEO + content pipeline (2026-05-29). Amend by PR — every change requires recorded rationale + re-run of latest dry-run / factcheck.*
