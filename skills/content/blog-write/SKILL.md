---
name: blog-write
description: >
  Write new blog articles from scratch optimized for Google rankings and AI
  citations. Generates full articles with template selection, answer-first
  formatting, TL;DR box, information gain markers, citation capsules, sourced
  statistics, Pixabay/Unsplash images, markdown data tables, FAQ schema via
  FAQPage/FAQItem components, internal linking zones, and proper heading hierarchy.
  Output conforms to Delivery Template v2.1 (see references/delivery-template-v2.1.md).
  Supports MDX, markdown, and HTML output.
  Use when user says "write blog", "new blog post", "create article",
  "write about", "draft blog", "generate blog post".
allowed-tools:
  - read_file
  - write_file
  - edit_file
  - run_command
  - grep_search
  - find_by_name
  - web_fetch
  - web_search
  - sessions_spawn
---

# Blog Writer -- New Article Generation

## ⛔ PRE-FLIGHT CHECK (MANDATORY — Run Before Writing)

Before writing ANY content, verify these files exist. **ABORT if missing.**

1. **Research packet** — `projects/{project}/content/blog/research/research-packet-*.md`
   - Must contain: 8+ statistics with source URLs, cover image URL, chart data
   - If missing: STOP. Reply "ABORT: No research packet found. Orchestrator must
     spawn blog-researcher first." Do NOT fabricate statistics.
2. **Validate source URLs in packet** — Scan the `## Source Inventory` section:
   - Every source entry MUST have a clickable `[URL](https://...)` — not "NO URL"
   - If ANY source lacks a URL: STOP. Reply "ABORT: Research packet contains sources
     without URLs. Researcher must fix before writing can begin."
   - Do NOT proceed with sources that have no URL. Do NOT fabricate, guess, or
     invent URLs for sources. This is the #1 cause of misattributed citations.
3. **plan.md** — The orchestrator's plan file should exist in the project directory
   - If missing: WARN but proceed (single-step invocations are allowed)

**Why this matters:** Writing without a research packet produces fabricated statistics,
missing source attribution, and content that fails quality gates (score < 60).
Writing with a packet that lacks URLs causes the writer to fabricate plausible-looking
URLs that misattribute sources (e.g., "InfluenceFlow" gets a martech.org URL).
The previous batch of 4 blog posts was deleted for exactly this failure.

---

Writes complete blog articles from a topic, brief, or outline. Every article
follows the 6 pillars of dual optimization (Google rankings + AI citations).

**Key references:**
- `skills/blogger/references/delivery-template-v2.1.md` — **⛔ CANONICAL delivery format** — all output MUST conform to this template
- `skills/blogger/references/content-rules.md` — **Citation & source validation gates**, claim types, data table rules, tier enforcement
- `skills/blogger/references/product-context.md` — **Product facts reference** — verified features, pricing, competitor comparisons from archetypes.json
- `skills/blogger/references/content-templates.md` — Template selection guide and usage
- `skills/blogger/references/quality-scoring.md` — 5-category scoring (Content 30, SEO 25, E-E-A-T 15, Technical 15, AI Citation 15)
- `skills/blogger/references/eeat-signals.md` — **Author validation gate**, E-E-A-T markers, AI disclosure
- `skills/blogger/references/internal-linking.md` — Linking strategy and anchor text rules
- `skills/blogger/references/visual-media.md` — **Image completeness gate**, sourcing rules

## ⛔ STRATEGY STATE OVERRIDE (READ BEFORE WRITING ANYTHING)

If the orchestrator's task includes a **CONTEXT block** with strategy data, those values are
**mandatory overrides** — do NOT invent your own. Copy them exactly into frontmatter:

| CONTEXT Field | Maps To | Rule |
|---------------|---------|------|
| `H1` | `title` | Use the exact H1 from the strategy content brief |
| `URL` / `url_slug` | `slug` | Extract the **last segment** only (e.g., `/blog/ai-workflows/tiktok-influencer-marketing` → `tiktok-influencer-marketing`) |
| `Silo` | `silo` | Map the cluster theme to a valid silo ID (see mapping below) |
| `Target keyword` | Primary keyword in title, H2s, first 100 words | |
| `Word count target` | Target length | |
| `Pillar page` | Must link back to this URL in the article | |
| `Sibling articles` | Internal linking targets | |

**Silo mapping** (cluster theme → frontmatter `silo` value):

| Strategy Cluster Theme | `silo` Value |
|----------------------|-------------|
| Creator Analytics & Intelligence | `creator-analytics` |
| AI & Agentic Marketing | `ai-workflows` |
| Network Intelligence & Competitive Analysis | `network-intelligence` |
| Industry Trends & Education | `industry` |
| Influencer Marketing Platform | `ai-workflows` (no dedicated silo — routes to ai-workflows) |
| Competitor Alternatives | N/A (compare pages, not blog silo) |

**If no CONTEXT block exists** (standalone invocation), look for the strategy state yourself:
```
find_by_name: projects/{project}/research/seo/strategy-state*.json
```
Search `content_briefs[]` for a matching `target_keyword` or `h1`. If found, use those values.
If not found, proceed with user-provided topic and infer silo from the 4 valid values above.

---

## Workflow

### Phase 1: Topic Understanding

1. **Clarify the topic** — If the user provides just a topic, ask:
   - Target audience (who is this for?)
   - Primary keyword / search intent
   - Desired word count (default: 2,000-2,500 words)
   - Platform/format (MDX, markdown, HTML — auto-detect if in a project)
2. **If a brief exists** — Load it and skip to Phase 1.1

### Phase 1.1: Product Context (REQUIRED for project blog posts)

Before researching or writing, load verified product data so you don't hallucinate features or invent numbers.

1. **Read `projects/{project}/sales/strategy/archetypes.json`** → `product_facts` section
   - Extract: key differentiators, pricing, competitor comparisons relevant to this article's topic
   - These are codebase-validated — treat as ground truth
   - If the file doesn't exist, skip to step 2

2. **Read `projects/{project}/README.md`** → positioning, messaging, target audience

3. **Extract topic-relevant facts** — Don't dump everything. Pick the 2-3 differentiators and 1-2 competitor comparisons that naturally fit the article's angle.

4. **Hold for Phase 5** — These facts feed into Content Writing. When mentioning the product, use exact numbers from product_facts (e.g., "70 MCP tools" not "dozens of tools").

See `skills/blogger/references/product-context.md` for full rules and quick reference table.

### Phase 1.5: Template Selection

Select the appropriate content template from the 12 templates in `skills/blogger/templates/`.

1. **Auto-detect content type** from the topic and search intent:
   | Signal | Template |
   |--------|----------|
   | "How to...", process, steps | `how-to-guide` |
   | "Best X", "Top N", list format | `listicle` |
   | Client result, before/after, metrics | `case-study` |
   | "X vs Y", comparison, alternatives | `comparison` |
   | Broad topic, comprehensive guide | `pillar-page` |
   | "Is X worth it", product evaluation | `product-review` |
   | Opinion, prediction, industry take | `thought-leadership` |
   | Expert quotes, multi-source collection | `roundup` |
   | Code walkthrough, tool demo, technical | `tutorial` |
   | Breaking news, algorithm update, event | `news-analysis` |
   | Survey results, experiment, original data | `data-research` |
   | Q&A, knowledge base, "What is X" | `faq-knowledge` |

2. **Load the matching template** — Read from `skills/blogger/templates/<type>.md`
3. **Adapt the outline** — Use the template's section structure, heading patterns,
   and word count guidance to shape Phase 3's outline
4. **Fallback** — If no template clearly fits, use the generic outline structure
   in Phase 3 below. Inform the user which template was selected (or that none matched).

See `skills/blogger/references/content-templates.md` for detailed selection criteria and intent mapping.

### Phase 2: Research

Spawn a `blog-researcher` agent (or do inline research with WebSearch):

1. **Find 8-12 current statistics** (2025-2026 data preferred)
   - Search: `[topic] study 2025 2026 data statistics`
   - Prioritize tier 1-3 sources (see `skills/blogger/references/quality-scoring.md`)
   - Record: statistic, source name, URL, date, methodology
2. **Describe a cover image concept** (for asset agents to generate):
   - Write a detailed visual description (scene, style, key data points)
   - Write descriptive alt text (10-125 chars, includes topic keywords)
   - Do NOT search Pixabay/Unsplash/Pexels — asset agents handle final images
   - Use `PLACEHOLDER:description of image concept` in the draft frontmatter
3. **Describe 3-5 inline image concepts** (for asset agents to generate):
   - For each: detailed visual description + alt text
   - Use `![alt text](PLACEHOLDER:description of image concept)` in the draft body
4. **Plan 2-4 data visualizations** from researched statistics
   - Select diverse chart types (see `skills/blogger/references/visual-media.md`)
   - Map data points to chart formats
5. **Produce a source inventory** — The research output MUST include a structured inventory:
   ```
   ## Source Inventory
   1. [Source Name] (Year) — [key data point] — Tier [1/2/3] — [URL]
   2. [Source Name] (Year) — [key data point] — Tier [1/2/3] — [URL]
   ...
   GAPS: [claims that have no source → find or remove]
   ```
   The writer uses this inventory to meet the 60% sourced-claims ratio (see `content-rules.md`).

### Phase 3: Outline Generation

Create a structured outline before writing. If a template was loaded in Phase 1.5,
adapt this skeleton to match the template's section structure:

```
# [Title as Question — Include Primary Keyword]

## Introduction (100-150 words)
- Hook with surprising statistic
- Problem/opportunity statement
- What the reader will learn

> **TL;DR:** [40-60 word standalone summary — placeholder]

## H2: [Question Format] (300-400 words)
- Answer-first paragraph (40-60 words with stat + source)
- Supporting evidence
- [Image placement]
- Practical advice
- [CITATION CAPSULE placeholder]
- [INTERNAL-LINK: anchor text → target description]

## H2: [Question Format] (300-400 words)
- Answer-first paragraph
- [Chart: type + data description]
- Analysis and implications
- [CITATION CAPSULE placeholder]
- [INTERNAL-LINK: anchor text → target description]

## H2: [Statement for Variety] (300-400 words)
- Answer-first paragraph
- Real-world example or case study
- [Image placement]
- [CITATION CAPSULE placeholder]

## H2: [Question Format] (300-400 words)
- Answer-first paragraph
- [Chart: type + data description]
- Step-by-step guidance
- [CITATION CAPSULE placeholder]
- [INTERNAL-LINK: anchor text → target description]

## H2: [Question Format] (200-300 words)
- Answer-first paragraph
- Forward-looking analysis

## FAQ Section (3-5 questions, 40-60 words each answer)
- [INTERNAL-LINK: anchor text → detailed content]

## Conclusion (100-150 words)
- Key takeaways (bulleted)
- Call to action
- [INTERNAL-LINK: anchor text → next logical content]
```

Present the outline to the user for approval before writing.

> **Note**: Outline placeholders like `[Image placement]`, `[CITATION CAPSULE]`, and `[Chart: ...]` are planning markers. During Phase 5 (Content Writing), ALL of these must be resolved to real content — real images from Pixabay/Unsplash/Pexels, real citation capsules with data, and real SVG charts from `blog-chart`. The `[INTERNAL-LINK: ...]` markers are the only placeholders that may remain in the final draft (resolved by the user/orchestrator).

### Phase 4: Chart Generation (Built-In)

When the researcher identifies chart-worthy data (3+ comparable metrics, trend data,
before/after comparisons):

1. Select chart type using the diversity rule (no repeated types per post)
2. Invoke `blog-chart` sub-skill with: chart type, title, data values, source, platform format
3. Embed the returned SVG directly in the post within a `<figure>` wrapper
4. Target 2-4 charts per 2,000-word post
5. Distribute charts evenly — never cluster them

See `skills/blogger/references/visual-media.md` for chart type selection and styling rules.

### Phase 5: Content Writing

Write the full article following these rules:

#### ⛔ 5.0 Promotion Guardrail (READ BEFORE WRITING)

Blog posts are **editorial content**, not sales pages. Product knowledge from Phase 1.1 makes claims
*accurate* — it does not justify turning the article into a product demo.

**Hard limits:**
- **Max 2-3 brand name mentions** in the entire article body (editorial/thought leadership)
- **Max 4-5 brand mentions** for comparison articles (brand is one of several compared)
- **Never use "[Company] Internal Data" as a citation** — frame as firsthand experience instead
- **Never dedicate an entire H2 section to product features** — weave into editorial analysis
- **Never put pricing in the TL;DR** — keep it as an editorial summary
- **Never stack multiple brand mentions in one paragraph**

**How to use product facts editorially:**
- "When we tested graph-based discovery across 200 campaigns..." (firsthand experience)
- "Platforms offering 70+ MCP tools now operate where marketers work — Slack, IDE, email" (category observation)
- NOT: "Acme provides 70 MCP tools, 5 AI agents, Sora 2, LTX 4K..." (product dump)

See `skills/blogger/references/product-context.md` for full anti-promotion rules and examples.
Violating these limits will cap the quality score at 69 (auto-FAIL on critic review).

#### 5a. Author Validation (MANDATORY — Before Frontmatter)

Run the Author Validation Gate from `eeat-signals.md` BEFORE writing frontmatter:

1. Author must be a real person (first + last name, 2+ words)
2. Must NOT be an AI agent name, handle, or pseudonym (e.g., "MaxE" is INVALID)
3. Must be verifiable (LinkedIn, company page, or professional profile)
4. `/author/{slug}` page must exist or be scheduled for creation
5. Author photo must be real (not placeholder)
6. **Use author ID (slug), NOT display name** — e.g., `elioth-fraijo`, not `"Elioth Fraijo"`

**Valid author IDs** (from production `authors.json`):
- `elioth-fraijo` — Elioth S. Fraijo (default for all blog content)
- `moiz-punjwani` — Moiz Punjwani
- `acme-team` — Acme Team (use only when no named author applies)

**⛔ DEPRECATED author IDs — do NOT use:**
- `max-eisenhardt`, `alex-rivera`, `jordan-chen` — these were SEO spec personas that were never deployed to production. Using them will fail the author validation gate.

**If no valid author is available**, use: `author: acme-team` with AI-assisted disclosure (see `eeat-signals.md`).

#### 5b. Frontmatter (v2.1 Spec)

**⛔ DO NOT include these fields (auto-generated by the platform):**
- `ogImage`, `twitterCard`, `canonicalUrl`, `category`
- `authorRole`, `authorBio`, `authorImage`
- `ai_assisted`

```yaml
---
title: "Question-format title with primary keyword"
slug: your-article-slug
description: "150-160 character meta description. Primary keyword near the start."
date: "YYYY-MM-DD"
author: elioth-fraijo
silo: ai-workflows
coverImage: "PLACEHOLDER: Descriptive scene for asset agents — colors, mood, key visual elements"
coverImageAlt: "Descriptive alt text for the cover image — include topic keywords naturally"
tags:
  - Primary Tag
  - Secondary Tag
  - Tertiary Tag
lastUpdated: "YYYY-MM-DD"
---
```

**⛔ DO NOT include `audioUrl` or `audioDuration` in drafts.** These are added by the dev team after approval, when they compose and optimize the final audio and image assets.

**coverImageAlt** (REQUIRED): Write a descriptive sentence for SEO and accessibility.

**coverImage during drafting**: Use `PLACEHOLDER: [description]` format with a detailed visual description (scene, mood, colors, key elements). Image and audio assets are generated after blog approval — the dev team composes, optimizes, and uploads them to Supabase Storage. Do NOT reference `visuals/` paths or Supabase URLs in drafts.

**⛔ DO NOT include in drafts** (added by dev team post-approval):
- `audioUrl`, `audioDuration` — audio is generated and uploaded after approval
- Final Supabase image URLs — dev team replaces PLACEHOLDERs

**Slug format**: Use plain `kebab-case` matching the `.mdx` filename (e.g., `tiktok-influencer-marketing`). Do NOT use full path slugs like `/blog/silo/slug` — routing is handled by the silo field.

**Silo values** (pick one):
- `creator-analytics` — engagement rates, metrics, calculators, benchmarks
- `ai-workflows` — AI agents, chat tools, MCP, automation
- `network-intelligence` — social mentions, leads, community mapping
- `industry` — market trends, predictions, thought leadership

**Author** must be a valid production ID (see step 5a). Default: `elioth-fraijo`.

#### 5c. TL;DR Box

**⛔ Use blockquote format ONLY.** Do NOT use a `<TLDR>` component — it is not in the
allowed components list. Both deployed production files use the blockquote pattern.

Immediately after the introduction (before the first H2 body section), add a TL;DR box:

```markdown
> **TL;DR:** [40-60 word standalone summary that makes sense without reading the
> full article. Contains the key finding or recommendation plus 1 statistic with
> source attribution. Reader should get the core value from this alone.]
```

Requirements:
- 40-60 words, no more
- Must be self-contained — understandable without reading the article
- Include 1 specific statistic with source name
- State the key finding, recommendation, or answer
- Place as a blockquote directly after the introduction paragraph

#### 5d. Answer-First Formatting (Critical)
Every H2 section MUST open with a 40-60 word paragraph containing:
- At least one specific statistic with source attribution
- A direct answer to the heading's implicit question

Pattern:
```markdown
## How Does X Impact Y in 2026?

[Stat from source] ([Source Name](url), year). [Direct answer to the heading
question in 1-2 more sentences, explaining the implication and what this means
for the reader.]
```

#### 5e. Information Gain Markers

Distribute at least 2-3 information gain markers throughout the article. These
signal to search engines and AI systems that the content contains original value
not available elsewhere.

Tag each with a comment or visible marker **during drafting**:

- `[ORIGINAL DATA]` — Proprietary surveys, experiments, A/B test results, case
  study metrics the author collected first-hand
- `[PERSONAL EXPERIENCE]` — First-hand observations, lessons learned from direct
  involvement, "when we tried X, Y happened" narratives
- `[UNIQUE INSIGHT]` — Analysis others haven't made, contrarian perspectives
  backed by data, novel connections between existing research

Placement:
- Weave into the body text naturally
- Use as inline markers during the writing phase for tracking
- Minimum 2 per post, target 3 for comprehensive articles

**⛔ IMPORTANT (v2.1):** All editorial markers (`[ORIGINAL DATA]`, `[PERSONAL EXPERIENCE]`,
`[UNIQUE INSIGHT]`, `[INTERNAL-LINK: ...]`) MUST be **stripped from the final delivery**.
They are planning aids only — the final .mdx file must not contain them.
Do NOT use HTML comments `<!-- -->` either (breaks MDX). Use `{/* */}` if needed during drafting.

These markers map directly to the "Originality/unique value markers" criterion
in the Content Quality scoring category (see `skills/blogger/references/quality-scoring.md`).

#### 5f. Citation Capsules

For each major H2 section, generate a citation capsule using the `<CitationCapsule>` component.

Requirements per capsule:
- 40-60 words, self-contained (makes sense in isolation)
- Contains: one specific claim + one data point + source attribution
- Written in a declarative, quotable style
- **⛔ PLAIN TEXT ONLY inside `<CitationCapsule>`** — no markdown, no links, no bold

Example:
```mdx
<CitationCapsule>
  According to a 2026 Gartner study, 58% of enterprise buyers now consult AI
  assistants before contacting a vendor (Gartner, 2026). This shift means B2B
  content must answer specific questions concisely enough for AI systems to
  extract and cite in their responses.
</CitationCapsule>
```

**Note:** Source attribution inside `<CitationCapsule>` uses plain text format:
`(Source Name, Year)` — NOT markdown links like `[Source](url)`.
The full linked citation goes in the body text surrounding the capsule.

Capsules map to the "AI Citation Readiness" scoring category (15 points) in
`skills/blogger/references/quality-scoring.md`.

#### 5g. Internal Linking

**⛔ Only link to articles listed in the PUBLISHED ARTICLES section of your CONTEXT block.**
Do NOT invent internal link paths. Do NOT guess at slug formats. If an article isn't in the
published registry, it doesn't exist — do not link to it.

**Requirements:**
- 5-10 internal links per 2,000-word post
- Link to the **pillar page** (from CONTEXT → Pillar page) at least once
- Link across **2+ silos** (not just the same silo as the current article)
- Use descriptive anchor text (never "click here" or "read more")
- Weave links naturally into prose — no standalone link lines

**Zone placement:**
- **Introduction** — Link to pillar page or related published article
- **Each H2 section** — Link to a published article in a different silo where relevant
- **Conclusion** — Link to pillar page + /about and /contact trust pages

**URL format:** Use the slug directly: `/blog/<slug>` (e.g., `/blog/engagement-rate-calculator`).
For articles with silo paths in strategy-state `url_slug`, use the full path
(e.g., `/blog/creator-analytics/tools/engagement-rate-calculator/`).

**If the CONTEXT block has no PUBLISHED ARTICLES section**, read
`content/blog/published/` directory and extract `slug:` from frontmatter of each `.mdx` file.

#### 5h. Paragraph Rules
- Every paragraph: 40-80 words (never exceed 150)
- Every sentence: max 15-20 words
- Start each paragraph with the most important information
- Target Flesch Reading Ease: 60-70

#### 5i. Heading Rules
- **⛔ NO H1 heading in the article body** — title comes from frontmatter. This is a v2.1 hard rule.
- H2s for main sections (**60-70% MUST be question format** — e.g., "What Is X?" not "Understanding X")
- H3s for subsections only — never skip levels
- Include primary keyword naturally in 2-3 headings

#### 5j. Image Embedding (Asset Pipeline)

**⛔ Blog images are generated separately by asset agents and uploaded to Supabase Storage.**
The writer's job is to provide **descriptive placeholders** that tell the asset agents what to create.

During drafting, use this placeholder format:
```markdown
![Descriptive alt text — topic keywords naturally](PLACEHOLDER: Detailed visual description — scene, mood, colors, key elements for the designer to create)
```

Production images (after asset agents process them):
```markdown
![Descriptive alt text — topic keywords naturally](https://abzkebevxtauyijetrif.supabase.co/storage/v1/object/public/public-assets/blog-images/slug-inline-1.webp)
```

- Place 1-2 images per article, distributed evenly (not clustered)
- Alt text should be a full descriptive sentence with topic keywords
- The PLACEHOLDER description should be specific enough for a designer: colors, mood, composition, and key visual elements
- Space evenly throughout the post — one after the first or second H2, another midway

#### 5k. Data Tables (v2.1 — replaces SVG charts)

**⛔ DO NOT use inline SVG elements.** Use markdown tables for all data comparisons.
The platform renders tables with proper styling automatically.

```markdown
| Metric | Legacy Approach | Acme |
|--------|----------------|--------|
| Time per task | 20-40 hours | 4-8 hours |
| Productivity loss | 9% annually | Less than 1% |
| Decision speed | Baseline | +37% faster |

*Source: InfluenceFlow 2026, Harvard Business Review 2025*
```

Table rules:
- Must have a blank line before and after the table
- Header row + separator row + data rows
- Keep tables to 3-5 rows for readability
- 1-3 tables per post for data comparisons
- **⛔ EVERY table MUST have a `*Source: ...*` caption immediately below it** (italic markdown). If rows come from different sources, either add a "Source" column or list all sources in the caption. Both deployed production files follow this pattern. Tables without source captions trigger a score dock.

#### 5l. Citation Format
Inline attribution (always):
```markdown
Organic CTR declined 61% with AI Overviews ([Seer Interactive](https://www.seerinteractive.com/), 2025).
```

#### 5m. FAQ Section (v2.1 — FAQPage + FAQItem components)

Add 3-6 FAQ items with 40-60 word answers.

**⛔ Use `<FAQPage>` + `<FAQItem>` components ONLY.** Do NOT use `<FAQSchema>`,
do NOT use `### H3` headings for FAQ items. The platform auto-generates
FAQPage JSON-LD schema from these components.

**⛔ PLAIN TEXT ONLY inside `<FAQItem>`** — no markdown, no links, no bold.

```mdx
<FAQPage>
  <FAQItem question="First commonly asked question about the topic?">
    Clear, concise answer in 2-3 sentences. Include a key stat if relevant.
    Plain text only — no markdown formatting, no links. Include source
    attribution inline like (Source Name, Year).
  </FAQItem>
  <FAQItem question="Second question relevant to the article?">
    Answer text here. Keep answers factual and substantive.
  </FAQItem>
  <FAQItem question="Third question addressing a common objection?">
    Answer text here. Address the concern directly with data.
  </FAQItem>
</FAQPage>
```

#### 5n. Internal Linking
- 5-10 internal links per 2,000-word post — **ONLY to articles in the PUBLISHED ARTICLES registry**
- Link to pillar page at least once, cross at least 2 silos
- Use descriptive anchor text (not "click here")
- ⛔ NEVER fabricate internal link paths to articles that don't exist

### Phase 6: Quality Check

Before delivering, verify ALL gates. **If any ⛔ gate fails, fix before delivery.**

#### ⛔ Gate 1: Author Validation (see `eeat-signals.md`)
1. Author is a real person (first + last name) — NOT a handle, agent name, or pseudonym
2. Author validated against the 5-check gate in `eeat-signals.md`
3. AI-assisted content disclosure included if applicable
4. **Fail = cap at 69** (handle/pseudonym) or **cap at 59** (no author)

#### ⛔ Gate 2: Source Ratio (see `content-rules.md`)
5. **60%+ of all factual/numeric claims have inline sources** — count and verify
6. Source inventory was built from research packet before writing
7. Data table rows all cite their sources (caption or Source column)
8. No `[ORIGINAL DATA]` tagged claim is also cited to an external source
9. 3+ unique Tier 1-3 sources used. No Tier 4-5 as sole source for any claim.
10. **Fail (below 60%) = cap at 79**

#### ⛔ Gate 3: Image Completeness (see `visual-media.md`)
11. **ZERO `[IMAGE: ...]`, `[CHART: ...]`, or `TODO:image` tags** — use `PLACEHOLDER:` format instead
12. Cover image: `coverImage` field present with either Supabase URL or `PLACEHOLDER: [description]`
13. **`coverImageAlt`** field present with descriptive alt text
14. At least 1-2 inline images with descriptive alt text (Supabase URLs or `PLACEHOLDER:` format)
15. Alt text on every image (full descriptive sentence)
16. **Fail (missing coverImage or coverImageAlt) = cap at 79**

#### ⛔ Gate 4: Delivery Template v2.1 Compliance
17. **ONLY allowed components**: `<CitationCapsule>`, `<FAQPage>`, `<FAQItem>` — no others (no `<TLDR>`, `<ToolUI>`, `<Button>`, etc.)
18. **No `<script>` tags** anywhere (JSON-LD is auto-generated from frontmatter)
19. **No HTML comments** (`<!-- -->`) — breaks MDX. Use `{/* */}` only if needed
20. **No inline SVG elements** — use markdown tables for data
21. **No "About the Author" section** — auto-rendered from `authors.json`
22. **No H1 heading** (`# Title`) — title comes from frontmatter
23. **No editorial markers** in final output: `[UNIQUE INSIGHT]`, `[ORIGINAL DATA]`, `[PERSONAL EXPERIENCE]`, `[INTERNAL-LINK: ...]`
24. **Author is a valid production ID** (e.g., `elioth-fraijo`), not a display name or deprecated persona
25. **No auto-generated frontmatter fields**: `ogImage`, `twitterCard`, `canonicalUrl`, `category`
26. `<CitationCapsule>` and `<FAQItem>` contain **plain text only** (no markdown)
27. **TL;DR uses `> **TL;DR:**` blockquote format** — NOT a `<TLDR>` component
28. **FAQ uses `<FAQPage>` + `<FAQItem>` components** — NOT `### H3` headings
29. **Horizontal rules (`---`) used sparingly** — max 0-1 per article, not as section separators
30. **No standalone CTA links on their own line** — weave calls-to-action into prose
31. **Every markdown table has a `*Source: ...*` caption** immediately below
32. **`date` field present** in frontmatter (YYYY-MM-DD format)
33. **`coverImageAlt` field present** in frontmatter
34. **Fail (any violation of 17-28) = REJECT — fix before delivery**

#### Structure and Content
28. Every H2 opens with a statistic + source (40-60 words)
29. No paragraph exceeds 150 words
30. 1-3 markdown data tables (no SVG charts)
31. FAQ section present with 3-6 `<FAQItem>` entries inside `<FAQPage>`
32. Heading hierarchy is clean (H2 → H3 only, no H1)
33. Meta description is 150-160 chars with a stat

#### Dual-Optimization Elements
34. TL;DR box present after introduction (40-60 words, contains statistic + source)
35. Content contains original data / personal experience / unique insights (markers stripped)
36. `<CitationCapsule>` present in major H2 sections (plain text, 40-60 words)
37. Internal links woven into prose (not as standalone `[INTERNAL-LINK: ...]` markers)

#### Burstiness and Naturalness Check
38. **Sentence length variance** — Verify a mix of short (8-word) and long (25-word) sentences. Uniform sentence length signals AI authorship.
39. **Banned AI phrase scan** — Check for and remove:
    - "in today's digital landscape", "it's important to note", "dive into"
    - "game-changer", "navigate the landscape", "revolutionize", "seamlessly"
    - "cutting-edge", "harness the power of", "leverage" (as verb)
    - "delve", "crucial", "elevate", "foster", "landscape" (overused)
    - "multifaceted", "robust", "tapestry", "embark"
    - Full list in `agents/blog-writer.md`
40. **Contractions** — Verify natural use of contractions ("it's", "we've", "don't", "isn't"). Formal AI prose avoids contractions; natural writing uses them.
41. **Rhetorical questions** — Verify at least one rhetorical question every 200-300 words to break up declarative patterns.

### Phase 7: Delivery (v2.1)

**⚠️ MANDATORY: Run Validation Scripts Before Delivery**

```bash
# Step 1: Auto-fix AI phrases, lastUpdated, editorial markers
python3 skills/blogger/scripts/blog_finalize.py \
  "<draft_path>" \
  --fix --write

# Step 2: Auto-fix structural issues (HRs, FAQ syntax, image URLs, tags, slug)
python3 skills/blogger/scripts/blog_validate.py \
  "<draft_path>" \
  --fix --write --format markdown
```

**blog_validate.py exit codes:**
- `0` = PASS — all structural checks pass
- `1` = WARN — warnings only, remaining issues need LLM rewrite
- `2` = FAIL — critical structural issues still remain

**blog_validate.py auto-fixes:**
1. Horizontal rules (— removes all `---` from body)
2. FAQ syntax (— converts `<Question>`/`<Answer>` to `question="..."` attribute)
3. Stock image URLs (— replaces Unsplash/Pexels/Pixabay with `PLACEHOLDER:` format)
4. Tags format (— converts JSON array to YAML array)
5. Slug quoting (— removes unnecessary quotes)

**Remaining issues after auto-fix (need LLM rewrite):**
- Standalone CTA links (weave into prose)
- FAQ H2 heading (add `## FAQ: [Topic] Questions`)
- Word count below 1,500 (expand content)
- Missing conclusion heading format

**Delivery path:** `Implementation/SEO/v1/blogs/<slug>.mdx`

Present the completed article with a summary:

```
## Blog Post Complete: [Title]

### Template Used
- [Template name] (or "generic outline — no template matched")

### ⛔ Gate Results
- Author: [author-id] — [PASS/FAIL]
- Source ratio: [N]% of claims sourced ([N sourced] / [N total]) — [PASS (≥60%) / FAIL]
- Image completeness: [N] real images, [N] placeholders — [PASS (0 placeholders) / FAIL]
- v2.1 compliance: [PASS/FAIL] — [details if fail]

### Statistics
- [N] sourced statistics from tier 1-3 sources
- [N] unique sources cited

### Visual Elements
- Cover image: [PLACEHOLDER or Supabase URL]
- [N] inline images (PLACEHOLDER or Supabase URLs)
- [N] markdown data tables

### Components Used
- [N] `<CitationCapsule>` (plain text)
- [N] `<FAQItem>` inside `<FAQPage>` (plain text)
- No other custom components

### Structure
- [N] H2 sections with answer-first formatting
- [N] FAQ items
- Word count: ~[N] words
- Estimated reading time: [N] min

### Naturalness
- Sentence length variance: [pass/fail]
- AI phrase scan: [pass/fail]
- Contractions used: [yes/no]
- Rhetorical questions: [N] (target: 1 per 200-300 words)

### Delivery
- File: Implementation/SEO/v1/blogs/<slug>.mdx
- Run `/blog analyze <file>` to verify quality score
```
