---
description: Complete top-to-bottom SEO strategy — autonomous 7-phase pipeline producing strategy PDF report, content briefs, and technical checklist
argument-hint: "<domain>"
---

# /seo_strategy

Run a complete SEO strategy engagement for a domain. Chains all available tools across 7 phases (Acquire → Discover → Analyze → Aggregate → Plan → Deliver → Report) using a state file for phase continuity. Phase 3 (Aggregate) is a deterministic script that consolidates all raw data into a single report — the LLM never reads raw JSON files. Gate A validates strategic alignment after aggregation, with Phase 2B for targeted remediation if needed. Produces a client-ready strategy package including a 9-14 page print-ready PDF report (14-page golden template).

## Help

If the first argument is `help`, print this block verbatim and stop:

```
/seo_strategy — Complete top-to-bottom SEO strategy (7-phase autonomous pipeline)

USAGE:  /seo_strategy <domain>

INPUTS:
  domain        (required)  Target website (e.g. acme.com)
  competitors   (optional)  Space-separated competitor domains (auto-discovered if omitted)

OUTPUT:
  📊 9-14 page PDF strategy report (print-ready Next.js app)
  📊 Strategy report (markdown)
  📝 Content briefs (10-20 articles ready to write)
  🔧 Technical fixes checklist (prioritized)
  📁 State file (strategy-state.json — enables quarterly re-runs)
  📂 Raw data archive (timestamped Apify outputs for reuse)

PHASES:
  0. Acquire    — deep intake, competitor resolution, seed keyword expansion (100-200 keywords)
  1. Discover   — site baseline, Lighthouse, Ahrefs, broken links, schema
  2. Analyze    — run tools against full keyword arsenal + all competitors
  3. Aggregate  — deterministic script: score, rank, theme, filter → single report (<1 sec)
     GATE A    — critic validates strategic alignment against aggregate report
     2B        — targeted remediation if Gate A fails (specific scripts only, then re-aggregate)
  4. Plan       — content clusters, publication calendar, cannibalization check
     GATE B    — critic validates content plan completeness + cannibalization
  5. Deliver    — compile markdown deliverables
  6. Report     — generate 9-14 page PDF from golden template

TIME:   ~90-130 minutes (fully autonomous)
COST:   ~$5-8 (20-40 Apify calls — deeper data gathering)

EXAMPLES:
  /seo_strategy acme.com
  /seo_strategy maxkickusa.com zyn.com rogue-nicotine.com
```

## Trigger

User runs `/seo_strategy` or asks for a "full SEO strategy", "complete SEO engagement", "top-to-bottom SEO", or "strategy package".

> **Telegram UX:** Slash commands send immediately with no arguments. The intake flow below handles bare `/seo_strategy` gracefully.

## Intake Flow (REQUIRED — run before any phase)

When `/seo_strategy` is invoked, follow this decision tree **before** starting any phase work:

### Step 1: Check for existing state files

Scan `projects/*/research/seo/strategy-state.json` for any existing strategy runs.

**If one or more state files found:**

Present a summary and ask the user to choose:

```
I found an existing SEO strategy for {domain}:
• Started: {date}
• Current phase: {last_completed_phase + 1} of 7 ({phase_name})
• Domain: {domain}

What would you like to do?
1️⃣ **Continue** — resume from Phase {N} where we left off
2️⃣ **Start fresh** — new strategy (I'll archive the old one)
3️⃣ **Different domain** — run a strategy for a different site
```

- If **Continue** → resume from the next incomplete phase (skip intake questions)
- If **Start fresh** → rename old state file to `strategy-state-{date}-archived.json`, then proceed to Step 2
- If **Different domain** → proceed to Step 2

**If no state files found** → proceed to Step 2

### Step 2: Gather context (new strategy)

Ask these questions **one message at a time** (Telegram users can't send multi-part responses easily):

**Q1: Domain**
```
What domain should I analyze? (e.g. acme.com)
```

**Q2: Business concept**
```
Describe your business in 2-3 sentences. What do you do, who's it for, and what makes you different?

(Example: "Agentic-first creator intelligence platform. Enterprise tools at affordable pay-as-you-go pricing. No annual contracts — disruptor positioning.")

The more specific you are, the better my keyword research will be. I'll use this to generate seed keyword themes.
```

**Q3: Goals**
```
What's the #1 goal for this SEO strategy?

• 🚀 More organic traffic (general growth)
• 🎯 Rank for specific keywords (tell me which)
• 🏆 Beat specific competitors (tell me who)
• 💰 Drive more conversions/sales
• 📝 Content roadmap for the next quarter

Or tell me in your own words.
```

**Q4: Competitors**
```
Which competitors should I track? Give me as many as you want (5-10 is ideal).

Examples:
  grin.co modash.io aspire.io creatoriq.com upfluence.com

Or say "find them" and I'll auto-discover.
Or say "find more" after your list and I'll supplement with auto-discovery.
```

**Q5: Target keywords (optional)**
```
Any specific keywords you already want to target? (optional)

List them out or say "skip" and I'll discover them from your business concept.
```

After gathering answers, confirm and start:
```
Got it! Here's the plan:

🎯 Domain: {domain}
📋 Concept: {business_concept}
🏆 Goal: {goal}
⚔️ Competitors: {n} provided {+ auto-discover if requested}
🔑 Seed keywords: {n} provided + {n} I'll generate from your concept

Starting Phase 0 (Data Acquisition) now. This full pipeline takes ~90-130 minutes and runs autonomously. I'll update you at each phase checkpoint.
```

Then proceed to Phase 0 with the gathered context. Store the intake answers in the state file under `meta.intake`:

```json
{
  "meta": {
    "intake": {
      "domain": "acme.com",
      "business_concept": "Agentic-first creator intelligence platform. Enterprise tools at affordable pay-as-you-go pricing. No annual contracts.",
      "goal": "Maximum exposure and market disruption",
      "competitors_provided": ["grin.co", "modash.io", "aspire.io", "creatoriq.com", "upfluence.com"],
      "competitors_mode": "provided+discover",
      "seed_keywords_provided": ["creator intelligence", "influencer marketing platform"],
      "started_at": "2026-02-18T20:00:00Z"
    }
  }
}
```

---

## Inputs

1. **Domain** (required) — gathered via intake flow or from command arguments
2. **Business concept** (gathered via intake) — dissected into seed keyword themes by Phase 0
3. **Competitors** (0, 5, or 10+) — if not provided, auto-discovered; if partially provided, supplemented
4. **Goal** (gathered via intake) — used to weight scoring in Phase 3
5. **Seed keywords** (optional) — user-provided targets; supplemented by concept-derived keywords in Phase 0
6. **Project slug** (optional) — if not provided, derived from domain

## Output

Deliverables saved to `projects/{project}/research/seo/`:

1. **Strategy Report** — `seo-strategy-{domain}-{YYYY-MM-DD}.md` (comprehensive markdown)
2. **Content Briefs** — `content-briefs-{domain}-{YYYY-MM-DD}.md` (top 10-20 articles ready to write)
3. **Technical Checklist** — `technical-fixes-{domain}-{YYYY-MM-DD}.md` (prioritized fix list)
4. **State File** — `strategy-state.json` (machine-readable, enables quarterly re-runs)
5. **Raw Data Archive** — `raw/` directory with timestamped Apify outputs (reusable across runs)

## Data Persistence (CRITICAL)

**Every tool output must be saved to a timestamped file.** Data is never disposable — it forms a reusable research database.

### Directory Structure

```
projects/{project}/research/seo/
├── strategy-state.json                  # master state — references paths, NOT inline data
├── raw/                                 # ALL tool outputs, timestamped, never overwritten
│   ├── ahrefs-{domain}-full-{YYYYMMDD-HHmm}.json
│   ├── ahrefs-{domain}-keywords-{YYYYMMDD-HHmm}.json
│   ├── ahrefs-{comp1}-authority-{YYYYMMDD-HHmm}.json
│   ├── semrush-{domain}-authority-{YYYYMMDD-HHmm}.json
│   ├── serp-{keyword-slug}-{YYYYMMDD-HHmm}.json
│   ├── autocomplete-{seeds}-{YYYYMMDD-HHmm}.json
│   ├── trends-{keywords}-{YYYYMMDD-HHmm}.json
│   ├── lighthouse-{domain}-{YYYYMMDD-HHmm}.json
│   ├── broken-links-{domain}-{YYYYMMDD-HHmm}.txt
│   └── ...
├── classification-config.json           # Phase 0 output: project-specific themes, differentiators, filters
├── keyword-arsenal-{date}.json          # Phase 0 output: 100-200 validated keywords
├── manual-additions.json                # Phase 2B: manual keyword additions (competitor alternatives, etc.)
├── seo-aggregate-{date}.json            # Phase 3 output: full structured aggregate data
├── seo-aggregate-{date}.md              # Phase 3 output: human-readable summary (LLM reads this)
├── seo-strategy-{domain}-{date}.md      # Phase 5 deliverable
├── content-briefs-{domain}-{date}.md    # Phase 5 deliverable (enriched with LLM + FAQ + image + schema specs)
├── technical-fixes-{domain}-{date}.md   # Phase 5 deliverable (includes security headers, CWV, E-E-A-T, GEO fixes)
├── page-specs-{domain}-{date}.md        # Phase 5 deliverable (page-level 16-step SOP specs)
├── data-review-gate-a-{date}.md         # Gate A critic review (after Phase 3)
├── data-review-gate-b-{date}.md         # Gate B critic review (after Phase 4)
├── silo-tiers-{date}.md                 # Phase 4a: 3 silo tier options for client selection
└── cluster-plan-{theme}-{date}.md       # Phase 4b: cluster plans per selected tier
```

### Save Rules

1. **Every `exec` output file** must use the pattern: `raw/{tool}-{target}-{preset}-{YYYYMMDD-HHmm}.json`
2. **Never overwrite** — always append timestamp. Previous runs' data stays intact.
3. **State file references paths** — store `"raw_file": "raw/ahrefs-acme-full-20260218-2230.json"` not inline data blobs
4. **Accumulated keyword pool** — merge across runs, deduplicate by keyword string, keep newest metrics
5. **Re-runs reuse existing data** — if a raw file from today exists for the same tool+target+preset, skip the API call

## State File

**Path:** `projects/{project}/research/seo/strategy-state.json`
**Schema:** `skills/references/strategy-state-schema.json`

The state file is created at the start and updated after each phase. It enables:
- **Resume from checkpoint** — if interrupted, re-run `/seo_strategy` to continue from last complete phase
- **Quarterly refresh** — re-run to compare against previous state and find new opportunities
- **Cross-command data sharing** — other commands read/write to the state file when it exists
- **Data reuse** — raw files persist across runs; future strategies reference accumulated research

## Execution Model

**Autonomous with checkpoints.** Run all 7 phases without prompting the user. Emit a checkpoint summary at each phase boundary so the user can see progress.

**Total estimated time:** 90-130 minutes (Phase 0: 15-25 min, Phases 1-5: 60-90 min, Phase 6: 15-20 min)

### Per-Phase Agent & Thinking Levels

The orchestrator (Flash) spawns different agents with different `--thinking` levels per phase. This optimizes cost while ensuring deep reasoning where it matters most.

| Phase | Agent | Model | Thinking | Why |
|-------|-------|-------|----------|-----|
| **Phase 0 (Acquire)** | `seo` | Pro | `high` | Concept dissection → seed themes → Brave API context gathering → keyword arsenal |
| **Phase 1 (Discover)** | `seo` | Pro | `medium` | Mechanical tool execution — parsing script output |
| **Phase 2 (Analyze)** | `seo` | Pro | `high` | Run tools against full keyword arsenal + all competitors |
| **Phase 3 (Aggregate)** | *script* | N/A | N/A | Deterministic `seo-aggregate.py` — no LLM computation |
| **Gate A (Critic)** | `quality-critic` | GPT-5.2 | `medium` | Checklist-driven review against aggregate report — structured pass/fail |
| **Phase 2B (Remediate)** | `seo` | Pro | `medium` | Run specific scripts from Gate A review — mechanical execution |
| **Phase 4 (Plan)** | `seo` | Pro | `xhigh` | **Highest cognitive demand** — building unique H1s/H2s across 12-20 articles, cannibalization avoidance |
| **Gate B (Critic)** | `quality-critic` | GPT-5.2 | `medium` | Cannibalization detection is rule-based — compare H1s, check duplicates |
| **Phase 5 (Deliver)** | `seo` | Pro | `high` | Narrative synthesis, executive summary writing |
| **Phase 6 (Report)** | `dev-coder` | Flash | `high` | Template population — mechanical data insertion |
| **PDF Review** | `quality-critic` | GPT-5.2 | `medium` | 7-point checklist — structured visual/data review |

**Spawn syntax example:**
```
sessions_spawn({ agentId: "seo", task: "Phase 0...", thinking: "high", label: "seo-strategy-p0-0218" })
```

---

## Phase 0: ACQUIRE — Data Acquisition (15-25 min)

> **Spawn:** `sessions_spawn({ agentId: "seo", thinking: "high", label: "seo-strategy-p0-{MMDD}" })`

**Goal:** Build a massive keyword arsenal (100-200 validated keywords) and resolve the full competitor set BEFORE running any expensive Apify tools.

### Step 1: Dissect Business Concept into Seed Themes

From the intake `business_concept`, extract 5-10 **seed keyword themes**. This is agent reasoning — no tools needed.

**Example:** For "Agentic-first creator intelligence platform. Enterprise tools at affordable pay-as-you-go pricing. No annual contracts."

```
Seed themes:
1. "creator intelligence platform" (product category)
2. "influencer marketing platform" (industry head term)
3. "agentic AI marketing tools" (differentiator)
4. "influencer discovery tool" (feature)
5. "creator analytics" (feature)
6. "no contract influencer software" (pricing differentiator)
7. "pay as you go influencer marketing" (pricing differentiator)
8. "enterprise creator management" (audience)
9. "influencer campaign ROI" (outcome)
10. "creator economy" (industry context)
```

### Step 2: Preliminary Context Gathering via Brave Search

Run **parallel web_search calls** (these are fast, no Apify cost) to validate and expand seed themes:

```
For each seed theme (5-10 calls):
  web_search({ query: "{seed theme}", freshness: "pm" })
```

**From each SERP result, extract:**
- Related search terms
- People Also Ask questions
- Competitor domains that appear
- Long-tail variations
- Intent signals (informational vs commercial vs transactional)

**This gives you:**
- 30-50 additional keyword candidates from SERP context
- Competitor domains you didn't know about (supplement user's list)
- Intent mapping for each theme

### Step 3: Resolve Full Competitor Set

**If user provided competitors:** Use them all. Run authority check on each.
**If user said "find more":** Use provided list + auto-discover via Ahrefs `competitors` preset.
**If user said "find them":** Auto-discover via Ahrefs + supplement from Brave SERP results (domains ranking for seed themes).

```bash
# If auto-discovery needed:
exec({ command: "skills/scripts/run-apify-ahrefs.sh {domain} competitors us '' raw/ahrefs-{domain}-competitors-{YYYYMMDD-HHmm}.json" })
```

**Target: 5-10 confirmed competitors** with at least domain name validated.

### Step 4: Massive Keyword Expansion

Now expand the seed themes into a full arsenal using multiple sources:

**4a. Ahrefs keyword_ideas** — run for each seed theme (5-10 calls):
```bash
# Chain all keyword_ideas calls:
exec({ command: "skills/scripts/run-apify-ahrefs.sh {domain} keyword_ideas us '{seed1}' raw/ahrefs-{domain}-ideas-{seed1slug}-{ts}.json && skills/scripts/run-apify-ahrefs.sh {domain} keyword_ideas us '{seed2}' raw/ahrefs-{domain}-ideas-{seed2slug}-{ts}.json && ..." })
```

**4b. Google Autocomplete** — run for top 5 seed themes:
```bash
exec({ command: "skills/scripts/run-apify-autocomplete.sh '{seed1}' '{seed2}' '{seed3}' '{seed4}' '{seed5}' --output raw/autocomplete-{ts}.json" })
```

**4c. Merge user-provided keywords** — add any keywords from Q5 intake.

### Step 5: Deduplicate and Build Keyword Arsenal

1. Collect ALL keywords from Steps 2-4 (expect 150-300 raw candidates)
2. Deduplicate by exact keyword string
3. Normalize: lowercase, trim whitespace
4. For each keyword, record: `{ keyword, source, volume (if known), kd (if known), intent_guess }`
5. Remove obvious irrelevant terms (wrong industry, wrong language)
6. **Target: 100-200 validated keywords** in the arsenal

### Step 6: Generate Classification Config

Generate `projects/{project}/research/seo/classification-config.json` — the project-specific config that drives the deterministic aggregator in Phase 3. This is a **single LLM reasoning step** (no tools) based on intake data.

**Schema:** `skills/references/classification-config-schema.json`

From the intake data (business_concept, differentiators, competitors, seed themes), generate:

1. **`differentiator_terms`** — 15-30 terms that represent the business's unique value. Include exact brand terms (e.g., "chatgpt") AND semantic equivalents (e.g., "ai marketing"). Keywords matching these get a 3x scoring bonus.

2. **`themes`** — 7-12 theme definitions, each with a name and regex patterns. **Order matters — first match wins.** Put specific themes first (Competitor Alternatives, AI/tech-specific), broadest theme last (e.g., "Influencer Marketing Platform").

3. **`irrelevant_patterns`** — 15-30 regex patterns for spam, person names, foreign terms, unrelated verticals. Competitor brand names are auto-added at runtime — do NOT include them here.

4. **`scoring`** — `volume_floor` (50 default), `strategic_bonus` (3.0 default), `ctr_estimate` (0.01 for greenfield DR 0, 0.03 for established domains).

**This config makes the aggregator fully generic** — no hardcoded business knowledge. Different companies get different configs. The LLM makes ONE strategic call here, then the aggregator runs deterministically.

### Step 6b: Enrich from Platform Capabilities (OPTIONAL)

If `projects/{project}/research/seo/platform-capabilities.md` exists, read it and enrich the classification config:

1. **Add capability-based differentiator terms** — extract unique product feature terminology (e.g., "network mapping", "cohort analysis", "brand DNA") and append to `differentiator_terms`
2. **Add capability theme** — if the product has a unique feature category not covered by existing themes (e.g., "Network Intelligence"), add a theme with regex patterns
3. **Add capability keywords to manual-additions.json** — product-specific long-tail keywords that represent real use cases (e.g., "competitor follower analysis", "audience overlap calculator")

**When to create this document:**
- The product has **documented APIs, skills, or feature specs** that describe capabilities in detail
- The initial content plan feels too generic / doesn't reflect what makes the product unique
- The product has features that competitors lack (category creation opportunities)

**This step is optional but high-impact.** It bridges the gap between SEO keyword data (what people search for) and product reality (what the platform actually does). Without it, content plans tend to be generically competitive. With it, content showcases the product's unique capabilities.

**Source material:** API docs, skill files, feature specs, product README, competitor audits

### Save to Files

**Classification config:** `projects/{project}/research/seo/classification-config.json`

**Keyword arsenal file:** `projects/{project}/research/seo/keyword-arsenal-{date}.json`
```json
{
  "generated_at": "{ISO datetime}",
  "domain": "{domain}",
  "total_keywords": 187,
  "sources": {
    "concept_seeds": 10,
    "brave_serp": 42,
    "ahrefs_keyword_ideas": 98,
    "autocomplete": 31,
    "user_provided": 6
  },
  "keywords": [
    { "keyword": "influencer marketing platform", "volume": 15000, "kd": 70, "source": "concept_seed", "intent": "commercial" },
    { "keyword": "how to find influencers for my brand", "volume": 2500, "kd": null, "source": "brave_serp", "intent": "informational" }
  ]
}
```

### Write to State File

```json
{
  "phases": {
    "acquire": {
      "status": "complete",
      "completed_at": "{ISO datetime}",
      "seed_themes": ["creator intelligence platform", "influencer marketing platform", "..."],
      "competitors_resolved": ["grin.co", "modash.io", "aspire.io", "creatoriq.com", "upfluence.com"],
      "competitors_source": "provided+ahrefs_discovery",
      "keyword_arsenal_file": "keyword-arsenal-{date}.json",
      "keyword_count": 187,
      "keyword_sources": {"concept_seeds": 10, "brave_serp": 42, "ahrefs_keyword_ideas": 98, "autocomplete": 31, "user_provided": 6},
      "raw_files": [
        "raw/ahrefs-{domain}-competitors-{ts}.json",
        "raw/ahrefs-{domain}-ideas-{seed1}-{ts}.json",
        "raw/autocomplete-{ts}.json"
      ],
      "tools_used": ["web_search (×10)", "run-apify-ahrefs.sh keyword_ideas (×5)", "run-apify-autocomplete.sh"]
    }
  }
}
```

### Checkpoint

```
★ ACQUIRE complete: {n} seed themes extracted from business concept, {n} competitors resolved, {n} keywords in arsenal (from {n} sources). Top themes: {theme1}, {theme2}, {theme3}. Proceeding to site baseline...
```

---

## Phase 1: DISCOVER (10-15 min)

> **Spawn:** `sessions_spawn({ agentId: "seo", thinking: "medium", label: "seo-strategy-p1-{MMDD}" })`

**Goal:** Establish site baseline — technical health, content inventory, authority metrics. Run tools against the target domain AND all resolved competitors.

**Prerequisite:** Phase 0 must be complete. Read `phases.acquire.competitors_resolved` from state file for the full competitor list.

### Steps

**Batch 1 — fast commands (run sequentially):**
```bash
web_search({ query: "site:{domain}" })
curl -sL "https://{domain}/robots.txt"
curl -sL "https://{domain}/sitemap.xml"
curl -sL "https://{domain}/llms.txt"
curl -sI "https://{domain}"   # Security headers: HSTS, CSP, X-Frame, X-CT, Referrer-Policy
```

**Batch 2 — local CLI tools (chain in one exec):**
```bash
exec({ command: "mkdir -p projects/{project}/research/seo/raw && skills/scripts/run-seo-crawl.sh 'https://{domain}' --max-pages 50 && skills/scripts/run-lighthouse.sh 'https://{domain}' raw/lighthouse-{domain}-{ts} && skills/scripts/run-lighthouse.sh 'https://{domain}' raw/lighthouse-{domain}-mobile-{ts} --strategy mobile && skills/scripts/run-schema-validator.sh 'https://{domain}' && skills/scripts/run-broken-links.sh 'https://{domain}' raw/broken-links-{domain}-{ts}.txt && skills/scripts/extract-headings.sh 'https://{domain}' > raw/headings-{domain}-{ts}.txt" })
```

> **Platform detection:** From Batch 1 HTML or Batch 2 crawl output, detect the site platform (Shopify, WordPress, Next.js, Wix, Squarespace) and record it in the state file. Platform affects technical fix recommendations (e.g., Shopify theme switching vs WordPress plugin recs).

**Batch 3 — Ahrefs/Semrush for target domain:**
```bash
exec({ command: "skills/scripts/run-apify-ahrefs.sh {domain} full us '' raw/ahrefs-{domain}-full-{ts}.json && skills/scripts/run-apify-semrush-da.sh {domain} --preset authority --output raw/semrush-{domain}-authority-{ts}.json" })
```

**Batch 4 — Authority check for ALL competitors (chain all):**
```bash
exec({ command: "skills/scripts/run-apify-ahrefs.sh {comp1} authority us '' raw/ahrefs-{comp1}-authority-{ts}.json && skills/scripts/run-apify-ahrefs.sh {comp2} authority us '' raw/ahrefs-{comp2}-authority-{ts}.json && ... (for ALL competitors)" })
```

> **All outputs go to `raw/` with timestamps.** The `backgroundMs: 300000` config means scripts block server-side for up to 5 min — no polling needed.

### Write to State File

```json
{
  "phases": {
    "discover": {
      "status": "complete",
      "completed_at": "{ISO datetime}",
      "baseline": {
        "indexed_pages": 42,
        "estimated_traffic": 1200,
        "domain_rating": 73,
        "authority_score": 45,
        "backlinks": 48879,
        "referring_domains": 4922,
        "lighthouse_scores": {"seo": 85, "performance": 72, "accessibility": 91, "best_practices": 88},
        "lighthouse_mobile_scores": {"seo": 80, "performance": 55, "accessibility": 91, "best_practices": 85},
        "core_web_vitals": {"lcp": "2.1s", "cls": "0.05", "tbt": "150ms", "si": "3.2s"},
        "platform": "shopify",
        "security_headers": {"hsts": true, "csp": true, "x_frame_options": true, "x_content_type_options": true, "referrer_policy": false},
        "llms_txt": false,
        "broken_links": 3,
        "sitemap_pages": 38,
        "crawled_pages": 42,
        "existing_h1s": ["..."],
        "existing_titles": ["..."],
        "existing_metas": ["..."],
        "schema_types": ["Product", "Organization"],
        "technical_issues": [{"issue": "...", "severity": "high", "page": "...", "fix": "..."}]
      },
      "competitor_authority": {
        "grin.co": {"dr": 75, "traffic": 63000, "as": 49, "raw_file": "raw/ahrefs-grin.co-authority-{ts}.json"},
        "modash.io": {"dr": 76, "traffic": 169000, "as": 45, "raw_file": "raw/ahrefs-modash.io-authority-{ts}.json"}
      },
      "raw_files": ["raw/ahrefs-{domain}-full-{ts}.json", "raw/semrush-{domain}-authority-{ts}.json", "raw/lighthouse-{domain}-{ts}.json", "raw/broken-links-{domain}-{ts}.txt"],
      "tools_used": ["run-seo-crawl.sh", "run-lighthouse.sh (desktop + mobile)", "extract-headings.sh", "curl -sI (security headers)", "run-apify-ahrefs.sh (full + authority ×N)", "run-apify-semrush-da.sh", "run-schema-validator.sh", "run-broken-links.sh"]
    }
  }
}
```

### Checkpoint

```
★ DISCOVER complete: {domain} — DR {dr}, {indexed_pages} pages indexed, {estimated_traffic}/mo traffic, {n} technical issues found. {n} competitors profiled. Proceeding to deep analysis...
```

---

## Phase 2: ANALYZE (20-30 min)

> **Spawn:** `sessions_spawn({ agentId: "seo", thinking: "high", label: "seo-strategy-p2-{MMDD}" })`

**Goal:** Run deep analysis against the FULL keyword arsenal (100-200 keywords from Phase 0) and ALL competitors. Build content gap matrix, SERP feature map, and trend signals.

**Prerequisites:**
- Read `keyword-arsenal-{date}.json` from Phase 0 — this is your keyword universe
- Read `phases.acquire.competitors_resolved` — these are ALL your competitors
- Read `phases.discover.competitor_authority` — authority data for each competitor

### Steps

**Step 2a — Domain keyword positions:**
```bash
exec({ command: "skills/scripts/run-apify-ahrefs.sh {domain} keywords us '' raw/ahrefs-{domain}-keywords-{ts}.json" })
```

**Step 2b — Competitor keyword positions (for ALL competitors):**
```bash
# Run keywords preset for each competitor to find what they rank for:
exec({ command: "skills/scripts/run-apify-ahrefs.sh {comp1} keywords us '' raw/ahrefs-{comp1}-keywords-{ts}.json && skills/scripts/run-apify-ahrefs.sh {comp2} keywords us '' raw/ahrefs-{comp2}-keywords-{ts}.json && ... (ALL competitors)" })
```

> ⚠️ **The `keywords` preset only returns top 5 keywords per competitor** — often brand terms or irrelevant person names. To get the actual keywords competitors rank for in our niche, **also run `keyword_ideas` against the top 3 competitors by traffic** using the user's seed themes as seeds:
> ```bash
> exec({ command: "skills/scripts/run-apify-ahrefs.sh {top_comp} keyword_ideas us '{seed1}' raw/ahrefs-{top_comp}-ideas-{seed1slug}-{ts}.json && ..." })
> ```
> This returns 20+ keywords with real volume and difficulty data per call.

**Step 2b-filter — Relevance pre-filter (BEFORE adding competitor keywords to arsenal):**
Before adding any competitor keyword as a content gap, verify it passes ALL of these:
- Keyword is in the same language as the target market
- Keyword is NOT a competitor's brand name (check against `acquire.competitors_resolved`)
- Keyword is NOT a person name (heuristic: capitalized + not a product/industry term)
- Keyword has semantic relevance to at least 1 seed theme from Phase 0
- Keyword is NOT in an excluded category (e.g., "free followers", download tools)

> **Note:** The aggregator script (`seo-aggregate.py`) also runs `irrelevant_patterns` from the classification config, but pre-filtering here prevents polluted keywords from inflating Phase 2 metrics.

**Step 2c — SERP analysis for top 10 keywords by volume from arsenal:**
```bash
exec({ command: "skills/scripts/run-apify-serp.sh '{kw1}' '{kw2}' '{kw3}' '{kw4}' '{kw5}' '{kw6}' '{kw7}' '{kw8}' '{kw9}' '{kw10}' --results 100 --output raw/serp-top10-{ts}.json" })
```

**Step 2d — Google Trends for top 5 themes from arsenal:**
```bash
exec({ command: "skills/scripts/run-apify-trends.sh '{theme1}' '{theme2}' '{theme3}' '{theme4}' '{theme5}' --output raw/trends-{ts}.json" })
```

**Step 2e — Build content gap matrix (agent reasoning):**
From competitor keyword data, identify:
- Keywords where ≥1 competitor ranks but we don't → `content_gaps[]`
- Keywords where we rank 11-30 → `quick_wins[]`
- Keywords where KD < 30 and no existing page → `low_hanging_fruit[]`

**Step 2f — Enrich keyword arsenal with real data:**
Update `keyword-arsenal-{date}.json` with actual volume, KD, position data from Ahrefs results. This enriches the Phase 0 arsenal (which may have had null volume/KD for Brave-discovered keywords).

### Write to State File

```json
{
  "phases": {
    "analyze": {
      "status": "complete",
      "completed_at": "{ISO datetime}",
      "keyword_arsenal_file": "keyword-arsenal-{date}.json",
      "enriched_keyword_count": 187,
      "keywords_with_volume": 156,
      "keywords_with_kd": 142,
      "content_gaps": [{"keyword": "...", "competitor": "...", "competitor_position": 3, "volume": 1200}],
      "quick_wins": [{"keyword": "...", "position": 14, "volume": 890, "action": "optimize title"}],
      "low_hanging_fruit": [{"keyword": "...", "volume": 450, "kd": 18, "difficulty_label": "Easy"}],
      "trend_signals": [{"keyword": "...", "trend": "rising", "change_pct": 347}],
      "serp_features": {"featured_snippets": 3, "paa_questions": 28, "knowledge_panels": 1},
      "competitor_keyword_overlap": {
        "grin.co": {"shared": 12, "unique_to_them": 45, "raw_file": "raw/ahrefs-grin.co-keywords-{ts}.json"},
        "modash.io": {"shared": 8, "unique_to_them": 67, "raw_file": "raw/ahrefs-modash.io-keywords-{ts}.json"}
      },
      "raw_files": ["raw/ahrefs-{domain}-keywords-{ts}.json", "raw/serp-top10-{ts}.json", "raw/trends-{ts}.json"],
      "tools_used": ["run-apify-ahrefs.sh keywords (×N)", "run-apify-serp.sh", "run-apify-trends.sh"]
    }
  }
}
```

### Checkpoint

```
★ ANALYZE complete: {n} keywords enriched with real data, {n} content gaps across {n} competitors, {n} quick wins (positions 11-30), {n} low-hanging fruit (KD<30), {n} SERP features mapped, {n} rising trends. Running data quality gate...
```

---

## Phase 3: AGGREGATE (<1 min — deterministic script)

> **No agent spawn needed** — this phase runs a deterministic Python script.
> The script replaces what was previously an LLM-driven 15-minute prioritization phase.

**Goal:** Consolidate all raw JSON data from Phases 0-2 into a single scored, themed, ranked report. The LLM never reads raw JSON files — it reads the aggregate report.

### Step 1: Run the Aggregator Script

```bash
python3 skills/scripts/seo-aggregate.py projects/{project}/research/seo
```

This script:
1. Reads ALL raw JSON files from `raw/` (Ahrefs, autocomplete, SERP, trends, Lighthouse)
2. Reads `strategy-state.json` for intake context (business concept, differentiators, competitors)
3. Deduplicates keywords across all sources
4. Filters irrelevant keywords (brand names, person names, spam, foreign terms, unrelated verticals)
5. Classifies intent (transactional, commercial, informational, navigational)
6. Classifies theme (AI & Agentic, Discovery, Analytics, CRM, Platform, Pricing, Trends, Content, Alternatives)
7. Scores using: `Priority = (Volume × CTR × Trend × Strategic) / (KD × Effort)`
   - Volume floor: 50 for autocomplete/question keywords with 0 volume
   - Strategic bonus: 3x for keywords matching business differentiators
   - Trend multiplier: up to 3x for rising trends
8. Assigns tiers: differentiator > rising_trend > low_hanging_fruit > content_gap > competitor_alternative > high_volume > long_tail
9. Groups into themes and ranks themes by total opportunity

### Output Files

| File | Format | Consumer |
|------|--------|----------|
| `seo-aggregate-{date}.json` | Structured JSON | Programmatic consumption, Gate A script checks |
| `seo-aggregate-{date}.md` | Markdown summary | LLM consumption (Gate A critic, Phase 4 planner) |

### Write to State File

```json
{
  "phases": {
    "aggregate": {
      "status": "complete",
      "completed_at": "{ISO datetime}",
      "script": "seo-aggregate.py",
      "aggregate_json": "projects/{project}/research/seo/seo-aggregate-{date}.json",
      "aggregate_md": "projects/{project}/research/seo/seo-aggregate-{date}.md",
      "metrics": {
        "total_keywords": 232,
        "keywords_with_volume": 66,
        "low_kd": 204,
        "discoverable_volume": 77170,
        "differentiator_keywords": 4,
        "content_gaps": 16,
        "themes": 6,
        "raw_files_processed": 38
      }
    }
  }
}
```

### Checkpoint

```
★ AGGREGATE complete: {n} keywords scored across {n} themes from {n} raw files. Top theme: "{theme}" ({vol}/mo). Differentiator coverage: {pct}%. Running quality gate...
```

### ⚠️ GATE A: Strategic Alignment Review (Critic)

> **Spawn:** `sessions_spawn({ agentId: "quality-critic", thinking: "medium", label: "seo-strategy-gate-a-{MMDD}" })`

**After Phase 3 AGGREGATE**, invoke the quality critic to validate strategic alignment and data completeness.

**Primary input:** `projects/{project}/research/seo/seo-aggregate-{date}.md` (ONE file, ~130 lines)

**Checklist:** `skills/quality-critic/references/seo-data-quality-checklist.md` → Gate A section

**What the critic evaluates:**

1. **Data completeness (A1-A10):** Arsenal size, volume enrichment, KD diversity, competitor coverage, content gaps, trends, SERP data — all readable directly from the aggregate report's "Key Metrics" table
2. **Data quality (A11-A16):** No pollution in top 30, realistic volumes, competitor relevance, raw data integrity, seed quality, enrichment rate
3. **Strategic alignment (A17-A22):** Differentiator keyword coverage (≥10%), theme coverage (every seed theme represented), competitor alternatives present, theme balance, low "Other" bucket, category creation opportunities

**If FAIL:** The critic provides **Phase 2B remediation** — exact script commands with specific seeds and target domains, derived from the aggregate report's gaps. See checklist for examples.

**If PASS:** Proceed to Phase 4.

**Save review to:** `projects/{project}/research/seo/data-review-gate-a-{date}.md`

---

## Phase 2B: Targeted Remediation (5-10 min — only if Gate A fails)

> **Spawn:** `sessions_spawn({ agentId: "seo", thinking: "medium", label: "seo-strategy-p2b-{MMDD}" })`

**Goal:** Fill specific data gaps identified by the Gate A critic. Does NOT re-run Phase 1 or Phase 2 from scratch.

### Steps

1. **Read the critic's Phase 2B script list** from `data-review-gate-a-{date}.md`
2. **Run ONLY the specified scripts** (typically 3-8 Apify calls for missing seeds/competitors)
3. **Re-run the aggregator:**
   ```bash
   python3 skills/scripts/seo-aggregate.py projects/{project}/research/seo
   ```
4. **Critic re-evaluates Gate A** on the new aggregate report
5. **Max 2 iterations** — if still failing after iteration 2, proceed with `"data_quality_caveats"` in state file

### Write to State File

```json
{
  "phases": {
    "remediation_2b": {
      "status": "complete",
      "iteration": 1,
      "completed_at": "{ISO datetime}",
      "scripts_run": ["run-apify-ahrefs.sh upfluence.com keyword_ideas us 'pay per use influencer marketing'", "..."],
      "raw_files_added": ["raw/ahrefs-upfluence.com-ideas-pay-per-use-{date}.json", "..."]
    }
  }
}
```

---

## Phase 4: PLAN (20-30 min)

> **Spawn:** `sessions_spawn({ agentId: "seo", thinking: "xhigh", label: "seo-strategy-p4-{MMDD}" })`
> ⚡ **xhigh thinking required** — building unique H1s/H2s across 12-20 articles and detecting cannibalization requires deep reasoning.

**Goal:** Build content roadmap, technical fix list, and publication calendar.

### Steps

### Primary Input

Read `seo-aggregate-{date}.md` — the single consolidated report from Phase 3. This contains:
- Ranked themes (with keyword counts, volume, avg KD)
- Top 30 ranked keywords (with intent, theme, tier, score)
- Competitor landscape (DR, traffic, top keywords)
- PAA questions (content opportunities)
- Technical issues (from Phase 1 Lighthouse)
- Business context (differentiators, goal, seed themes)

### Step 4a: Present Silo Tiers (from Gate A)

Gate A's PASS output includes a **silo recommendation** with 3 tiers (see `seo-data-quality-checklist.md` § "Silo Recommendation"). Phase 4 does NOT re-derive silos — it formats Gate A's recommendation for client presentation.

**Read:** `data-review-gate-a-{date}.md` § "Silo Recommendation"

**Format as:** `silo-tiers-{date}.md` — a client-facing document with:
- Theme viability assessment table (from Gate A)
- 3 tier options with estimated articles, timeline, and traffic potential
- Gate A's recommended tier with justification
- Estimated content costs per tier (articles × avg cost)
- Which thin themes get absorbed into which silos

**The client selects a tier** (or customizes). Phase 4 continues with the selected tier's silos.

### Step 4b: Content Clusters (per selected tier)

```bash
# For each silo in the selected tier:
# Read: seo-aggregate-{date}.md § "Ranked Themes" for themes
# Read: seo-aggregate-{date}.md § "Top 30 Ranked Keywords" for keyword assignments
# Read: discover.baseline.existing_h1s for cannibalization check
for theme in {selected_tier_themes}; do
  # Run content_cluster command spec internally
  # Read: skills/commands/content-cluster.md
  # Output: projects/{project}/research/seo/cluster-plan-{theme}-{date}.md
done
```

### Step 4c: Content Briefs
Compile from all cluster plans, ranked by priority score from aggregate report. Top 10-20 articles get full briefs.

### Step 4d: Technical Fixes
Read: `seo-aggregate-{date}.md` § "Technical Issues"

### Step 4e: Publication Calendar

Schedule articles across the tier's timeline at 2-4/week cadence. Default 2/week for established domains (anti-spam), up to 4/week for greenfield domains building authority fast. Adjust based on content volume and timeline.

**Anti-Spam Publication Rules (MANDATORY):**
Reference: `skills/references/product-publication-schedule.md`

| Rule | Detail |
|------|--------|
| No bulk publishing | 1-2 articles/week (established), up to 4/week (greenfield) |
| No day-one interlinking | Drip internal links over 12 weeks, not all at once |
| No identical anchors | ≥5 anchor text variants per target page |
| Educational first | Publish informational content before commercial/transactional |
| Natural cadence | Mirror organic growth patterns — avoid clustering |
| Content type sequencing | Educational → Problem-based → Comparison → Buying guides → Safety |

These rules must be embedded in the publication calendar output and enforced by Gate B.

### Step 4f: Cannibalization Check
Cross-check ALL planned article H1s against:
- `discover.baseline.existing_h1s`
- `discover.baseline.existing_titles`
- Other planned article H1s within and across silos

### Cannibalization Rules (from SOP)

- **No two pages** may target the same primary keyword
- **No two H1s** may be semantically identical
- **No two meta descriptions** may overlap >50%
- **If conflict found:** rename the planned article, not the existing page
- **If conflict between planned articles:** merge into one or differentiate intent

### Write to State File

```json
{
  "phases": {
    "plan": {
      "status": "complete",
      "completed_at": "{ISO datetime}",
      "clusters": [
        {"theme": "...", "pillar_page": "/blog/...", "articles": 15, "total_volume": 12000, "cluster_plan_file": "cluster-plan-{theme}-{date}.md"}
      ],
      "content_briefs": [
        {"rank": 1, "h1": "...", "url_slug": "/blog/...", "target_keyword": "...", "volume": 1000, "kd": 18, "word_count": 2000, "meta_description": "..."}
      ],
      "publication_calendar": {"months": 6, "total_articles": 45, "articles_per_week": 2},
      "technical_fixes": [
        {"issue": "missing canonical on /products", "priority": "critical", "effort": "5 min", "page": "/products"}
      ],
      "cannibalization_check": {
        "all_h1s_unique": true,
        "all_metas_unique": true,
        "no_keyword_overlap": true,
        "conflicts": []
      },
      "tools_used": ["content-cluster (internal)"],
      "output_files": ["cluster-plan-{theme1}-{date}.md", "cluster-plan-{theme2}-{date}.md"]
    }
  }
}
```

### Checkpoint

```
★ PLAN complete: {n} content silos planned, {n} articles total, {n} content briefs ready to write. Publication pace: {n}/week over {n} months. {n} technical fixes identified ({n} critical). Running data quality gate...
```

### ⚠️ GATE B: Content Plan Quality Review (Critic)

> **Spawn:** `sessions_spawn({ agentId: "quality-critic", thinking: "medium", label: "seo-strategy-gate-b-{MMDD}" })`

**Before proceeding to Phase 5**, invoke the quality critic to validate content plan completeness and cannibalization safety.

**Checklist:** `skills/quality-critic/references/seo-data-quality-checklist.md` → Gate B section

**What the critic checks:**
- ≥ 10 articles total, ≥ 4 per cluster
- ≥ 80% of top-20 opportunities have a planned article
- Every cluster has a pillar page
- **Zero duplicate H1s** (planned vs planned AND planned vs existing site)
- **Zero duplicate target keywords** across articles
- **Zero duplicate H2 headings** across articles
- Publication cadence ≤ 2/week
- All top themes from Phase 3 have clusters
- Interlinking map connects pillar ↔ articles ↔ product pages

**If FAIL:** The critic returns specific remediation (e.g., "Rename article #7 H1 — conflicts with existing /blog/analytics page"). The SEO agent fixes, then critic re-reviews. Max 2 iterations.

**If PASS:** Proceed to Phase 5.

**Save review to:** `projects/{project}/research/seo/data-review-gate-b-{date}.md`

---

## Phase 5: DELIVER (15-20 min)

> **Spawn:** `sessions_spawn({ agentId: "seo", thinking: "high", label: "seo-strategy-p5-{MMDD}" })`

**Goal:** Compile all findings into client-ready deliverables enriched with page-level implementation specs from the 16-step Product Page SOP.

**References (READ before compiling):**
- `skills/references/product-seo-llm-sop-2026.md` — 16-step Product Page SOP
- `skills/references/eeat-framework.md` — E-E-A-T evaluation framework
- `skills/references/schema-types.md` — required schema types per page type
- `skills/references/product-publication-schedule.md` — anti-spam publication rules

### Steps

1. **Compile Strategy Report** (`seo-strategy-{domain}-{date}.md`)
   - Executive summary (2-3 paragraphs)
   - Current state (from discover phase)
   - **E-E-A-T / YMYL Evaluation** (NEW — see Step 1a below)
   - **GEO Readiness Assessment** (NEW — see Step 1b below)
   - Competitive landscape (from analyze phase)
   - Opportunity analysis — top 20 keywords with scores (from prioritize phase)
   - Content roadmap — silo architecture + publication calendar with anti-spam rules (from plan phase)
   - Technical fixes — prioritized list including security headers and platform-specific recs (from plan phase)
   - Revenue projections (from analyze + prioritize phases)
   - Implementation timeline — 30/60/90 day plan

#### Step 1a: E-E-A-T / YMYL Evaluation

Read `skills/references/eeat-framework.md` and evaluate the target domain:

- **YMYL Detection:** Is the domain in a YMYL category (health, finance, legal, safety)? If yes, flag elevated E-E-A-T requirements.
- **E-E-A-T Score:** Rate Experience (20%), Expertise (25%), Authoritativeness (25%), Trustworthiness (30%) using the framework's signal checklists.
- **Trust Signal Audit:** Check for: author bios, credentials, about page, contact info, privacy policy, HTTPS, reviews, COA/certification links, disclaimers.
- **Improvement Recommendations:** Based on score tier (0-29 Critical, 30-49 Major, 50-69 Moderate, 70-89 Minor, 90+ Maintenance).

Record in state file under `deliver.eeat_evaluation`.

#### Step 1b: GEO Readiness Assessment

From Phase 1 discover data, evaluate AI search readiness:

- **AI Crawler Access:** Check `robots.txt` for GPTBot, ClaudeBot, Google-Extended directives
- **llms.txt Status:** Present/absent (from `discover.baseline.llms_txt`)
- **Citability Score:** Does the site have structured data, entity markup, definition blocks that AI can cite?
- **Brand Mention Visibility:** Run `web_search({ query: "{brand name}" })` and check if AI-generated results cite the domain
- **Recommendations:** Add AI Definition Blocks, Quick Answer Blocks, `/llms.txt` file

Record in state file under `deliver.geo_readiness`.

2. **Compile Content Briefs** (`content-briefs-{domain}-{date}.md`)
   - Top 10-20 articles from plan phase, ranked by priority score
   - Each brief includes:
     - **Standard:** H1, H2 outline, target keyword, secondary keywords, word count, URL slug, meta description, internal linking targets
     - **LLM Optimization (NEW):** AI Definition Block template (2-3 sentence answer: what it is, what it does, who it's for, what's different), Quick Answer Block template (key facts in bullet format)
     - **FAQ Section (NEW):** 6-8 FAQ Q&As sourced from PAA questions (Phase 2 SERP data at `analyze.serp_features.paa_questions`), formatted for FAQPage schema
     - **Image Spec (NEW):** Required image types per article (hero image, infographic/chart, comparison visual), file naming convention, alt tag templates
     - **Schema Requirements (NEW):** Article schema (for blog posts), FAQPage schema (if FAQ section included), BreadcrumbList schema
     - **Internal Linking Plan (NEW):** Specific pages to link to/from, anchor text variants (≥5 per target), drip schedule per anti-spam rules
   - All following SOP cannibalization rules

3. **Compile Technical Checklist** (`technical-fixes-{domain}-{date}.md`)
   - All issues from discover phase, grouped by severity
   - Each with: issue description, affected page, fix instruction, effort estimate
   - **Security Headers (NEW):** From `discover.baseline.security_headers` — flag any missing headers (HSTS, CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy) with fix instructions
   - **Platform-Specific Recommendations (NEW):** Based on `discover.baseline.platform` — e.g., Shopify: theme optimization, app bloat reduction, CDN leverage; WordPress: caching plugin, image optimization plugin; Next.js: ISR configuration
   - **Core Web Vitals Fixes (NEW):** From `discover.baseline.core_web_vitals` — flag any metric exceeding threshold (LCP > 2.5s, CLS > 0.1, TBT > 200ms) with platform-specific fix guidance
   - **E-E-A-T Gaps (NEW):** From Step 1a evaluation — specific trust signal additions needed
   - **GEO Fixes (NEW):** From Step 1b assessment — `/llms.txt` creation, AI crawler access, definition block placement
   - Quick wins first (< 5 min each)

4. **Page-Level Implementation Specs** (`page-specs-{domain}-{date}.md`) (NEW)

   For each key page type on the site (homepage, product pages, category pages, blog pillar pages), produce a mini-spec following the 16-step Product Page SOP:

   | Spec Element | Source SOP Step | What to Include |
   |-------------|----------------|----------------|
   | Title + Meta | Step 3 | Recommended title (50-60 chars), meta description (150-160 chars) |
   | Heading Structure | Step 4 | H1 (unique), H2/H3 outline |
   | AI Definition Block | Step 5 | 2-3 sentence definition block |
   | Quick Answer Block | Step 5 | Key facts in structured format |
   | Image Requirements | Step 7 | Required types, file names, alt tags |
   | Comparison Graphs | Step 8 | 2-3 required charts (if product/comparison page) |
   | Schema Stack | Step 9 | Required JSON-LD types for this page |
   | FAQ Section | Step 10 | 6-12 Q&As from PAA data |
   | Reviews/UGC | Step 11 | Enable reviews, add AggregateRating schema |

   This bridges the site-level strategy into page-level actionable specs.

5. **Revenue Projection**
   ```
   Monthly Revenue = Σ(keyword_traffic × CTR × CVR × AOV)
   ```
   - Use industry benchmarks if no analytics access: CVR = 2-3%, AOV from product prices
   - Project at 3, 6, and 12 month milestones

### Write to State File

```json
{
  "phases": {
    "deliver": {
      "status": "complete",
      "completed_at": "{ISO datetime}",
      "deliverables": {
        "strategy_pdf": "projects/{project}/research/seo/seo-strategy-{domain}-{date}.md",
        "content_briefs": "projects/{project}/research/seo/content-briefs-{domain}-{date}.md",
        "technical_checklist": "projects/{project}/research/seo/technical-fixes-{domain}-{date}.md",
        "page_specs": "projects/{project}/research/seo/page-specs-{domain}-{date}.md",
        "keyword_opportunities_report": "projects/{project}/research/seo/keyword-opportunities-{date}.md"
      },
      "eeat_evaluation": {
        "ymyl_category": false,
        "scores": {"experience": 45, "expertise": 60, "authoritativeness": 55, "trustworthiness": 50},
        "overall_score": 53,
        "tier": "moderate",
        "missing_signals": ["author bios", "COA links", "medical disclaimers"],
        "recommendations": ["Add author credentials to blog posts", "Link to certificates of analysis"]
      },
      "geo_readiness": {
        "llms_txt": false,
        "ai_crawler_access": {"gptbot": "allowed", "claudebot": "allowed", "google_extended": "blocked"},
        "citability_score": 35,
        "brand_mention_visibility": "low",
        "recommendations": ["Create /llms.txt", "Add AI Definition Blocks to product pages", "Add Quick Answer Blocks"]
      },
      "revenue_projection": {
        "total_monthly_traffic": 12000,
        "cvr": 0.025,
        "aov": 39.99,
        "projected_monthly_revenue": 11997
      }
    }
  }
}
```

### Checkpoint

```
★ DELIVER complete: Strategy report, {n} content briefs, and technical checklist compiled. Proceeding to PDF report generation...
```

---

## Phase 6: REPORT (15-20 min)

> **Spawn:** `sessions_spawn({ agentId: "dev-coder", thinking: "high", label: "seo-strategy-p6-{MMDD}" })`

**Goal:** Generate a print-ready PDF strategy report from the state file and research data using the golden-example template.

### Prerequisites

- **Golden example template:** `skills/templates/strategy-report/golden-example-strategy-report.tsx`
- **Template docs:** `skills/templates/strategy-report/GOLDEN-EXAMPLE.md`
- **Generator script:** `skills/templates/strategy-report/generate-strategy-report.sh`
- **State file:** `projects/{project}/research/seo/strategy-state.json`

### Step 1: Scaffold the Report Project

```bash
skills/templates/strategy-report/generate-strategy-report.sh \
  "projects/{project}/research/seo/strategy-state.json" \
  "projects/{project}/deliverables/seo-report"
```

This creates:
- Next.js project at `projects/{project}/deliverables/seo-report/`
- `src/app/page.tsx` — copy of golden-example template (9-14 pages, complete layout)
- `src/app/state-data.ts` — raw extracted data from state file + full constant list in header comments

### Step 2: Install and Start Dev Server

```bash
cd projects/{project}/deliverables/seo-report && npm install && npm run dev
```

### Step 3: Populate Data Constants

The template (`page.tsx`) ships with hardcoded Acme golden-example data. Replace each constant with real client data. Read the `state-data.ts` header for the complete list.

**Data sources per page:**

| Page | Constants to Replace | Data Source |
|------|---------------------|-------------|
| 1 (Cover) | `BRAND` | Client brand.json or manual |
| 2 (Current State) | `BASELINE`, `TOOLS_USED`, `SCHEMAS`, `BROKEN_LINKS` | `state-data.ts` ← discover phase |
| 3 (Competitive) | `COMPETITORS`, `KW_DOMINANCE`, `COMPETITOR_GAPS`, `KW_LANDSCAPE` | `state-data.ts` + `seo-strategy-*.md` competitive section |
| 4 (Opportunities) | `KW_IG`, `KW_IP`, `KW_CE`, `TOTAL_VOL`, `ALL_KW_COUNT` | `cluster-plan-*.md` article maps (split by silo) |
| 5 (Content Roadmap) | `CLUSTERS` | `state-data.ts` ← plan.clusters |
| 6 (Technical Fixes) | `FIXES_CRITICAL`, `FIXES_HIGH`, `FIXES_MEDIUM`, `QUICK_WINS` | `state-data.ts` ← deliver.technical_fixes |
| 7 (Revenue + Timeline) | `REVENUE`, `TIMELINE` | `seo-strategy-*.md` revenue/timeline sections |
| 8 (Silo Architecture) | `SILO_ARTICLES`, `LINKING_MAP` | `cluster-plan-*.md` article tables + internal linking |
| 9 (Article Examples) | `WORKED_EXAMPLES` | `content-briefs-*.md` top 2 briefs |

**Building KW_DOMINANCE and COMPETITOR_GAPS (Page 3):**
These require agent analysis — they are NOT in the state file. The agent must:
1. Read `seo-strategy-*.md` competitive landscape section
2. Identify which keywords each competitor ranks for (from Ahrefs/SERP data)
3. Build the dominance matrix: `{ kw, vol, kd, owners: { Comp: 'est. position' }, acme: 'strategic play' }`
4. Identify content gaps per competitor: `{ comp, gap: 'description of what they don't cover' }`

**Building KW_IG / KW_IP / KW_CE (Page 4):**
Split `prioritize.ranked_opportunities` by silo/theme:
1. Read each `cluster-plan-*.md` to get the article map with all keywords
2. Group into arrays by silo name
3. Each entry: `{ kw, vol, kd, label, score }`
4. Sort each array by score descending

### Step 4: Write Analysis Text

Every "What This Means" callout and summary paragraph must be rewritten for the client's data:

- **Page 1:** Executive summary, key finding, path forward (from strategy report)
- **Pages 2-7:** "What This Means" callouts — plain English, cite specific numbers, state business impact
- **Page 8:** Writing rules and publication cadence
- **Page 9:** Anti-cannibalization checklist, red flags (from content briefs)

### Step 5: Verify Rendering

Open `localhost:3000` and verify:
- All pages render correctly (verify page count matches content)
- No overflow on any page (content fits within 8.5"×11")
- Data is accurate (cross-check against research files)
- All analysis text is client-specific (no leftover Acme references)

### Step 5b: PDF Quality Review (Critic)

> **Spawn:** `sessions_spawn({ agentId: "quality-critic", thinking: "medium", label: "seo-strategy-pdf-review-{MMDD}" })`

**Checklist:** `skills/quality-critic/references/seo-report-checklist.md` (7-point visual/data quality check)

The quality critic reviews the rendered report for: print fit, data accuracy, readability, visual consistency, spacing, brand/legal, and narrative flow. If FAIL, the orchestrator re-spawns `dev-coder` with the critic's feedback, then re-reviews (max 2 iterations).

### Step 6: Deliver

```bash
# Option A: User prints to PDF from browser
# Cmd+P → Save as PDF → 8.5" × 11"

# Option B: Deploy for web access
deploy_web_app Framework=nextjs ProjectPath=projects/{project}/deliverables/seo-report
```

### Write to State File

```json
{
  "phases": {
    "report": {
      "status": "complete",
      "completed_at": "{ISO datetime}",
      "report_project": "projects/{project}/deliverables/seo-report/",
      "pages": 9,
      "deployed_url": "{url or null}"
    }
  }
}
```

### Final Output

```
★ STRATEGY COMPLETE for {domain}

Deliverables:
  📊 Strategy Report (PDF): projects/{project}/deliverables/seo-report/ (9-14 pages)
  📊 Strategy Report (MD):  projects/{project}/research/seo/seo-strategy-{domain}-{date}.md
  📝 Content Briefs ({n}):  projects/{project}/research/seo/content-briefs-{domain}-{date}.md
  🔧 Technical Fixes ({n}): projects/{project}/research/seo/technical-fixes-{domain}-{date}.md
  📁 State File:            projects/{project}/research/seo/strategy-state.json

Summary:
  • Domain Rating: {dr} | Authority Score: {as}
  • Quick Wins: {n} keywords at positions 11-30
  • Content Plan: {n} articles across {n} silos ({n}/week for {n} months)
  • Technical Fixes: {n} critical, {n} high, {n} medium
  • Projected Revenue: ${monthly}/mo at {n} months

Re-run /seo_strategy {domain} in 3 months for a quarterly refresh.
```

---

## Resume from Checkpoint

If `/seo_strategy` is re-run and `strategy-state.json` already exists:

1. Read the state file
2. Find the last phase with `status: "complete"`
3. Start from the next phase
4. If all phases complete, offer to re-run from scratch (quarterly refresh)
5. **Raw data persists across resumes** — `raw/` files are never deleted. Re-runs reuse existing data where available.

### Quarterly Refresh

When re-running a completed strategy:
1. Archive the old state file: `strategy-state-{date}-archived.json`
2. Create fresh state file
3. **Keep existing `raw/` directory** — previous raw data is preserved for comparison
4. Re-run all 7 phases (Phase 0 can skip Ahrefs calls where today's raw data already exists)
5. At the end, diff against archived state: "New opportunities since last run"
6. Diff keyword arsenal against previous: "New keywords discovered / keywords that changed KD or volume"

---

## Cost Estimate

| Phase | Apify Calls | Estimated Cost |
|-------|-------------|---------------|
| Acquire | 6-12 (keyword_ideas ×5-10, autocomplete, competitors) | ~$1.50-3.00 |
| Discover | 3+N (Ahrefs full, Semrush, + authority ×N competitors) | ~$1.00-2.50 |
| Analyze | 2+N (domain keywords, competitor keywords ×N, SERP, Trends) | ~$1.50-3.00 |
| Prioritize | 0 (agent-side analysis) | $0.00 |
| Plan | 0-2 (content cluster may call Ahrefs/SERP) | ~$0.50 |
| Deliver | 0 (compilation only) | $0.00 |
| Report | 0 (template + agent edits) | $0.00 |
| **TOTAL** | **20-40 calls** | **~$5-8** |

> **Cost scales with competitors.** 5 competitors ≈ $5. 10 competitors ≈ $8. The extra cost buys a 5-10× richer keyword database that pays for itself in subsequent strategy runs.

## Autonomous Continuation

This command runs fully autonomously across all 7 phases. Do NOT stop between phases. Do NOT prompt the user for input during execution. Emit checkpoint summaries at each phase boundary but continue immediately to the next phase.

The only acceptable reason to pause is: a critical tool failure that prevents the current phase from completing. In that case, save the state file (with raw_files references intact) and inform the user which phase failed.
