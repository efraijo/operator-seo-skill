---
name: seo-product-page
description: >
user-invocable: false
  Complete SOP for product page SEO + LLM optimization. Use when creating or auditing 
  product pages for e-commerce, SaaS, or supplement/health products. Covers keyword 
  research, URL structure, meta tags, headings, AI micro-summaries, product descriptions, 
  images, schema, FAQs, and content clusters. Optimized for both traditional search 
  and AI search visibility (GEO).
---

# SEO Product Page Optimization SOP

Complete workflow for building SEO-optimized product pages with LLM visibility (AI Overviews, Perplexity, ChatGPT citations).

## When to Use This Skill

- Creating new product pages
- Auditing existing product pages against best practices
- Building product content clusters (12-20 supporting articles)
- Optimizing for AI search visibility (GEO)
- E-commerce, SaaS, supplements, health products

## Required Inputs (Before Writing)

**Product Data Checklist:**
- Product name
- Brand name
- Category and subcategory
- Ingredients/materials
- Sizes/variants
- Certifications (organic, non-GMO, vegan, etc.)
- Pricing
- Shipping & return policies
- Usage instructions
- Warnings/disclaimers
- Competitor product examples
- Customer reviews (if available)
- Lab tests or compliance documents (if applicable)

---

## Mandatory Pre-Audit Checks (ENFORCED — Run Before Phase 1)

These checks MUST run at the start of every audit. They were added after the Feb 2026 HempHouse audit revealed gaps in enforcement.

### Check A: Platform Detection

```bash
# Detect platform (Shopify, WordPress, Next.js, etc.) — drives platform-specific recommendations
curl -sL "https://{url}" | python3 -c "
import sys, re
html = sys.stdin.read()
platforms = []
if 'shopify' in html.lower() or 'cdn.shopify.com' in html: platforms.append('Shopify')
if 'wp-content' in html or 'wordpress' in html.lower(): platforms.append('WordPress')
if '__NEXT_DATA__' in html: platforms.append('Next.js')
if 'wix.com' in html: platforms.append('Wix')
if 'squarespace' in html.lower(): platforms.append('Squarespace')
print(f'Platform: {platforms[0] if platforms else \"Unknown\"}')" 
```

**Enforcement:** If platform is detected, ALL performance recommendations MUST be platform-specific (e.g., Shopify → switch to Dawn theme, lazy-load via theme settings, reduce app bloat, use Shopify CDN; WordPress → use WP Rocket, optimize with ShortPixel; Next.js → check next/image, ISR, edge caching).

### Check B: YMYL Category Detection + E-E-A-T Enforcement

**Auto-flag as YMYL if product category includes:**
- Health, supplements, vitamins, CBD, THC, cannabis, hemp
- Financial products, insurance, legal services
- Medical devices, pharmaceuticals
- Children's products, safety equipment

**If YMYL = true:**
- E-E-A-T audit is MANDATORY (not optional)
- Must check for: author bios, expert credentials, COA/lab test links, medical disclaimers, return policy visibility
- Score E-E-A-T using `seo-orchestrator/references/eeat-framework.md`
- Add E-E-A-T findings to report action items

### Check C: Mobile + Desktop Lighthouse (Both Required)

```bash
# MUST run both — most e-commerce traffic is mobile
skills/scripts/run-lighthouse.sh "https://{url}" /tmp/seo-pp-lighthouse-desktop --strategy desktop
skills/scripts/run-lighthouse.sh "https://{url}" /tmp/seo-pp-lighthouse-mobile --strategy mobile
```

**Enforcement:** If only one strategy runs, the audit is INCOMPLETE. Report must show both desktop and mobile CWV data.

### Check D: Product Availability (OOS Detection)

```bash
# Check Product schema for availability field — Google deprioritizes OutOfStock in Shopping
curl -sL "https://{url}" | python3 -c "
import re, json, sys
html = sys.stdin.read()
blocks = re.findall(r'<script[^>]+type=[\"\']application/ld\+json[\"\'][^>]*>(.*?)</script>', html, re.S)
for b in blocks:
    try:
        d = json.loads(b)
        if d.get('@type') == 'Product' or 'Product' in str(d.get('@graph', '')):
            offers = d.get('offers', {})
            avail = offers.get('availability', 'NOT SET')
            print(f'Availability: {avail}')
            if 'OutOfStock' in str(avail):
                print('⚠ WARNING: Product is OutOfStock — Google deprioritizes OOS in Shopping results')
    except: pass" 
```

**Enforcement:** If OOS detected, add it as a CRITICAL finding in the report executive summary.

### Check E: Competitive Domain Authority (Ahrefs + Semrush — MANDATORY)

```bash
# MUST run for real competitive data — do not use web search as a substitute
skills/scripts/run-apify-ahrefs.sh {domain} authority us "" /tmp/seo-pp-ahrefs.json
skills/scripts/run-apify-semrush-da.sh {domain} {competitor1} {competitor2} --preset authority --output /tmp/seo-pp-semrush.json
```

**Enforcement:** If APIFY_API_TOKEN is not set, log a WARNING in the report: "Competitive authority data unavailable — Ahrefs/Semrush API not configured. Data sourced from web search only." Do NOT claim Ahrefs/Semrush data if tools did not run.

### Check F: Revenue Projection Methodology

If analytics access is available (Google Analytics, Shopify Analytics):
```bash
# Extract conversion rate + AOV from analytics
# Formula: Projected Monthly Revenue = (Target Organic Traffic × Conversion Rate × AOV)
```

If analytics access is NOT available, use industry benchmarks:
- E-commerce average CVR: 2.5-3.5%
- THC/cannabis average CVR: 1.5-2.5% (higher regulation friction)
- Average Order Value: Use product price × typical cart size

**Tool Command:**
```bash
# Automated revenue projection from cluster plan keyword volumes
skills/scripts/estimate-revenue.sh research/seo/cluster-plan-{product}-{date}.md {product_price} {cvr%} {avg_position}
# Example: estimate-revenue.sh cluster-plan-find-wunder-2026-02-18.md 5.99 2.0 5
```

**Enforcement:** Report MUST include a "Projected Impact" section even if using benchmarks. Format: "If content cluster achieves {X}K monthly visits at {Y}% CVR and ${Z} AOV, projected monthly revenue impact = ${result}."

---

## Phase 1: Research & Foundation (Steps 1-4)

### Step 1: Keyword + Entity Research

**1.1 Identify Keyword Targets:**
- Primary keyword (transactional)
- Secondary keyword variations
- Comparison keyword targets
- Problem-based keywords

**1.2 Entity Mapping for LLM SEO:**
List supporting entities:
- Ingredient compounds
- Scientific terms
- Use cases
- Demographics
- Related products
- Certifications/testing standards

**Tool Commands (MANDATORY):**

```bash
# 1a. Keyword research via Ahrefs (volume, difficulty, rankings)
skills/scripts/run-apify-ahrefs.sh {domain} keywords us "{primary keyword}" /tmp/seo-pp-keywords.json

# 1b. SERP analysis — PAA questions become FAQ candidates, related queries become cluster topics
skills/scripts/run-apify-serp.sh "{primary keyword}" "{secondary keyword}" "{comparison keyword}" --country us --results 20 --output /tmp/seo-pp-serp.json

# 1c. Competitor keyword gap
skills/scripts/run-apify-ahrefs.sh {domain} competitors us "" /tmp/seo-pp-competitors.json

# 1d. Quick index + brand check
web_search({ query: "site:{domain}" })
web_search({ query: "\"{brand name}\" {primary keyword}" })
```

**Extract from SERP results:**
- PAA questions → FAQ candidates (Step 10)
- Related queries → cluster article topics (Step 13)
- SERP features → schema opportunities (Step 9)
- Top competitor URLs → content benchmarks (Step 6)

**Deliverable:** Keyword list + entity list

### Step 2: URL Structure

**Format:**
```
/category/subcategory/product-name/
```

**Standards:**
- Lowercase only
- Hyphens only (no underscores)
- No dates in URL
- No query parameters
- No duplicate words

**Tool Commands:**

```bash
# 2a. Check if URL exists and redirects
curl -sI -L "https://{domain}/{proposed-url}" | grep -E "HTTP/|Location:"

# 2b. Check for canonical conflicts
curl -sL "https://{domain}/{proposed-url}" | python3 -c "
import sys, re
html = sys.stdin.read()
canonical = re.findall(r'<link[^>]+rel=[\"\']canonical[\"\'][^>]+href=[\"\']([^\"\'>]+)', html)
print(f'Canonical: {canonical[0] if canonical else \"MISSING\"}')" 
```

**Deliverable:** Final approved product URL

### Step 3: Page Title + Meta Description

**3.1 Title Tag:**
- 50–60 characters max
- Include primary keyword near the front
- Benefit-driven modifier
- Call-to-action language preferred

**3.2 Meta Description:**
- 150–160 characters
- Keyword + benefit + trust signal
- Call-to-action language preferred

**Tool Commands:**

```bash
# 3a. Extract current title + meta from existing page (if auditing)
curl -sL "https://{url}" | python3 -c "
import sys, re
html = sys.stdin.read()
title = re.findall(r'<title>([^<]+)</title>', html)
meta = re.findall(r'<meta[^>]+name=[\"\']description[\"\'][^>]+content=[\"\']([^\"\'>]+)', html)
print(f'Title: {title[0] if title else \"MISSING\"} ({len(title[0]) if title else 0} chars)')
print(f'Meta: {meta[0] if meta else \"MISSING\"} ({len(meta[0]) if meta else 0} chars)')" 

# 3b. Check competitor titles for the primary keyword
skills/scripts/run-apify-serp.sh "{primary keyword}" --results 10 --output /tmp/seo-pp-titles.json
# Extract titles from SERP results to avoid duplication and identify patterns
```

**Deliverable:** Title tag + meta description

### Step 4: Heading Structure (No Cannibalization)

**4.1 H1 Rules:**
- **H1 must exist** — a page with no H1 tag fails this step immediately
- Only one H1 per page
- Must be unique across the site
- Include product + primary benefit

**4.2 H2/H3 Rules:**
- Every H2 and H3 must be unique
- Avoid repeating the same heading patterns across products
- Structure must match intent (buying, comparing, learning)

**Tool Commands:**

```bash
# 4a. Verify H1 EXISTS + extract all headings from the existing page
curl -sL "https://{url}" | python3 -c "
import sys, re
html = sys.stdin.read()
for tag in ['h1','h2','h3']:
    matches = re.findall(rf'<{tag}[^>]*>(.*?)</{tag}>', html, re.S|re.I)
    for m in matches:
        clean = re.sub(r'<[^>]+>', '', m).strip()
        print(f'{tag.upper()}: {clean}')" 

# 4b. Crawl entire site for heading cannibalization check
skills/scripts/run-sitemap-gen.sh "https://{domain}" /tmp/seo-pp-sitemap.xml
# Then extract headings from each discovered page:
for page_url in $(grep '<loc>' /tmp/seo-pp-sitemap.xml | sed 's/.*<loc>//;s/<\/loc>.*//' | head -20); do
  echo "=== $page_url ==="
  curl -sL "$page_url" | python3 -c "
import sys, re
html = sys.stdin.read()
for tag in ['h1','h2']:
    matches = re.findall(rf'<{tag}[^>]*>(.*?)</{tag}>', html, re.S|re.I)
    for m in matches:
        clean = re.sub(r'<[^>]+>', '', m).strip()
        print(f'{tag.upper()}: {clean}')" 
done
```

**Deliverable:** Full H1–H3 outline approved

---

## Phase 2: LLM Optimization (Steps 5-6)

### Step 5: LLM Micro-Summary Blocks (Required for AI Visibility)

**5.1 AI Definition Block (Top of Page):**
Add a 2–3 sentence definition block answering:
- What the product is
- What it does
- Who it is for
- What makes it different

**Example:**
```html
<p class="product-definition">
  [Product Name] is a [category] that [primary function]. 
  Designed for [target audience], it features [key differentiator] 
  to help [primary benefit].
</p>
```

**5.2 Quick Answer Block (Optional but Recommended):**
Add a short Q&A or bullet block near top:
- Best for: [use case]
- Key ingredient: [main active]
- Dosage: [recommended amount]
- Safety: [key safety info]
- Time to results: [expected timeline]

**Tool Commands:**

```bash
# 5a. Analyze existing page for LLM readiness (GEO citability)
web_fetch({ url: "https://{url}", extractMode: "markdown" })
# Score the returned markdown for:
# - Does a definition block exist in the first 200 words?
# - Are there quotable, self-contained sentences?
# - Can individual paragraphs stand alone as AI answers?

# 5b. Check AI crawler access
curl -sL "https://{domain}/robots.txt" | grep -iE "GPTBot|ChatGPT-User|ClaudeBot|PerplexityBot"
curl -sL -o /dev/null -w "%{http_code}" "https://{domain}/llms.txt"
```

Refer to `../../strategy/seo-geo/SKILL.md` for full GEO citability scoring framework.

**Deliverable:** AI micro-summary block included on page + `/llms.txt` file created (or recommendation to create one)

### Step 6: Write the Product Description (SEO + LLM Optimized)

**6.1 Opening Paragraph Requirements:**
Must contain:
- What it is
- What it does
- Who it helps
- Key differentiator

**6.2 Benefit Bullet Section:**
Add 5–8 scannable bullets.

**6.3 FAR Section (Required):**

| Section | Content |
|---------|---------|
| **Features** | What it includes |
| **Advantages** | Why those features matter |
| **Results** | Customer outcomes and expected impact |

**Tool Commands:**

```bash
# 6a. Analyze existing product description quality
web_fetch({ url: "https://{url}", extractMode: "markdown" })
# From the markdown output, check:
# - Word count (minimum 400 for product pages)
# - Opening paragraph contains what/does/who/different?
# - Benefit bullets present?
# - FAR section present?

# 6b. Analyze top competitor product descriptions for benchmarking
# Use top 3 competitor URLs from Step 1 SERP results:
web_fetch({ url: "https://{competitor-product-url-1}" })
web_fetch({ url: "https://{competitor-product-url-2}" })
web_fetch({ url: "https://{competitor-product-url-3}" })
# Compare: word count, structure, benefit presentation, FAR coverage
```

Refer to `../../content/seo-content/SKILL.md` for E-E-A-T scoring framework.

**Deliverable:** Final product description + FAR section

---

## Phase 3: Visual Assets (Steps 7-8)

### Step 7: Image Requirements + Image SEO

**7.1 Image Quantity:**
- Minimum: 6 images
- Ideal: 8–10 images

**7.2 Required Image Types:**
1. Hero product image (white background)
2. Label close-up
3. Ingredient callout graphic
4. Lifestyle image
5. Certification badge graphic
6. Comparison chart image
7. Packaging photo
8. Supplement facts / ingredient panel

**7.3 File Naming Rules:**
```
Format: primary-keyword-benefit-identifier.jpg

Example: ashwagandha-stress-relief-capsules.jpg
```

**7.4 Alt Tag Rules:**
- Describe the image accurately
- Include keyword naturally (no stuffing)
- Keep under 125 characters

**Tool Commands:**

```bash
# 7a. Audit existing images on the page
curl -sL "https://{url}" | python3 -c "
import sys, re
html = sys.stdin.read()
imgs = re.findall(r'<img[^>]+>', html)
for img in imgs:
    src = re.findall(r'src=[\"\']([^\"\'>]+)', img)
    alt = re.findall(r'alt=[\"\']([^\"\'>]*)', img)
    width = re.findall(r'width=[\"\']([^\"\'>]+)', img)
    height = re.findall(r'height=[\"\']([^\"\'>]+)', img)
    loading = re.findall(r'loading=[\"\']([^\"\'>]+)', img)
    print(f'SRC: {src[0] if src else \"MISSING\"}')
    print(f'  ALT: {alt[0] if alt else \"MISSING\"} ({len(alt[0]) if alt else 0} chars)')
    print(f'  Dimensions: {width[0] if width else \"?\"} x {height[0] if height else \"?\"}')
    print(f'  Loading: {loading[0] if loading else \"not set\"}')" 

# 7b. Check image file sizes
for img_url in $(curl -sL "https://{url}" | grep -oP 'src="\K[^"]+\.(jpg|jpeg|png|webp|avif|gif)' | head -10); do
  size=$(curl -sI "$img_url" 2>/dev/null | grep -i content-length | awk '{print $2}' | tr -d '\r')
  echo "$img_url — ${size:-unknown} bytes"
done
```

Refer to `../../technical/seo-images/SKILL.md` for full image SEO audit framework.

**Deliverable:** Image list + filenames + alt tags

### Step 8: Comparison Graphs (Required for Authority)

**8.1 Required Graphs:**
- Minimum: 2 graphs
- Ideal: 3 graphs

**Graph types:**
- Potency comparison
- Cost per serving comparison
- Competitor formula comparison
- Benefit matrix

**8.2 Graph SEO Rules:**
- Include caption under graph
- Include explanatory paragraph under graph
- Compress and use SVG/PNG/WebP
- Keep file size under 150KB

**Deliverable:** 2–3 comparison charts embedded with captions

**Note:** Graph specifications are defined here. Actual graph creation is a design/dev task. The SEO agent produces the data and spec; the dev-coder or media-content agent creates the visual assets.

---

## Phase 4: Technical SEO (Steps 9-11)

### Step 9: Schema Implementation (Layered Schema Strategy)

**9.1 Required Schema Types:**
- Product schema
- Offer schema
- FAQ schema
- Breadcrumb schema

**9.2 Recommended Schema Types (Use When Applicable):**
- Review schema (if reviews exist)
- Organization schema
- Article schema (for supporting pages)
- Video schema (if product demo exists)

**⚠️ DEPRECATED — DO NOT USE:**
- ~~HowTo schema~~ (no longer generates rich results)
- ~~FAQ schema for non-gov/health sites~~ (restricted since August 2023)

**9.3 Schema Rules:**
- Schema must be JSON-LD
- Must validate in Google Rich Results test
- Must match visible page content exactly

**Tool Commands:**

```bash
# 9a. Detect existing schema on the page
curl -sL "https://{url}" | python3 -c "
import re, json, sys
html = sys.stdin.read()
blocks = re.findall(r'<script[^>]+type=[\"\']application/ld\+json[\"\'][^>]*>(.*?)</script>', html, re.S)
print(f'Found {len(blocks)} JSON-LD block(s)')
for i, b in enumerate(blocks):
    try:
        d = json.loads(b)
        t = d.get('@type', d.get('@graph', [{}])[0].get('@type', 'Unknown') if isinstance(d.get('@graph'), list) else 'Unknown')
        print(f'Block {i+1}: {t}')
        print(json.dumps(d, indent=2)[:300])
    except: print(f'Block {i+1}: INVALID JSON')" 

# 9b. Generate schema from templates
# Read seo-schema/templates.json for Product, Offer, FAQ, Breadcrumb templates
# Populate with actual product data and validate
```

Refer to `../../technical/seo-schema/SKILL.md` for full schema detection, validation, and generation framework.
Refer to `seo-schema/templates.json` for ready-to-use JSON-LD templates.

**Deliverable:** Full schema stack validated and deployed

### Step 10: FAQ Section + Answer Engine Optimization (Required)

**10.1 FAQ Requirements:**
- Minimum: 6 FAQs
- Ideal: 8–12 FAQs

**FAQ answers must:**
- Be direct and factual
- Stay under 80 words per answer
- Match conversational search patterns
- Include safety + dosage questions

**10.2 FAQ Schema Rules:**
Only include FAQs that are visible on the page.

**Tool Commands:**

```bash
# 10a. Mine FAQ questions from SERP PAA (People Also Ask)
# Reuse SERP data from Step 1:
cat /tmp/seo-pp-serp.json | python3 -c "
import json, sys
data = json.load(sys.stdin)
for item in data:
    paa = item.get('peopleAlsoAsk', [])
    for q in paa:
        print(f'Q: {q.get(\"question\", \"\")}')" 

# 10b. Scrape competitor FAQ sections
for comp_url in {competitor_product_urls}; do
  echo "=== $comp_url ==="
  web_fetch({ url: "$comp_url" })
  # Extract FAQ-like patterns from the markdown
done

# 10c. Check existing FAQ on page
curl -sL "https://{url}" | python3 -c "
import re, sys
html = sys.stdin.read()
# Look for FAQ schema
faq_schema = 'FAQPage' in html
print(f'FAQ Schema: {\"Present\" if faq_schema else \"Missing\"}')" 
```

**Deliverable:** FAQ block + FAQ schema

### Step 11: Reviews + User Generated Content (UGC) Integration

**11.1 Reviews Requirements:**
- Enable product reviews on-page
- Encourage verified buyer reviews
- Allow structured review capture (star rating + comment)

**11.2 UGC SEO Benefits:**
- Long-tail keyword coverage
- Freshness signals
- Trust signals (E-E-A-T)
- Richer schema eligibility

**11.3 Review Schema Requirements:**
If reviews exist, add:
- AggregateRating
- Review objects

**Tool Commands:**

```bash
# 11a. Check for existing reviews on the page
curl -sL "https://{url}" | python3 -c "
import re, json, sys
html = sys.stdin.read()
# Check for AggregateRating in JSON-LD
blocks = re.findall(r'<script[^>]+type=[\"\']application/ld\+json[\"\'][^>]*>(.*?)</script>', html, re.S)
for b in blocks:
    try:
        d = json.loads(b)
        if 'aggregateRating' in str(d).lower():
            print('AggregateRating: FOUND')
            print(json.dumps(d.get('aggregateRating', d), indent=2)[:200])
    except: pass
# Check for review widgets
for platform in ['yotpo', 'judge.me', 'stamped', 'loox', 'trustpilot', 'reviews.io']:
    if platform in html.lower():
        print(f'Review Platform: {platform} detected')" 
```

**Deliverable:** Reviews enabled + schema implemented

---

## Phase 5: Content Cluster (Steps 12-14)

### Step 12: Build the Pillar Page

**Pillar page requirements:**
- 2,000–4,500 words
- Broad topic, not product-specific
- Links to all cluster articles
- Links to product page
- Includes definition blocks + FAQ content

**Tool Commands:**

```bash
# 12a. Research pillar page topic gaps via Ahrefs
skills/scripts/run-apify-ahrefs.sh {domain} keywords us "{broad topic keyword}" /tmp/seo-pp-pillar-kw.json

# 12b. Analyze top-ranking pillar pages for the broad topic
skills/scripts/run-apify-serp.sh "{broad topic}" --results 10 --output /tmp/seo-pp-pillar-serp.json
# Fetch top 3 results to benchmark structure and word count:
web_fetch({ url: "{top-ranking-pillar-1}" })
web_fetch({ url: "{top-ranking-pillar-2}" })
```

**Deliverable:** Published pillar page

### Step 13: Create 12–20 Supporting Articles (Cluster Content)

**Required cluster categories:**

| Category | Count | Topics |
|----------|-------|--------|
| **Education** | 4 | Ingredient overview, research summary, mechanisms of action, standards/certifications |
| **Problem-Based** | 4 | Stress, sleep, recovery, energy/mood |
| **Comparison** | 3 | Product vs competitor, ingredient comparisons, dosage comparisons |
| **Buying Guides** | 3 | How to choose, label reading, best practices |
| **Safety/Usage** | 2–3 | Dosage guide, side effects, interactions |

**Tool Commands:**

```bash
# 13a. Generate article topics from keyword gap analysis
# Reuse Ahrefs competitor data from Step 1:
cat /tmp/seo-pp-competitors.json | python3 -c "
import json, sys
data = json.load(sys.stdin)
# Extract competitor content topics that you don't cover
print('Competitor topics to cover:')
for item in data[:20]:
    print(f'  - {item.get(\"keyword\", item.get(\"title\", \"\"))}')" 

# 13b. Validate each article topic has search volume
for topic in "{article_topics[@]}"; do
  skills/scripts/run-apify-serp.sh "$topic" --results 5 --output /tmp/seo-pp-article-$i.json
done

# 13c. Map articles to publication schedule
# Read references/publication-schedule.md for 12-week anti-spam cadence
```

Refer to `references/publication-schedule.md` for the 12-week rollout cadence.

**Deliverable:** 12–20 published support articles

### Step 14: Interlinking Structure (Mandatory)

**14.1 Pillar Page Linking Rules:**
Pillar must link to:
- All supporting articles
- Product page
- Category page

**14.2 Supporting Article Linking Rules:**
Each supporting article must link to:
- Pillar page (1 link)
- Product page (1 link where relevant)
- 2 related supporting articles

**14.3 Product Page Linking Rules:**
Product page must link to:
- Pillar page
- 3–5 supporting articles
- 1 comparison article

**14.4 Anchor Text Standards (Critical):**
- Vary anchor text naturally
- Avoid repeating identical anchor phrases sitewide
- Use semantic variants (entity-based anchors)

**Tool Commands:**

```bash
# 14a. Crawl site to discover all existing pages for linking
skills/scripts/run-sitemap-gen.sh "https://{domain}" /tmp/seo-pp-full-sitemap.xml

# 14b. Verify internal links exist on the product page
curl -sL "https://{url}" | python3 -c "
import sys, re
html = sys.stdin.read()
links = re.findall(r'<a[^>]+href=[\"\']([^\"\'>]+)', html)
internal = [l for l in links if '{domain}' in l or l.startswith('/')]
print(f'Internal links found: {len(internal)}')
for l in internal:
    print(f'  → {l}')" 
```

**Deliverable:** Interlink map implemented

---

## Phase 6: QA & Launch (Steps 15-16)

### Step 15: Unique Heading Enforcement (Cannibalization Control)

**Rules:**
- No duplicate H1s across site
- No duplicate H2 structures across product pages
- Separate informational vs transactional intent
- No duplicated meta descriptions
- Maintain a heading tracker sheet for all live pages

**Tool Commands:**

```bash
# 15a. Extract all H1s and H2s across the site (reuse sitemap from Step 14)
for page_url in $(grep '<loc>' /tmp/seo-pp-full-sitemap.xml | sed 's/.*<loc>//;s/<\/loc>.*//' | head -30); do
  h1=$(curl -sL "$page_url" | python3 -c "
import sys, re
html = sys.stdin.read()
h1s = re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.S|re.I)
for h in h1s: print(re.sub(r'<[^>]+>', '', h).strip())" )
  echo "$page_url | H1: $h1"
done | sort -t'|' -k2 | uniq -d -f1
# Duplicates in the output = cannibalization issues

# 15b. Check for duplicate meta descriptions
for page_url in $(grep '<loc>' /tmp/seo-pp-full-sitemap.xml | sed 's/.*<loc>//;s/<\/loc>.*//' | head -30); do
  meta=$(curl -sL "$page_url" | python3 -c "
import sys, re
html = sys.stdin.read()
m = re.findall(r'<meta[^>]+name=[\"\']description[\"\'][^>]+content=[\"\']([^\"\'>]+)', html)
print(m[0][:80] if m else 'MISSING')" )
  echo "$page_url | Meta: $meta"
done
```

**Deliverable:** Cannibalization check complete

### Step 16: Page QA Before Publishing

**Must pass:**
- [ ] Mobile friendly
- [ ] Page speed under 2.5 seconds
- [ ] Core Web Vitals check (LCP, CLS, INP)
- [ ] Schema validates in Rich Results Test
- [ ] Compressed images (<150 KB recommended)
- [ ] WebP/AVIF images preferred
- [ ] No broken links
- [ ] Internal links present
- [ ] Canonical tag set
- [ ] Breadcrumbs enabled
- [ ] CTA above the fold
- [ ] FAQs added
- [ ] Reviews enabled (if possible)

**Tool Commands:**

```bash
# 16a. Core Web Vitals + Performance
skills/scripts/run-lighthouse.sh "https://{url}" /tmp/seo-pp-lighthouse

# 16b. Broken links
skills/scripts/run-broken-links.sh "https://{url}" /tmp/seo-pp-broken.txt

# 16c. Accessibility audit
skills/scripts/run-accessibility.sh "https://{url}" /tmp/seo-pp-a11y.json

# 16d. Schema validation
curl -sL "https://{url}" | python3 -c "
import re, json, sys
html = sys.stdin.read()
blocks = re.findall(r'<script[^>]+type=[\"\']application/ld\+json[\"\'][^>]*>(.*?)</script>', html, re.S)
for i, b in enumerate(blocks):
    try:
        d = json.loads(b)
        print(f'Block {i+1}: VALID — @type={d.get(\"@type\", \"unknown\")}')  
    except Exception as e:
        print(f'Block {i+1}: INVALID — {e}')" 

# 16e. Canonical + breadcrumb check
curl -sL "https://{url}" | python3 -c "
import sys, re
html = sys.stdin.read()
canonical = re.findall(r'<link[^>]+rel=[\"\']canonical[\"\'][^>]+href=[\"\']([^\"\'>]+)', html)
print(f'Canonical: {canonical[0] if canonical else \"MISSING\"}')
breadcrumb = 'BreadcrumbList' in html
print(f'Breadcrumb schema: {\"Present\" if breadcrumb else \"Missing\"}')" 

# 16f. Mobile-friendly + visual check (MUST run mobile Lighthouse separately)
skills/scripts/analyze_visual.py "https://{url}"
# If mobile Lighthouse was not run in Pre-Audit Check C, run it now:
skills/scripts/run-lighthouse.sh "https://{url}" /tmp/seo-pp-lighthouse-mobile --strategy mobile

# 16g. Security headers audit (REQUIRED — revealed missing in acme.com audit Feb 2026)
curl -sI "https://{url}" | grep -iE '(strict-transport|content-security|x-frame|x-content-type|referrer-policy|permissions-policy)'
# Required headers:
#   Strict-Transport-Security (HSTS)
#   Content-Security-Policy (CSP)
#   X-Frame-Options
#   X-Content-Type-Options
#   Referrer-Policy
# Scoring: 5/5 = PASS, 3-4/5 = WARN, <3/5 = FAIL

# 16h. Verify H1 tag exists (critical — many SPA sites render without H1)
curl -sL "https://{url}" | python3 -c "
import sys, re
html = sys.stdin.read()
h1s = re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.S|re.I)
if not h1s:
    print('FAIL: No H1 tag found on page')
else:
    for h in h1s:
        clean = re.sub(r'<[^>]+>', '', h).strip()
        print(f'H1: {clean} ({len(clean)} chars)')"

# 16i. Verify canonical tag is present and correct
curl -sL "https://{url}" | python3 -c "
import sys, re
html = sys.stdin.read()
canonical = re.findall(r'<link[^>]+rel=[\"\']canonical[\"\'][^>]+href=[\"\']([^\"\'\>]+)', html)
if not canonical:
    print('FAIL: No canonical tag found')
else:
    print(f'Canonical: {canonical[0]}')"
```

# 16j. Validate proposed title tag length (MUST be 50-60 chars)
python3 -c "
title = '{proposed_title}'
if len(title) > 60:
    print(f'FAIL: Title is {len(title)} chars (max 60). Shorten it.')
elif len(title) < 50:
    print(f'WARN: Title is {len(title)} chars (target 50-60). Consider lengthening.')
else:
    print(f'PASS: Title is {len(title)} chars')"

# 16k. Cross-reference article count (cluster plan vs action items vs roadmap)
# ENFORCEMENT: All references to article count must match.
# If cluster plan says 15 articles, action items and roadmap must also say 15.

# 16l. Copyright symbol check in report footer
# ENFORCEMENT: Footer must contain © symbol, not empty space before year.
```

**Deliverable:** Approved QA checklist

---

## Post-Audit Validation Checklist (MANDATORY before report delivery)

- [ ] Platform detected and all recommendations are platform-specific
- [ ] YMYL check completed — E-E-A-T audit done if applicable
- [ ] Both mobile AND desktop Lighthouse ran
- [ ] Product availability checked — OOS warning added if applicable
- [ ] Competitive data sourced from Ahrefs/Semrush OR web search disclaimer added
- [ ] Revenue projection included (real or benchmark-based)
- [ ] Proposed title tag validated at 50-60 chars
- [ ] Article count consistent across cluster plan, action items, and roadmap
- [ ] No tool claims that weren't actually executed (e.g., don't claim Ahrefs if only web_search ran)
- [ ] Copyright symbol present in report footer
- [ ] Executive summary mentions OOS status if detected
- [ ] Shopify/WordPress/platform-specific fixes are concrete, not generic

---

## Deliverables Package

### Product Page Assets
- Final URL
- Title + meta description
- H1/H2/H3 outline
- AI micro-summary block
- Product description + FAR
- 6–10 images with alt tags
- 2–3 comparison charts
- Schema stack
- FAQ set
- Review/UGC system enabled

### Content Authority Assets
- Pillar page
- 12–20 support articles
- Interlink map
- Anchor text plan
- Heading uniqueness validation

---

## Template Output

```markdown
## Product Page SEO Spec

**URL:** /category/subcategory/product-name/

**Title Tag:** [50-60 chars]
**Meta Description:** [150-160 chars]

**H1:** [Product + primary benefit]
**H2/H3 Outline:**
- H2: [section]
  - H3: [subsection]

**AI Definition Block:**
[2-3 sentence definition answering what/does/who/different]

**Quick Answer Block:**
- Best for: 
- Key ingredient: 
- Dosage: 
- Safety: 
- Time to results: 

**Intro Definition Paragraph:**
[Opening paragraph with what/does/who/different]

**Benefits Bullets:**
1. 
2. 
3. 
4. 
5. 

**FAR Section:**
- Features: 
- Advantages: 
- Results: 

**Images + Alt Tags:**
1. hero-product.jpg | Alt: 
2. label-closeup.jpg | Alt: 
3. ingredient-graphic.jpg | Alt: 
4. lifestyle-shot.jpg | Alt: 
5. certification-badges.jpg | Alt: 
6. comparison-chart.jpg | Alt: 

**Comparison Graphs:**
1. [type] | Caption: 
2. [type] | Caption: 

**FAQ Set:**
1. Q: | A: 
2. Q: | A: 
3. Q: | A: 
4. Q: | A: 
5. Q: | A: 
6. Q: | A: 

**Schema Stack:**
- [ ] Product
- [ ] Offer
- [ ] FAQ
- [ ] Breadcrumb
- [ ] Review/AggregateRating

**Reviews Enabled:** Yes/No
```

---

## Success Metrics (KPIs)

**Track:**
- Indexed pages
- Impressions/clicks (GSC)
- Conversion rate
- Time on page
- Featured snippets captured
- AI visibility mentions (AI Overviews, Perplexity, Gemini citations)
- Crawl depth and internal link equity distribution
- Review growth rate

---

## Reference Files

- `references/GOLDEN-EXAMPLE.md` — **Golden standard** for report quality (HempHouse, Feb 2026)
- `references/golden-example-proposal.tsx` — Reference report that passes all 12 checklist items
- `references/publication-schedule.md` — 12-week anti-spam publication cadence
- `references/anchor-text-variants.md` — Semantic anchor text rotation examples
- `references/product-page-checklist.md` — 12-point quality critic checklist
- `../seo-orchestrator/references/eeat-framework.md` — E-E-A-T scoring framework
- `../seo-schema/templates.json` — Schema JSON-LD templates
- `../scripts/validate-proposal.sh` — **Pre-critic gate** (12 automated consistency checks, must PASS before Phase 5)
- `../scripts/estimate-revenue.sh` — Revenue projection from cluster keyword volumes
- `../scripts/run-lighthouse.sh` — Lighthouse audit (supports `--strategy mobile|desktop`)
- `../scripts/run-apify-ahrefs.sh` — Ahrefs domain authority + traffic + keywords
- `../scripts/run-apify-semrush-da.sh` — Semrush domain authority comparison

---

## Output Location

Save all product page specs to:
```
${AGENT_WORKSPACE:-$HOME/.claude/workspace}/projects/{project}/research/seo/product-page-{product-name}-{YYYY-MM-DD}.md
```
