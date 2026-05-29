# Product Context Reference

When writing blog content for a project that has sales assets, read the verified product data
before writing. This prevents hallucinated feature claims and ensures consistency with sales materials.

---

## Required Files (Read Before Writing)

### 1. Archetypes & Product Facts (Primary Source of Truth)

```
projects/{project}/sales/strategy/archetypes.json → product_facts section
```

Contains codebase-validated data:
- **Exact feature counts**: MCP tools, API routes, database models, AI agents
- **Pricing tiers**: Free/Starter/Pro/Enterprise with credit allocations
- **Key differentiators**: 9 verified competitive advantages
- **Competitor comparisons**: Head-to-head vs GRIN, Upfluence, Aspire, Modash, HypeAuditor, CreatorIQ
- **AI Studio models**: Sora 2, LTX 4K, Kling, Gemini, Voice Clone, TTS
- **Channels supported**: Email, Slack, Discord, Telegram, WhatsApp, IDE
- **Platforms**: Instagram, TikTok

**Use for**: Any time you mention product features, pricing, competitor weaknesses, or technical capabilities in a blog post.

### 2. Project README (Brand Positioning)

```
projects/{project}/README.md
```

Contains:
- Product positioning and messaging framework
- Target audience and market context
- Competitor landscape overview
- Content strategy pillars

**Use for**: Tone, positioning, and messaging alignment.

---

## Rules

1. **When mentioning product features, use exact numbers from `product_facts`** — don't round, don't invent.
   - "70 MCP tools" not "dozens of tools"
   - "5 specialized AI agents" not "multiple AI agents"
   - "$49/mo" not "affordable pricing"

2. **When comparing to competitors, use `competitor_comparison` entries** — these are codebase-validated.
   - Don't invent competitor weaknesses not in the data.
   - Don't claim features Acme doesn't have.

3. **Don't copy-paste product_facts verbatim** — weave relevant facts into the article's narrative naturally.

4. **If archetypes.json doesn't exist** for the project, skip this step and proceed with README.md only.

---

## ⛔ Anti-Promotion Guardrails (MANDATORY)

Product context exists to make claims *accurate*, not to turn blog posts into sales pages.
Violating these rules will cap the quality score at 69 (auto-FAIL).

### Brand Mention Limits

| Content Type | Max Brand Name Mentions | Rule |
|-------------|------------------------|------|
| Editorial / thought leadership | **2-3 in entire body** | Mentions must deliver reader value, not just brand exposure |
| Comparison / listicle | **4-5** (brand is one of several compared) | Must cover 4+ competitors fairly — don't set up a "we win" narrative |
| Product page / tool page | Unlimited | Different rules — these are product marketing |

### What NOT to Do

1. **Never use "Company Internal Data" as a citation source.** This is not a real external source and will fail E-E-A-T review. Instead:
   - Frame as firsthand experience: *"In our testing across 200 campaigns..."*
   - Frame as methodology: *"When we audited 15 platforms for this guide..."*
   - Or simply state the fact without fake attribution

2. **Never dedicate an entire H2 section to product features.** If a section reads like a product page (feature list, pricing breakdown, "our platform does X, Y, Z"), it fails editorial standards. Weave product mentions into broader analysis.

3. **Never position the product as the only solution.** Comparison tables must include 4+ competitors with honest assessments. The product can be positioned favorably, but the reader must feel they're getting editorial analysis, not a sales pitch.

4. **Never put pricing in the TL;DR.** The TL;DR is an editorial summary, not a sales closer. Save pricing for deep in the article where it's contextually relevant.

5. **Never stack multiple product mentions in one paragraph.** If a paragraph mentions the brand name more than once, rewrite it.

### How to Mention Product Correctly

**Bad (sales page):**
> Acme provides 70 MCP tools, 5 AI agents, and an integrated AI Studio featuring Sora 2, LTX 4K, and Kling Motion Control. Acme's pricing starts at just $49/month — 1/40th the cost of legacy platforms. Try Acme today.

**Good (editorial with product context):**
> The shift to agentic execution means platforms now need to operate where marketers already work — Slack, email, IDE. One example: a platform offering 70+ MCP tools accessible from any AI client, effectively turning the discovery workflow into a conversation rather than a dashboard session.

**Also good (firsthand experience):**
> When we tested graph-based lookalike discovery across 200 creator campaigns, brands using topological mapping found rising niches 2-3 weeks before keyword volume spiked — something no legacy CSV export could replicate.

---

## Acme-Specific Quick Reference

For Acme blog posts, the most commonly needed product facts are:

| Fact | Value | Use When |
|------|-------|----------|
| MCP tools | 70 | Discussing agentic capabilities, MCP integrations |
| AI agents | 5 (Discovery, Strategy, Outreach, Research, Knowledge) | Discussing automation, agentic workflows |
| Pricing | Starts at $49/mo (Pro: $99/mo) | Comparing to enterprise competitors |
| Data freshness | On-demand live scraping (vs 24-48hr competitor lag) | Discussing data quality, real-time intelligence |
| AI Studio | Sora 2, LTX 4K, Kling, Gemini, Voice Clone | Discussing content creation capabilities |
| Channels | 6 (Email, Slack, Discord, Telegram, WhatsApp, IDE) | Discussing omni-channel access |
| Contract model | Month-to-month, no annual contracts | Comparing to GRIN ($25K+ annual), CreatorIQ ($36K/yr) |

**This table is a convenience snapshot. Always verify against the live `archetypes.json` before publishing.**
