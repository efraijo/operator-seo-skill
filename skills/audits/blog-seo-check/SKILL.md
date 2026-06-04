---
name: blog-seo-check
description: >
  Hardened post-writing SEO validation. Loads the project config, runs three
  deterministic scripts (template/structural compliance, SEO strategy, AI-tell
  detection), then layers subjective judgment for items machines can't reliably
  assess (source tier, value proposition clarity, anchor relevance). Produces a
  reproducible 100-point grade and a prioritized fix list. Use when user says
  "seo check", "check seo", "validate seo", "blog seo", "seo validation",
  "on-page seo", "title tag check", "meta description check", "heading check",
  "link audit", "grade this post".
---

# Blog SEO Check — Hardened Post-Writing Validation

Runs a comprehensive post-publication SEO validation against a completed blog
post and produces a reproducible 100-point grade. Deterministic checks run as
scripts; the critic model only judges items machines can't.

## Architecture

Three scripts produce the bulk of the score; the critic adds 10 points of
subjective judgment.

```
draft.mdx
   │
   ├─► blog_validate.py  ──► template + SEO structural checks (50 pts)
   ├─► seo_check.py      ──► title/desc/links/slug strategy (30 pts)
   └─► ai_detect.py      ──► AI-tell statistical analysis (10 pts)
                              │
                              ▼
                          critic model (10 subjective pts)
                              │
                              ▼
                          100-point grade + prioritized fix list
```

See [`references/seo-rubric.md`](../references/seo-rubric.md) for point weights.

## Workflow

### Step 0 — Load project config

Identify the project the draft belongs to (look at the path: posts under
`projects/acme/` use `configs/acme.json`; under `projects/your-project/`
use `configs/your-project.json`; etc.). Default: `configs/acme.json`.

The config encodes per-project rules:
- Which frontmatter fields the platform **auto-generates** (so they should NOT
  appear in the draft — e.g. `ogImage`, `canonical`, `twitterCard` for Acme)
- Title length range and accepted power words
- Meta description CTA verbs and digit requirement
- Internal/external link minima and the self-domain pattern
- Slug hygiene rules and stop-word list
- AI-tell risk threshold and whether HIGH risk blocks publishing

### Step 1 — Run the three scripts

Run all three in a single shell pass (they're independent):

```bash
cd ${WORKSPACE_ROOT:-$HOME/.claude/workspace}/skills/blogger
python3 scripts/blog_validate.py <draft> --format json > /tmp/seo_validate.json
python3 scripts/seo_check.py     <draft> --config configs/<project>.json --format json > /tmp/seo_strategy.json
python3 scripts/ai_detect.py     <draft> --format json > /tmp/seo_ai.json
```

Quote the JSON output verbatim in the report — do not summarize the script
results from memory.

### Step 2 — Compute the deterministic score

Apply [`references/seo-rubric.md`](../references/seo-rubric.md):

1. **Template compliance (35 pts)** — start at 35, deduct per `blog_validate`
   issue: critical -5, high -3, medium -1, low -0.5 (floor at 0).
2. **SEO structure (15 pts)** — `blog_validate` S-series: S1=5, S2=3, S3=5, S4=2.
3. **Title strategy (8 pts)** — `seo_check` T-series: T1=3, T2=3, T3=2.
4. **Meta description (6 pts)** — `seo_check` M-series: M1=3, M2=3.
5. **Link audit (12 pts)** — `seo_check` L-series: L1-L6 weighted, L7-L8 small.
6. **Slug hygiene (4 pts)** — `seo_check` U-series: 1 pt each.
7. **AI-tells (10 pts)** — LOW=10, MODERATE=5, HIGH=0.

Subtotal so far: 90 points, fully deterministic.

### Step 3 — Critic judgment (10 pts)

The critic model scores the remaining 10 points on items machines can't
reliably assess:

| Check | Pts | What to look for |
|---|---|---|
| Title uniqueness | 2 | Specific to this content, not template-y |
| Description value proposition | 2 | Reader knows what they get from clicking |
| External source tier | 3 | Tier 1-3 (major outlets, primary research, official orgs) — not SEO blogs or competitors |
| Internal link target relevance | 2 | The linked posts are semantically related and exist |
| No competitor / low-value external links | 1 | Common-sense judgment |

For the source-tier check, list each external domain in the draft and judge
each individually. Do not award full points if any source is from a low-tier
SEO blog, content farm, or direct competitor.

### Step 4 — Apply override rules

- If `ai_detect.config.block_on_high == true` and risk == `HIGH`, force the
  overall verdict to **FAIL** regardless of point total.
- If any `blog_validate` issue is `critical` and `severity == 'critical'`,
  flag as **must fix before publish** in the priority list.

### Step 5 — Generate the report

Output in this format:

```
## SEO Validation Report: [Title]

**File**: [path]
**Project**: [project name from config]
**Date**: [today]
**Score**: [N]/100  →  Grade: [A/B/C/D/F]
**Verdict**: [PASS/WARN/FAIL]

### Score Breakdown

| Category | Points | Max | Source |
|---|---|---|---|
| Template compliance | X | 35 | blog_validate.py |
| SEO structure | X | 15 | blog_validate.py (S-series) |
| Title strategy | X | 8 | seo_check.py (T-series) |
| Meta description | X | 6 | seo_check.py (M-series) |
| Link audit | X | 12 | seo_check.py (L-series) |
| Slug hygiene | X | 4 | seo_check.py (U-series) |
| AI-tells | X | 10 | ai_detect.py (risk: <LOW/MOD/HIGH>) |
| Subjective | X | 10 | critic |
| **Total** | **X** | **100** | |

### Critical Issues (must fix before publish)
[list `critical` severity issues from blog_validate]

### Priority Fixes
1. [highest-impact fix — what + where]
2. [second]
3. [third]

### Subjective Notes
- Title uniqueness: [judgment + rationale]
- Value proposition: [judgment]
- External source tier: [domain-by-domain]
- Internal link relevance: [judgment]

### Raw Script Output

<details>
<summary>blog_validate.py</summary>

[paste JSON]

</details>

<details>
<summary>seo_check.py</summary>

[paste JSON]

</details>

<details>
<summary>ai_detect.py</summary>

[paste JSON]

</details>
```

## Adding a new project

1. Copy `configs/acme.json` → `configs/<new-project>.json`
2. Set `project`, `primary_domain`, `self_domain_pattern`
3. Update `platform_auto_generates` to match the new platform's frontmatter
   contract (set to `[]` if the project hand-writes OG/canonical tags)
4. Adjust title `power_words`, description `cta_verbs`, slug `stop_words` for
   the project's voice if needed
5. Done — `blog-seo-check` automatically picks up the config based on the
   draft path

## Why this is hardened over the previous version

- **No "claim without proof".** Char counts, link counts, dedup, H2 question
  ratio, and AI-tell metrics are now machine-measured. The critic cannot
  silently skip them.
- **Per-project rules.** `ogImage`/`canonical` are required for projects whose
  platform doesn't auto-generate them, and forbidden for projects whose
  platform does. The config decides — not the model's general SEO knowledge.
- **Reproducible grades.** 90 of 100 points are deterministic. Two critic
  models on the same draft will score within ±5 pts.
- **Pipeline-gateable.** The three scripts emit exit codes (0/1/2). Hook them
  into `blog_pipeline.py` to block publishing on FAIL.

## Related skills

- `blog-write` — writes new drafts; should run `seo_check.py` before handoff
- `blog-rewrite` — rewrites existing drafts; should run all three scripts
- `blog-analyze` — broader 100-point quality scoring (different rubric, content-focused)
- `blog-orchestrator` — pipeline owner; calls all of the above
