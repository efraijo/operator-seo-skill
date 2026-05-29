---
name: blog-factcheck
description: Cross-model factcheck for blog posts. Extract statistical claims (numbers, percentages, named sources, dollar amounts), verify each via WebFetch against the cited URL, score match confidence (1.0 exact, 0.7-0.9 paraphrase, 0.3-0.6 weak, 0.0 not found, N/A unverified), classify sources by tier (Tier 1 peer-reviewed/primary > Tier 2 vendor research > Tier 3 practitioner blog), and HARD-FAIL the publish gate on any claim with score <0.7 or unsourced stat. Generator (Gemini 3.1 Pro Blogger / Gemini 3 Flash) ≠ Critic (GPT-5.4 Quality Critic). Hard cap 3 iterations.
user-invokable: true
argument-hint: "<file>"
---

# Blog Fact-Check

Cross-model factcheck for Acme blog posts. Phase 2B of seo-strategy/v2. **Vendored from claude-blog (MIT)** — namespace-adapted to Acme's agent stack and constitutional rubric.

> **Constitution**: Reads `skills/blogger/references/constitution.md` Articles 2 (Sourced Claims), 5 (Cross-Model Critic), 6 (Iteration Cap) before every gate.

---

## Why This Exists

The 2 articles shipped this week (free-instagram-audience-overlap-tools, influencer-audience-intelligence) had a HypeAuditor pricing inconsistency that took manual reconciliation to resolve. Factcheck catches those at draft time, not after publish.

Two failure modes covered:
1. **Cited but wrong** — the URL doesn't actually contain the claimed stat (or contains a different number)
2. **Uncited** — the claim has no source URL at all (Constitution Article 2 hard-fail)

---

## Architecture

### Cross-Model Boundary (Constitution Article 5)

| Role | Agent | Model | Why |
|------|-------|-------|-----|
| **Generator** | `blogger` | Gemini 3.1 Pro `high` (`google/gemini-3.1-pro-preview`) | Wrote/rewrote the article being checked — creative voice + 1M ctx |
| **Generator (alt)** | `blogger` (high-volume) | Gemini 3 Flash | Fallback for batch runs |
| **Critic** | `quality-critic` | GPT-5.4 `xhigh` (`openai/gpt-5.4`) | xhigh reasoning for citation/factcheck precision (pending A/B vs DeepSeek V4 Pro) |

The Generator never self-reviews. The Critic agent is spawned via `sessions_spawn({ agentId: "quality-critic", ... })` from `fact_checker.py`. Cross-model isolation is enforced at the agent boundary, not in any one script.

### Hard Iteration Cap (Constitution Article 6)

`fact_checker.py` enforces **3 iterations max**. After third fail → escalate to human review; do not auto-iterate. Counter lives in the report's `iteration` field.

---

## Pipeline

```
1. blog_preflight.py runs → if structural gates pass, invokes fact_checker.py
2. fact_checker.py:
   a. Reads target MDX file
   b. Spawns quality-critic agent with the SKILL.md prompt + article
   c. Critic emits structured JSON (claims + scores + tier classification)
   d. Helpers (claim_verifier.py, source_validator.py) provide deterministic tools
3. fact_checker.py exit codes:
   0 = PASS (all claims ≥0.7, all stats sourced, no banned phrases)
   1 = WARN (paraphrase/weak claims; manual review recommended)
   2 = FAIL (any score <0.3, any unsourced stat, banned-language hit)
4. Phase 2D hooks block save on exit code 2
```

---

## Workflow (Critic Prompt)

This section is the prompt the Quality Critic agent receives. The orchestrator (`fact_checker.py`) loads the article + this prompt and spawns the agent.

### Step 1: Read the Blog Post

Read the target MDX file from the workspace. Identify all sections containing data claims. Read `references/constitution.md` Articles 2 and 5 BEFORE scoring.

### Step 2: Extract Statistical Claims

Scan the full text for every claim that includes a number, percentage, dollar amount, or named source. Build a claims list with these fields:

| Field | Description |
|-------|-------------|
| claim_text | The exact sentence or phrase containing the statistic |
| value | The numeric value (e.g., "42%", "$1.2M", "3x") |
| attribution | Named source if present (e.g., "HubSpot", "IMH 2026", "Backlinko study") |
| url | Cited URL if present (from markdown link or parenthetical) |
| location | Heading or line number where the claim appears |

### Step 3: Verify Cited Claims

For each claim with a URL:
1. Call `claim_verifier.py <url> --pattern "<value>"` (deterministic helper) — fetches page, regex-matches the value
2. If the helper returns a confidence score, accept it
3. If the helper returns ambiguous, fall back to manual WebFetch + reasoning
4. Process claims sequentially to avoid rate-limiting source sites

### Step 4: Classify Source Tier

For every cited claim, call `source_validator.py <url>` to classify:
- **Tier 1**: peer-reviewed (`*.nature.com`, `arxiv.org`), primary platform analytics (`developers.google.com`, `business.tiktok.com`), first-party Acme data (`acme.com/data`, our internal dashboards), IMH 2026 attribution
- **Tier 2**: vendor research (`buffer.com/library`, `sproutsocial.com/insights`, `socialinsider.io/blog`, `vidiq.com/blog`, `animalz.co/blog`), reputable studies with methodology disclosure (`backlinko.com/research`)
- **Tier 3**: practitioner blogs, news roundups, secondary aggregators

Tier 3 is OK only with explicit attribution. Tier 1 contradicting Tier 2/3 → automatic FAIL.

### Step 5: Flag Uncited Claims (Constitution Article 2)

For every claim without a URL:
- Mark `status: UNVERIFIED`
- Per Article 2: any unsourced stat-bearing sentence is a HARD FAIL (severity HIGH)
- Suggest a search query the user can run

### Step 6: Generate Verification Report

Output JSON to stdout matching:

```json
{
  "file": "path/to/post.mdx",
  "iteration": 1,
  "verdict": "PASS | WARN | FAIL",
  "summary": {
    "total_claims": 17,
    "verified": 12,
    "paraphrase": 3,
    "weak": 1,
    "not_found": 1,
    "unverified": 0,
    "tier_1": 8,
    "tier_2": 7,
    "tier_3": 2,
    "hard_fails": 1
  },
  "claims": [
    {
      "id": 1,
      "claim_text": "...",
      "value": "...",
      "attribution": "...",
      "url": "...",
      "location": "## Section heading",
      "score": 1.0,
      "status": "VERIFIED",
      "tier": 1,
      "notes": "Exact match found"
    }
  ],
  "hard_fails": [
    { "claim_id": N, "reason": "unsourced stat" }
  ],
  "recommended_actions": [
    "Replace claim N source — Tier 3 contradicts Tier 1 IMH 2026"
  ]
}
```

---

## Verification Scoring

| Score | Status | Criteria |
|-------|--------|----------|
| 1.0 | VERIFIED | Exact value found on cited page in matching context |
| 0.7-0.9 | PARAPHRASE | Similar data, different wording / rounding / timeframe |
| 0.3-0.6 | WEAK | Source page covers topic but specific stat absent |
| 0.0 | NOT FOUND | Cited page does not contain claimed data |
| N/A | UNVERIFIED | No source URL — Article 2 hard fail |

Examples:
- "43%" claim → source says "nearly half" → 0.8
- "2025 data" claim → source has "2024" → 0.7
- Citing homepage when stat lives on a subpage → 0.3
- 404 / unreachable URL → 0.0

---

## Hard-Fail Triggers (verdict=FAIL, exit 2)

1. Any score < 0.3 (Constitution Article 4: evidence rules)
2. Any UNVERIFIED stat (Article 2: sourced claims)
3. Any banned phrase from `voice.json#forbidden_phrases` (Article 4)
4. Any `ai_slop_tells` term (Article 4)
5. Tier 3 source contradicting Tier 1 / Tier 2 source already in the post
6. >3 iterations attempted (Article 6)

---

## CLI

```bash
# Single article
python skills/blogger/blog-factcheck/scripts/fact_checker.py path/to/post.mdx

# Batch — pipe through orchestrator
ls projects/acme/content/blog/intermediate/*.mdx | xargs -n1 \
  python skills/blogger/blog-factcheck/scripts/fact_checker.py

# As a gate from blog_preflight.py (Phase 2B.7) — automatic
python skills/blogger/scripts/blog_preflight.py path/to/post.mdx
# preflight calls fact_checker.py if structural gates pass
```

---

## Cross-Skill Wiring

| Trigger | What runs |
|---------|-----------|
| `blog_preflight.py` (Phase 2B.7) | Structural gates pass → invoke `fact_checker.py` → block on exit 2 |
| `/blog factcheck <file>` | Direct invocation via blog-orchestrator routing |
| Phase 2D hooks (`blogger/hooks/hooks.json`) | PostToolUse on intermediate MDX writes → run factcheck |
| `blog_finalize.py --publish` (Phase 1) | Already gates on preflight; preflight gates on factcheck |

---

## Limitations

- **Paywalled content**: WebFetch can't auth past login walls → score 0.5 with paywall note
- **Dynamic pages**: JS-rendered content may not extract → flag and continue
- **PDF sources**: WebFetch may not parse PDFs reliably → flag for manual review
- **Archived pages**: 404 → suggest `web.archive.org/web/*/<url>`
- **Rate limits**: Process max 10 URLs per run; remainder marked SKIPPED

---

## Reference Files

- `../references/constitution.md` — 12 blog constitutional articles (esp. 2, 4, 5, 6)
- `../references/eeat-signals.md` — E-E-A-T factor weighting (Tier 1 source bias)
- `${WORKSPACE_ROOT:-$HOME/.claude/workspace}/.styles/acme/voice.json` — `forbidden_phrases` + `ai_slop_tells`

---

## Vendored From

`claude-blog` ([MIT](https://github.com/AgriciDaniel/claude-blog)) `skills/blog-factcheck/SKILL.md` (135-line prompt-only skill). Acme adaptation: added cross-model critic boundary (agent-spawn), 3-iteration cap, Tier classification per source, JSON output schema, hard-fail trigger list cited to constitution articles. The 3 helper scripts (`fact_checker.py`, `claim_verifier.py`, `source_validator.py`) are Acme-authored — upstream had no Python helpers (only the prompt).
