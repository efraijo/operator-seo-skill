---
name: blog-strategy-progress
description: >
  Track execution progress against an SEO strategy. Compares planned content
  briefs (from strategy-state*.json) to published blog posts. Reports: articles
  published vs. planned, keyword coverage, silo completion, publication cadence,
  and prioritized next actions. Use when user says "strategy progress", "content
  progress", "seo progress", "what should we write next", "how are we doing",
  "blog status", "content status", "strategy report", "next article".
allowed-tools:
  - read_file
  - write_file
  - grep_search
  - find_by_name
  - run_command
---

## Quick Start: Use the Script

For reliable, deterministic progress tracking, run the Python script:

```bash
python skills/blogger/scripts/strategy_progress.py <project_path>
```

Example:
```bash
python skills/blogger/scripts/strategy_progress.py /path/to/projects/acme
```

**Output:**
- JSON summary to stdout (for programmatic use)
- Markdown report saved to `research/seo/strategy-progress-YYYY-MM-DD.md`

The script handles:
- Matching published posts to planned briefs (by URL, title, keyword)
- Cannibalization detection across all posts
- Silo coverage calculation
- Prioritized next actions

---

# Blog Strategy Progress -- Execution Tracking

Tracks progress against an SEO content strategy. Compares planned articles
(from `strategy-state*.json`) to published content. Reports coverage, cadence,
gaps, and prioritized next actions.

## When to Use

- User asks: "How are we doing on the content strategy?"
- User asks: "What should we write next?"
- User asks: "Blog status" or "Content progress"
- User asks: "Are we on track?"
- Weekly/monthly strategy review

## Workflow

### Step 1: Find Strategy State

Search for the active strategy file:

```
find_by_name: projects/<project>/research/seo/strategy-state*.json
```

Read the most recent version (highest date or v2 > v1).

Extract:
- `phases.plan.content_briefs[]` — all planned articles
- `phases.plan.clusters[]` — silo definitions
- `phases.plan.publication_calendar` — cadence and timeline
- `phases.plan.cannibalization_check` — H1 uniqueness status
- `phases.implementation.sprints` — dev team status

### Step 2: Find Published Content

Scan for published blog content:

```
find_by_name: <blog_directory>/*.md, *.mdx
```

Common blog locations:
- `content/blog/`
- `src/content/blog/`
- `posts/`
- `_posts/`
- Check project's README or file index for actual location

For each published post, extract from frontmatter:
- `title` or H1
- `slug` or filename → URL
- `date` or `publishedAt`
- `lastUpdated`
- Primary keyword (from title or frontmatter)

### Step 3: Match Published to Planned

For each planned content brief, determine status:

| Status | Definition |
|--------|------------|
| **Published** | Matching post found (by URL, title, or keyword) |
| **In Progress** | Draft exists in `drafts/` folder |
| **Not Started** | No matching content found |

Matching logic:
1. **URL match** — published URL matches `url_slug` from brief
2. **Title match** — published title is 80%+ similar to brief `h1`
3. **Keyword match** — published post targets the same `target_keyword`

### Step 4: Calculate Progress Metrics

```
## Strategy Execution Progress

**Strategy**: [strategy file name]
**Planned Articles**: [N]
**Published**: [N] ([X]%)
**In Progress**: [N]
**Not Started**: [N]
**Target Completion**: [date from publication_calendar]

### Publication Cadence
| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Articles/week | [N] | [N] | On Track / Behind / Ahead |
| Weeks elapsed | [N] | [N] | — |
| Expected published | [N] | [N] | [+N / -N] |
```

### Step 5: Silo Coverage Report

Track progress by content silo:

```
### Silo Coverage
| Silo | Pillar | Planned | Published | Coverage |
|------|--------|---------|-----------|----------|
| Creator Analytics | Published | 13 | 4 | 31% |
| AI & Agentic | Draft | 14 | 0 | 0% |
| Network Intelligence | Not started | 15 | 0 | 0% |
| Industry Trends | Published | 13 | 1 | 8% |
| Platform | Not started | 17 | 0 | 0% |
| Alternatives | Not started | 11 | 0 | 0% |

**Priority**: Focus on silos with published pillars but low spoke coverage.
Complete existing clusters before starting new ones.
```

### Step 6: Keyword Coverage Report

Track which planned keywords have been addressed:

```
### Keyword Coverage
| Keyword | Volume | Planned Article | Status | Published URL |
|---------|--------|-----------------|--------|---------------|
| engagement rate calculator | 4,100 | [H1] | Published | /blog/... |
| fake followers checker | 5,700 | [H1] | Not started | — |
| influencer marketing trends | 1,900 | [H1] | In progress | — |

**Uncovered high-volume keywords**: [N] keywords totaling [X]/mo search volume
```

### Step 7: Cannibalization Check

Cross-reference published content against planned H1s:

```
### Cannibalization Status
| Check | Status |
|-------|--------|
| All published H1s unique | ✅ PASS |
| No overlap with planned H1s | ✅ PASS |
| No keyword conflicts | ⚠️ WARN: "fake follower" appears in 2 posts |

**Conflicts Found**:
- [post-a.md] and [post-b.md] both target "fake follower"
  → Recommendation: Differentiate intent or merge
```

### Step 8: Next Actions (Prioritized)

Generate a prioritized list of next articles to write:

```
### Next Actions (Priority Order)

**Prioritization Logic**:
1. High-volume keywords not yet covered
2. Silos with published pillar but few spokes
3. Articles from the publication calendar by week
4. Sprint deliverable requests from dev team

| Priority | Article | Silo | Keyword | Volume | Why |
|----------|---------|------|---------|--------|-----|
| 1 | [H1] | Analytics | [kw] | 29,000 | Highest volume uncovered |
| 2 | [H1] | Analytics | [kw] | 5,700 | Same silo, pillar published |
| 3 | [H1] | AI | [kw] | 340 | Dev team needs Sprint 3 copy |
| 4 | [H1] | Platform | [kw] | 1,000 | Next in calendar Week 5 |

**To write the top priority article**:
`/blog write [topic] --project [project]`
```

### Step 9: Dev Team Alignment

If `phases.implementation` exists, show what the dev team needs:

```
### Dev Team Requests

**Sprint 3 (Free Tools)** — Status: designed, pending content
Content team requirements:
- [ ] Tool page copy (H1, H2s, descriptions) for 3 tools
- [ ] Email template copy for results emails
- [ ] Meta descriptions for each tool page

**Sprint 4 (Comparison Pages)** — Status: planned
Content team requirements:
- [ ] Feature comparison matrices for 5 competitors
- [ ] "Why teams switch" copy per competitor
```

### Step 10: Save Report

Save the progress report:

```
# Save to project
write_file: projects/<project>/research/seo/strategy-progress-[date].md
```

Output locations:
- Progress report: `research/seo/strategy-progress-YYYY-MM-DD.md`
- Also update PROJECT.md file index if new report created

### Summary Output

```
## Strategy Execution Summary

**Progress**: [N]/[Total] articles ([X]%)
**Cadence**: [On track / Behind by N / Ahead by N]
**Top Silo**: [Silo] at [X]% coverage
**Blocking**: [N] dev team requests pending content

**Next 3 Articles**:
1. [H1] — [keyword] ([volume]/mo)
2. [H1] — [keyword] ([volume]/mo)
3. [H1] — [keyword] ([volume]/mo)

Run `/blog write [topic]` to start the next article.
Run `/blog strategy-progress` again next week to track changes.
```

---

## Integration with Orchestrator

When the user runs `/blog write <topic>`, the orchestrator's Phase 0 should:

1. Run strategy-progress check to confirm the topic is in the plan
2. If topic is NOT in the plan, warn: "This topic isn't in the strategy. Write anyway?"
3. If topic IS in the plan, extract the content brief and inject into CONTEXT

This prevents writing off-strategy content that could cause cannibalization.

---

## Automation Hooks

### Weekly Progress Check

Recommend running strategy-progress every Monday:
- Compare week-over-week progress
- Identify if cadence is slipping
- Surface dev team blockers

### Pre-Write Validation

Before any `/blog write`, validate:
1. Topic exists in strategy content_briefs[]
2. Topic's H1 doesn't conflict with existing published content
3. Topic's silo has capacity (not oversaturated)

### Post-Publish Update

After publishing, update strategy state:
- Mark article as published in local tracking
- Update silo coverage percentages
- Recalculate next priorities
