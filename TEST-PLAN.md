# SEO Strategy — Phase-by-Phase Test Plan

> **Note on examples below:** This test plan documents the original validation run against `celavii.com` (the project the skill pack was first built for). Domain references are preserved as historical record — substitute your own domain and config when running the plan yourself. The phase structure, gates, and assertions are domain-agnostic.

> **Target domain:** `celavii.com` (uses self as test subject — data already partially cached from prior runs)
> **Multi-agent workflow:** Orchestrator (Flash) → SEO Agent (Pro) → Dev-Coder (Flash) → Quality-Critic (GPT-5.2)
> **State file:** `projects/celavii/research/seo/strategy-state.json`
> **Config:** `skills.load.extraDirs` includes `agent-workspace/skills/seo` for nested skill discovery

---

## Stage 0: Pre-Flight — Command Registration

Before testing any pipeline phases, verify all commands register correctly.

### Test 0a: Gateway Restart

```bash
pkill -9 -f openclaw-gateway && sleep 3
openclaw gateway run --bind loopback --port 49152 --force
```

### Test 0b: Skills List

```bash
openclaw skills list 2>&1 | grep -i "seo\|keyword\|content-cluster\|quick-scan\|speed-check\|deep-audit"
```

**Expected:** All these should appear as `✓ ready`:
- [ ] `seo-help` (extra source — from workspace/skills/seo/)
- [ ] `seo-orchestrator` (bundled + extra)
- [ ] `seo-strategy` (bundled + extra)
- [ ] `keyword-opportunities` (bundled + extra)
- [ ] `content-cluster` (bundled + extra)
- [ ] `generate-seo-report` (bundled + extra)
- [ ] `competitor-seo` (bundled + extra)
- [ ] `product-page-report` (bundled + extra)
- [ ] `seo-audit-quick` (bundled only)
- [ ] `deep-audit` (extra only)
- [ ] `quick-scan` (extra only)
- [ ] `speed-check` (extra only)
- [ ] `page-analysis` (extra only)
- [ ] `geo-analysis` (extra only)
- [ ] `technical-audit` (extra only)

### Test 0c: /seo_help Command

**Prompt (via Telegram):**
```
/seo_help
```

**Expected:** Full command directory with descriptions, time, and cost for each command.
- [ ] Lists `/seo_strategy`, `/keyword_opportunities`, `/content_cluster`
- [ ] Descriptions match the command spec files
- [ ] Time/cost estimates present

### Test 0d: Individual Command Registration

Test each new command responds (just help/description, don't execute):
```
/quick_scan
/speed_check
/deep_audit
/page_analysis
/geo_analysis
/technical_audit
/product_page_audit
/product_page_spec
/competitor_seo
```

- [ ] Each command responds with its description or prompts for a URL/domain
- [ ] None return "unknown command" or similar

---

## Stage 0.5: Intake Flow Tests

### Test 0e: Bare command with existing state file

**Prompt (via Telegram):**
```
/seo_strategy
```

**What to validate (existing state file present):**
- [ ] Agent scans `projects/*/research/seo/strategy-state.json`
- [ ] Finds existing state, presents summary: domain, current phase, start date
- [ ] Asks: Continue / Start fresh / Different domain
- [ ] Does NOT auto-resume without asking
- [ ] Responds in a single concise message (Telegram-friendly)

### Test 0f: Bare command with NO existing state file

Delete or rename existing state files first, then:

**Prompt (via Telegram):**
```
/seo_strategy
```

**What to validate (no state file):**
- [ ] Agent detects no existing state
- [ ] Asks Q1: "What domain should I analyze?"
- [ ] After domain answer, asks Q2: business context
- [ ] After context, asks Q3: goals (with emoji options)
- [ ] After goal, asks Q4: known competitors
- [ ] Confirms plan and starts Phase 1
- [ ] Stores all answers in `meta.intake` in the state file
- [ ] Questions come **one at a time** (not all at once)

### Test 0g: Command with domain argument (skip intake)

**Prompt:**
```
/seo_strategy celavii.com
```

**What to validate:**
- [ ] If domain is provided as argument, skips Q1 (domain question)
- [ ] Still checks for existing state file for that domain
- [ ] If no state, asks Q2-Q4 (business context, goals, competitors)
- [ ] If existing state, asks continue/fresh

---

## Stage 1: Isolated Phase Tests (SEO Strategy Pipeline)

Run each phase of `/seo_strategy` independently to validate before running the full pipeline.

### Test 0: Phase 0 — ACQUIRE (Data Acquisition)

**Spawn directive:** `agentId: "seo", thinking: "high"`

**Prompt:**
```
/seo_strategy celavii.com

IMPORTANT: Run Phase 0 (ACQUIRE) only, then STOP and show me the checkpoint summary.
Do NOT proceed to Phase 1 yet. I want to validate each phase before continuing.

Read skills/commands/seo-strategy.md for the full spec.
```

**What to validate:**
- [ ] Agent reads `seo-strategy.md` and follows Phase 0 spec
- [ ] Dissects business concept into 5-10 seed keyword themes
- [ ] Runs web_search for each seed theme (5-10 Brave API calls)
- [ ] Resolves full competitor set (uses provided list + auto-discovery if requested)
- [ ] Runs keyword_ideas for multiple seed themes via Ahrefs
- [ ] Runs Google Autocomplete for top 5 seeds
- [ ] Creates `keyword-arsenal-{date}.json` with ≥ 100 keywords
- [ ] Creates `raw/` directory with timestamped output files
- [ ] State file has `phases.acquire` with: seed_themes, competitors_resolved, keyword_arsenal_file, keyword_count, keyword_sources, raw_files
- [ ] Emits checkpoint: "★ ACQUIRE complete: {n} seed themes, {n} competitors, {n} keywords..."

**Data persistence check:**
- [ ] All Apify outputs saved to `raw/` with timestamps (NOT `/tmp/`)
- [ ] State file references file paths, not inline data blobs
- [ ] Keyword arsenal file has source attribution for each keyword

**Token efficiency check:**
- [ ] `backgroundMs: 300000` means scripts block server-side — no manual yieldMs needed
- [ ] Agent chains keyword_ideas calls in single exec
- [ ] Zero `process(poll)` calls observed — loop detection would catch them

---

### Test 1: Phase 1 — DISCOVER (Baseline)

**Spawn directive:** `agentId: "seo", thinking: "medium"`

**Prompt:**
```
Continue /seo_strategy for celavii.com — run Phase 1 (DISCOVER) only.

IMPORTANT: Phase 0 is already complete. Read the state file to get competitors_resolved.
Run Phase 1 only, then STOP and show me the checkpoint summary.

Read skills/commands/seo-strategy.md for the full spec.
```

**What to validate:**
- [ ] Agent reads `phases.acquire.competitors_resolved` from state file
- [ ] Runs all baseline scripts: seo-crawl, lighthouse, ahrefs full, semrush authority, web_search site:, robots.txt, schema validator, broken links
- [ ] Runs authority check for ALL competitors (not just 2-3)
- [ ] All outputs saved to `raw/` with timestamps
- [ ] State file has `phases.discover` with: baseline.*, competitor_authority (for ALL competitors), raw_files[]
- [ ] Emits checkpoint: "★ DISCOVER complete: {domain} — DR {x}, {y} pages indexed... {n} competitors profiled."

**Token efficiency check:**
- [ ] Agent chains scripts in batches (not individual calls)
- [ ] Zero `process(poll)` calls observed
- [ ] No `/tmp/` output paths — all go to `raw/`

---

### Test 2: Phase 2 — ANALYZE (Keywords & Competitors)

**Spawn directive:** `agentId: "seo", thinking: "high"`

**Prompt:**
```
Continue /seo_strategy for celavii.com — run Phase 2 (ANALYZE) only.

Read the state file at projects/celavii/research/seo/strategy-state.json for Phase 1 data.
Read skills/commands/seo-strategy.md Phase 2 for the spec.

STOP after Phase 2 checkpoint. Do NOT proceed to Phase 3.
```

**What to validate:**
- [ ] Reads state file and uses Phase 1 baseline data
- [ ] Runs: ahrefs keywords, ahrefs keyword_ideas, ahrefs competitors, competitor authority+traffic (×2-3), autocomplete, trends, SERP
- [ ] Updates state file with `phases.analyze` section
- [ ] Checkpoint: "★ ANALYZE complete: {n} quick wins, {n} low-hanging fruit, {n} content gaps..."
- [ ] State has: competitors[], top_keywords[], quick_wins[], low_hanging_fruit[], content_gaps[], trend_signals[]

**Critic check:** Cross-reference keyword data — do the volumes/KD values look realistic for celavii.com's niche?

---

### Test 2b: GATE A — Data Quality Critic Review

**Spawn directive:** `agentId: "quality-critic", thinking: "medium"`

**Prompt (to critic agent):**
```
Read skills/quality-critic/references/seo-data-quality-checklist.md → Gate A section.

Review the SEO research data at:
- State file: projects/celavii/research/seo/strategy-state.json (phases.analyze section)
- Any keyword/SERP output files referenced in the state

Run all 15 Gate A checks (A1-A15). Save review to:
projects/celavii/research/seo/data-review-gate-a-{date}.md
```

**What to validate:**
- [ ] Critic reads the checklist and applies all 15 checks
- [ ] If FAIL: critic returns specific remediation actions with tool commands
- [ ] If PASS: greenlight message for Phase 3
- [ ] Review file uses the correct output format

**If FAIL iteration:** Send remediation actions to SEO agent, re-run Gate A after fixes.

---

### Test 3: Phase 3 — PRIORITIZE (Scoring)

**Spawn directive:** `agentId: "seo", thinking: "xhigh"` ⚡ (highest cognitive demand)

**Prompt:**
```
Continue /seo_strategy for celavii.com — run Phase 3 (PRIORITIZE) only.

Read state file for Phases 1-2 data.
Read skills/commands/seo-strategy.md Phase 3 for the scoring formula.

STOP after Phase 3 checkpoint. Do NOT proceed to Phase 4.
```

**What to validate:**
- [ ] No external tools needed — agent-side analysis only
- [ ] Uses the priority scoring formula: `(Volume × CTR × Trend) / (KD × Effort)`
- [ ] Handles KD label mapping correctly (Easy→10, Medium→35, Hard→70, Unknown→15)
- [ ] Assigns tiers: Quick Wins, Low-Hanging Fruit, Content Gaps, Rising Trends
- [ ] Groups into 3-5 strategic themes
- [ ] Updates state with `phases.prioritize.ranked_opportunities[]` and `phases.prioritize.top_themes[]`

**Critic check:** Verify scoring math on 2-3 keywords manually. Check tier assignments make sense.

---

### Test 4: Phase 4 — PLAN (Content Clusters)

**Spawn directive:** `agentId: "seo", thinking: "xhigh"` ⚡ (highest cognitive demand)

**Prompt:**
```
Continue /seo_strategy for celavii.com — run Phase 4 (PLAN) only.

Read state file for Phases 1-3 data.
Read skills/commands/seo-strategy.md Phase 4 for the spec.
Read skills/commands/content-cluster.md for the cluster planning spec.
Read skills/references/product-seo-llm-sop-2026.md for cannibalization rules.
Read skills/references/product-publication-schedule.md for anti-spam cadence.

STOP after Phase 4 checkpoint. Do NOT proceed to Phase 5.
```

**What to validate:**
- [ ] Builds 2-3 content clusters from the top themes
- [ ] Each cluster has: pillar page + 12-20 supporting articles
- [ ] Every article has: unique H1, unique target keyword, URL slug, word count, H2 outline
- [ ] **Cannibalization check PASSES** — zero duplicate H1s/H2s across all articles AND existing site pages
- [ ] Publication calendar: max 2 articles/week, 12+ week schedule
- [ ] Interlinking map with anchor text rotation
- [ ] State file updated with `phases.plan` section

**Critic check:** This is the most important phase to validate:
1. Read every article H1 — are they all truly unique?
2. Check H2s across articles — no repeated patterns?
3. Cross-check planned H1s against `phases.discover.baseline.existing_h1s[]` — no overlap?
4. Publication pace ≤ 2/week?

---

### Test 4b: GATE B — Content Plan Quality Critic Review

**Spawn directive:** `agentId: "quality-critic", thinking: "medium"`

**Prompt (to critic agent):**
```
Read skills/quality-critic/references/seo-data-quality-checklist.md → Gate B section.

Review the content plan at:
- State file: projects/celavii/research/seo/strategy-state.json (phases.plan section)
- Cluster plan files referenced in state
- Cross-reference against phases.discover.baseline.existing_h1s for cannibalization

Run all 20 Gate B checks (B1-B20). Save review to:
projects/celavii/research/seo/data-review-gate-b-{date}.md
```

**What to validate:**
- [ ] Critic reads the checklist and applies all 20 checks
- [ ] **Cannibalization checks (B6-B11)** are the highest priority — any FAIL here is critical
- [ ] If FAIL: critic returns specific remediation (which H1s conflict, which keywords overlap)
- [ ] If PASS: greenlight message for Phase 5
- [ ] Review file uses the correct output format

**If FAIL iteration:** Send remediation to SEO agent (e.g., "Rename article #7 H1"), re-run Gate B.

---

### Test 5: Phase 5 — DELIVER (Compile Deliverables)

**Spawn directive:** `agentId: "seo", thinking: "high"`

**Prompt:**
```
Continue /seo_strategy for celavii.com — run Phase 5 (DELIVER) only.

Read state file for Phases 1-4 data.
Read skills/commands/seo-strategy.md Phase 5 for the spec.

Compile:
1. Strategy report (markdown)
2. Content briefs (top 10-20 articles)
3. Technical fixes checklist

Save all to projects/celavii/research/seo/
STOP after Phase 5 checkpoint. Do NOT proceed to Phase 6.
```

**What to validate:**
- [ ] Three files created:
  - `seo-strategy-celavii.com-{date}.md`
  - `content-briefs-celavii.com-{date}.md`
  - `technical-fixes-celavii.com-{date}.md`
- [ ] Strategy report has: executive summary, current state, competitive landscape, opportunities, content roadmap, technical fixes, revenue projections, 30/60/90 timeline
- [ ] Content briefs have: H1, H2 outline, target keyword, secondary keywords, word count, URL slug, meta description, internal linking targets
- [ ] Revenue projection calculated: `Σ(keyword_traffic × CTR × CVR × AOV)` at 3/6/12 months

**Critic check:** Read each deliverable. Does the strategy report tell a coherent story? Are the briefs actionable?

---

### Test 6: Phase 6 — REPORT (PDF Generation)

**Spawn directive:** `agentId: "dev-coder", thinking: "high"`

**Prompt:**
```
Continue /seo_strategy for celavii.com — run Phase 6 (REPORT).

Read state file for all phase data.
Read skills/commands/seo-strategy.md Phase 6 for the spec.
Read skills/templates/strategy-report/GOLDEN-EXAMPLE.md for the data contract.

Steps:
1. Run the scaffold script: skills/templates/strategy-report/generate-strategy-report.sh
2. Install deps and start dev server
3. Replace ALL golden-example data constants with real celavii.com data from the state file
4. Verify rendering at localhost:3000
5. Show me the preview URL

This is where the coder agent takes over. The SEO agent provides the data, the coder populates the template.
```

**What to validate:**
- [ ] Scaffold script runs and creates Next.js project
- [ ] `npm install && npm run dev` succeeds
- [ ] All 9 pages render correctly at localhost:3000
- [ ] No overflow on any page (fits 8.5"×11")
- [ ] All data is real celavii.com data (no leftover golden-example Celavii dummy values)
- [ ] "What This Means" callouts are written in plain English with specific numbers

**Critic check (7-point checklist):**
1. **Print Fit** — every page within 8.5"×11"?
2. **Data Accuracy** — cross-check 5 numbers against the state file
3. **Readability** — CMO-friendly language?
4. **Visual Consistency** — consistent fonts, colors, spacing?
5. **Spacing & Alignment** — nothing misaligned?
6. **Brand & Legal** — correct company name, footer on every page?
7. **Narrative Flow** — story progresses logically cover→findings→plan→CTA?

---

## Stage 2: Standalone Command Tests

Test individual commands that can run independently of the full pipeline.

### Test 7: Standalone — /keyword_opportunities

**Prompt:**
```
/keyword_opportunities celavii.com
```

**What to validate:**
- [ ] Agent reads `commands/keyword-opportunities.md`
- [ ] Runs all mandatory tools (crawl, ahrefs, autocomplete, trends, rank-checker, SERP, schema)
- [ ] Produces markdown report + scaffolds PDF from keyword-opportunities template
- [ ] PDF renders correctly with real data

---

### Test 8: Standalone — /content_cluster

**Prompt:**
```
/content_cluster celavii.com "instagram analytics"
```

**What to validate:**
- [ ] Agent reads `commands/content-cluster.md`
- [ ] Runs keyword research → builds silo → 12-20 article briefs
- [ ] Cannibalization check passes
- [ ] Produces markdown plan + scaffolds PDF from content-cluster template
- [ ] PDF renders correctly with real data

### Test 8b: Standalone — /quick_scan

**Prompt:**
```
/quick_scan celavii.com
```

**What to validate:**
- [ ] Agent reads `commands/quick-scan.md`
- [ ] Runs fast health check (web_fetch + curl only, no Apify)
- [ ] Returns basic SEO health summary within 2-5 minutes
- [ ] No Apify costs incurred

### Test 8c: Standalone — /speed_check

**Prompt:**
```
/speed_check https://celavii.com
```

**What to validate:**
- [ ] Agent reads `commands/speed-check.md`
- [ ] Runs Lighthouse performance audit
- [ ] Returns CWV metrics: LCP, CLS, INP
- [ ] Identifies specific performance issues

### Test 8d: Standalone — /geo_analysis

**Prompt:**
```
/geo_analysis celavii.com
```

**What to validate:**
- [ ] Agent reads `commands/geo-analysis.md`
- [ ] Checks llms.txt, AI crawler access, citability
- [ ] Returns GEO readiness assessment for AI search (Google AI Overviews, ChatGPT, Perplexity)

---

## Stage 3: Integration & Pipeline Tests

### Test 9: Resume from Checkpoint

**Prompt:**
```
/seo_strategy celavii.com

(After Phase 1-3 complete, kill the session. Re-run:)

/seo_strategy celavii.com
```

**What to validate:**
- [ ] Second run reads existing state file
- [ ] Detects Phase 3 as last completed phase
- [ ] Resumes from Phase 4 (not Phase 1)
- [ ] Completes without re-running Phases 1-3

---

### Test 10: Full Autonomous Pipeline

**Prompt:**
```
/seo_strategy celavii.com
```

**What to validate (end-to-end):**
- [ ] Orchestrator (Flash) spawns correct agents with correct thinking levels per phase
- [ ] Phase 1-2: SEO agent (Pro, medium → high)
- [ ] Gate A: Quality-critic (GPT-5.2, medium) — runs data quality checklist
- [ ] Phase 3-4: SEO agent (Pro, xhigh) — deep reasoning for scoring + planning
- [ ] Gate B: Quality-critic (GPT-5.2, medium) — runs content plan checklist
- [ ] Phase 5: SEO agent (Pro, high) — compile deliverables
- [ ] Phase 6: Dev-coder (Flash, high) — scaffold + populate template
- [ ] PDF Review: Quality-critic (GPT-5.2, medium) — 7-point visual check
- [ ] Orchestrator does NOT pause between phases — autonomous continuation
- [ ] State file updated after every phase
- [ ] All 3 deliverables produced + 9-page PDF report
- [ ] Total time: 75-110 minutes
- [ ] Total cost: ~$3.25 in Apify calls

---

## Notes for Multi-Agent Testing

### Thinking Level Verification

The per-phase thinking levels are specified in `seo-strategy.md` § Per-Phase Agent & Thinking Levels. The orchestrator passes `--thinking` per spawn:

| Phase | Agent | Thinking |
|-------|-------|----------|
| P1 Discover | seo | medium |
| P2 Analyze | seo | high |
| Gate A | quality-critic | medium |
| P3 Prioritize | seo | **xhigh** |
| P4 Plan | seo | **xhigh** |
| Gate B | quality-critic | medium |
| P5 Deliver | seo | high |
| P6 Report | dev-coder | high |
| PDF Review | quality-critic | medium |

### Skill Discovery

Workspace SEO skills are nested under `agent-workspace/skills/seo/` (2 levels deep). OpenClaw's default discovery only scans 1 level. The fix is `skills.load.extraDirs` in `openclaw.json` pointing to the `seo/` subdirectory.

### Command Name Sanitization

OpenClaw sanitizes skill names: hyphens → underscores. So `seo-help` registers as `/seo_help`, `keyword-opportunities` as `/keyword_opportunities`, etc.

### General Rules

- **The orchestrator** should NOT end its turn between phases (when running the full pipeline). It emits checkpoint summaries but continues immediately.
- **The SEO agent** handles Phases 1-5. Phase 6 hands off to the **coder**.
- **The critic** reviews at Gates A/B (data quality) and after Phase 6 (PDF quality).
- If any critic returns FAIL, the responsible agent gets the exact findings and fixes (max 2 iterations).
- For testing, we run each phase separately (Stage 1) before the full pipeline (Stage 3).
