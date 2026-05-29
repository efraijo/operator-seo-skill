# Blog SEO Scoring Rubric — 100 Points

A reproducible scoring rubric for `blog-seo-check`. Three deterministic scripts
contribute the bulk of the score; the critic model adds ~20 points of subjective
judgment on items machines can't reliably assess.

## Score sources

| Source | Script | Max points | What it measures |
|---|---|---|---|
| Template compliance | `blog_validate.py` | 35 | Frontmatter (F), body structure (B), components (C), images (I), tables (T) |
| SEO structure | `blog_validate.py` (S-series) | 15 | H2 question ratio, hierarchy, word count, conclusion heading |
| Title strategy | `seo_check.py` (T-series) | 8 | Length, power word, keyword position |
| Meta description strategy | `seo_check.py` (M-series) | 6 | Statistic present, CTA verb |
| Link audit | `seo_check.py` (L-series) | 12 | Internal/external counts, dedup, anchors, distribution |
| Slug hygiene | `seo_check.py` (U-series) | 4 | Length, allowed chars, no dates, stop-word density |
| AI-tells | `ai_detect.py` | 10 | LOW=10, MODERATE=5, HIGH=0 |
| **Subjective (critic)** | model judgment | 10 | Title uniqueness, value-prop clarity, source tier, internal-link relevance |
| **TOTAL** | | **100** | |

## Per-check weighting

### Template compliance (35 pts) — `blog_validate.py`

Severity → points deducted from category max:
- `critical` = -5 each
- `high` = -3 each
- `medium` = -1 each
- `low` = -0.5 each

Floor at 0 for the category. Maximum 35.

### SEO structure (15 pts) — `blog_validate.py` S-series

| Check | Points |
|---|---|
| S1 H2 question ratio (60-70%) | 5 |
| S2 No hierarchy skips | 3 |
| S3 Word count 1500-3000 | 5 |
| S4 Conclusion H2 present | 2 |

### Title strategy (8 pts) — `seo_check.py` T-series

| Check | Points |
|---|---|
| T1 Length 40-60 chars | 3 |
| T2 Contains power word | 3 |
| T3 Keyword in first half | 2 |

### Meta description (6 pts) — `seo_check.py` M-series

| Check | Points |
|---|---|
| M1 Contains digit / statistic | 3 |
| M2 Contains CTA verb | 3 |

(Length is scored under template compliance F7.)

### Link audit (12 pts) — `seo_check.py` L-series

| Check | Points |
|---|---|
| L1 Internal count 3-10 | 2 |
| L2 External count >= 3 | 2 |
| L3 No internal URL duplicates | 2 |
| L4 No external URL duplicates | 2 |
| L5 Anchor text descriptive | 2 |
| L6 No self-links | 1 |
| L7 Internal link section coverage >= 50% | 0.5 |
| L8 External link section coverage >= 50% | 0.5 |

### Slug hygiene (4 pts) — `seo_check.py` U-series

| Check | Points |
|---|---|
| U1 Length <= 75 | 1 |
| U2 Allowed chars only | 1 |
| U3 No date segments | 1 |
| U4 Stop-word density <= 1 | 1 |

### AI-tells (10 pts) — `ai_detect.py`

| Risk | Points |
|---|---|
| LOW (5-6 metrics pass) | 10 |
| MODERATE (3-4 pass) | 5 |
| HIGH (0-2 pass) | 0 |

If `ai_detect.config.block_on_high = true` and risk == HIGH, the overall
verdict is **FAIL** regardless of total score.

### Subjective (10 pts) — critic judgment

The critic model awards points after reviewing:

| Check | Points | Notes |
|---|---|---|
| Title uniqueness (specific, not generic) | 2 | Reject template-y titles |
| Description value proposition is clear | 2 | The reader knows what they get |
| External sources are tier 1-3 | 3 | Major outlets, primary research, official orgs |
| Internal links target related, non-orphan posts | 2 | Skim the linked targets if they exist |
| No competitor or low-value external links | 1 | Common-sense judgment |

## Final verdict bands

| Score | Verdict |
|---|---|
| 90-100 | **A** — Ship it |
| 80-89 | **B** — Minor polish |
| 70-79 | **C** — Needs work before publish |
| 60-69 | **D** — Significant rework |
| < 60 | **F** — Do not ship |

A `block_on_high` AI risk overrides any letter grade and forces **FAIL**.

## Why this rubric is reproducible

- **35 + 15 + 8 + 6 + 12 + 4 + 10 = 90 points are deterministic** (script output).
- Only **10 points are subjective**, and they're scoped to checks where machines
  reliably fail (e.g., a script can't tell if Forbes is "tier 1").
- Two different critic models running the same skill on the same draft should
  produce scores within **±5 points** — driven only by the subjective layer.
