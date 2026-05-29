---
description: Phase 2B targeted remediation — executes specific scripts from Gate A review, re-aggregates, loops back to Gate A. Max 2 iterations.
---

# Phase 2B: Targeted Remediation

Simple executor phase. Reads the Gate A critic's review file, runs the exact scripts listed, re-aggregates, and signals Gate A for re-evaluation.

## Trigger

Invoked automatically when Gate A returns FAIL verdict. Never invoked directly by user.

## Inputs

| Input | Source | Required |
|-------|--------|----------|
| Gate A review file | `projects/{project}/research/seo/data-review-gate-a-{date}.md` | Yes |
| SEO directory | `projects/{project}/research/seo/` | Yes |
| Iteration number | `strategy-state.json` → `phases.remediation_2b.iteration` (default: 1) | Yes |

## Steps

### 1. Read Gate A Review

Read `data-review-gate-a-{date}.md` and extract the **"Phase 2B Script List"** section.

This section contains copy-paste-ready bash commands. The critic has already decided:
- Which scripts to run
- Which seeds to use
- Which competitors to target
- Which keywords to manually add

**Do NOT improvise.** Run exactly what the critic specified.

### 2. Execute Scripts

Run each command from the script list sequentially. Each Apify script saves output to `raw/` with timestamps.

**Error handling:**
- If a script fails (exit code ≠ 0), log the error and continue to the next script
- If >50% of scripts fail, STOP and report — likely an Apify token or connectivity issue
- Save all new raw files to the existing `raw/` directory

### 3. Manual Keyword Additions

If the critic listed keywords to "manually add" (e.g., competitor alternatives):
1. Read the existing `keyword-arsenal-{date}.json`
2. Add each keyword with: `{"keyword": "...", "volume": 0, "kd": "Unknown", "source": "manual_2b"}`
3. Save back to the same file

### 4. Re-Aggregate

```bash
python3 skills/scripts/seo-aggregate.py projects/{project}/research/seo
```

This overwrites `seo-aggregate-{date}.json` and `seo-aggregate-{date}.md` with the enriched data.

### 5. Update State File

```json
{
  "phases": {
    "remediation_2b": {
      "status": "complete",
      "completed_at": "{ISO datetime}",
      "iteration": 1,
      "scripts_run": ["bash skills/scripts/run-apify-ahrefs.sh upfluence.com keyword_ideas us 'pay per use influencer marketing'", "..."],
      "raw_files_added": ["raw/ahrefs-upfluence.com-ideas-pay-per-use-{ts}.json", "..."],
      "keywords_added_manually": ["upfluence alternative", "modash alternative", "..."],
      "gate_a_review_file": "projects/{project}/research/seo/data-review-gate-a-{date}.md"
    },
    "aggregate": {
      "status": "complete",
      "completed_at": "{ISO datetime — updated}",
      "metrics": { "...updated metrics from re-aggregation..." }
    }
  }
}
```

### 6. Signal Gate A Re-evaluation

```
★ Phase 2B iteration {n} complete: ran {n} scripts, added {n} raw files, {n} manual keywords. Re-aggregated: {total_keywords} keywords across {themes} themes. Differentiator coverage: {pct}%. Requesting Gate A re-evaluation...
```

## Iteration Rules

- **Max 2 iterations** (Gate A → 2B → Gate A → 2B → Gate A → forced pass with caveats)
- Each iteration should address ALL FAIL items from the latest Gate A review
- If still failing after iteration 2, proceed to Phase 4 with caveats:
  ```json
  { "data_quality_caveats": ["A17: differentiator coverage at X% (target 10%)", "..."] }
  ```
- The critic should NOT repeat the same FAIL items — if a remediation didn't help, the critic should suggest a DIFFERENT approach (e.g., "the seed didn't produce results, try a broader seed" or "fix the theme patterns in seo-aggregate.py")

## What Phase 2B Does NOT Do

- Does NOT re-run Phase 1 (Lighthouse, authority, baseline)
- Does NOT re-run Phase 2 from scratch (all competitor keywords)
- Does NOT make strategic decisions — the critic already decided what's needed
- Does NOT modify `seo-aggregate.py` — if theme patterns need fixing, that's a separate code change the critic should flag explicitly
