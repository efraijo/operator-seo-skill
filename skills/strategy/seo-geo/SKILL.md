---
name: seo-geo
description: >
user-invocable: false
  Generative Engine Optimization (GEO) — optimize content for AI Overviews, ChatGPT,
  Perplexity, and other AI-powered search experiences. Analyzes citability, structural
  readability, brand mentions, AI crawler access, and llms.txt. Use when user says
  "AI search", "GEO", "AI Overviews", "Perplexity optimization", "ChatGPT visibility",
  or "AI citation".
---

# Generative Engine Optimization (GEO)

## Key Insights

- Brand mentions correlate more strongly with AI visibility than backlinks
- AI Overviews appear in ~30% of Google searches (growing)
- Content cited by AI systems gets 2-3x more visibility than non-cited content
- AI systems prefer structured, quotable, well-sourced content

## Data Collection (MANDATORY — use ALL tools before scoring)

**GEO analysis requires real data about content structure, brand visibility, and crawler access.**

### Tool 1: Fetch rendered content via web_fetch (Firecrawl)
```
web_fetch({ url: "{url}", extractMode: "markdown" })
```
Analyze the returned markdown for:
- **Citability**: quotable passages, structured claims, data with sources
- **Structural readability**: heading hierarchy, lists, tables, FAQ sections
- **Passage independence**: can individual paragraphs stand alone as answers?

### Tool 2: Fetch raw HTML via curl (for schema + AI crawler directives)
```bash
curl -sL -A "Mozilla/5.0 (compatible; SEOBot/1.0)" "{url}" > /tmp/seo-geo-page.html
curl -sL "{url}/robots.txt" > /tmp/seo-geo-robots.txt
curl -sL -o /tmp/seo-geo-llms.txt -w "%{http_code}" "{url}/llms.txt"
```

### Tool 3: Brand visibility via web_search (Brave)
See Section 4 below for specific queries.

### Tool 4: Lighthouse for content accessibility
```bash
skills/scripts/run-lighthouse.sh {url} /tmp/seo-lighthouse
```
Accessibility affects AI crawlers' ability to parse content.

### Synthesis Rule
- **Citability score**: `web_fetch` markdown analysis (structure, quotability)
- **Brand signals**: `web_search` brand mention queries
- **Technical access**: `curl` robots.txt + llms.txt + schema from HTML
- **Content quality**: `web_fetch` (depth, structure) + Lighthouse (accessibility)

## GEO Analysis Criteria

### 1. Citability Score
How likely AI systems are to cite this content:

| Signal | Check | Weight |
|--------|-------|--------|
| Clear definitions | Key terms defined in concise, self-contained sentences | 20% |
| Quotable claims | Specific, sourced statements (not vague generalizations) | 20% |
| Data attribution | Statistics with sources, dates, and context | 20% |
| Passage independence | Can individual paragraphs stand alone as answers? | 20% |
| Structured data | Lists, tables, comparison data for extraction | 20% |

### 2. Structural Readability
How easily AI systems can parse and extract information:

- Clear heading hierarchy (H1 → H2 → H3)
- Short, focused paragraphs (one idea per paragraph)
- Bullet points and numbered lists for key information
- Tables for comparison data
- Bold/italic for emphasis on key terms
- FAQ-style sections with clear question-answer pairs

### 3. Multi-Modal Content
Content beyond text that AI systems can reference:

- Images with descriptive alt text and captions
- Videos with transcripts
- Charts and infographics with text descriptions
- Embedded data tables (not images of tables)
- Code snippets with comments

### 4. Authority & Brand Signals (MANDATORY — verify via web_search)
How strongly the brand is associated with the topic:

**Use `web_search` to measure brand visibility:**
```
# Brand mention volume
web_search({ query: "\"{brand name}\"", count: 10 })
→ How many results mention the brand? What context?

# Brand + topic association
web_search({ query: "\"{brand name}\" {primary topic}", count: 5 })
→ Is the brand associated with its target topic in search results?

# Competitor brand comparison
web_search({ query: "{primary topic} platform", count: 10 })
→ Does the brand appear? Where do competitors rank?
```

- Brand mentions across the web (more important than backlinks for AI)
- Author expertise signals (credentials, publications, speaking)
- Cited by other authoritative sources
- Consistent brand messaging across platforms
- Social proof (testimonials, case studies, awards)

### 5. Technical Accessibility
How easily AI crawlers can access the content:

#### AI Crawler Detection (MANDATORY — fetch and parse real robots.txt)

```bash
# Fetch robots.txt and check AI crawler directives
curl -sL "{url}/robots.txt" > /tmp/geo-robots.txt
echo "=== AI Crawler Directives ==="
for bot in GPTBot ChatGPT-User ClaudeBot PerplexityBot Google-Extended Bytespider CCBot; do
  status=$(grep -i "User-agent: ${bot}" /tmp/geo-robots.txt -A1 | grep -i "disallow" | head -1)
  if [ -z "$status" ]; then
    echo "${bot}: ✅ Allowed (no specific rule)"
  else
    echo "${bot}: ❌ ${status}"
  fi
done

# Check for llms.txt
llms_code=$(curl -sL -o /tmp/geo-llms.txt -w "%{http_code}" "{url}/llms.txt")
echo "llms.txt: HTTP ${llms_code}"
[ "$llms_code" = "200" ] && cat /tmp/geo-llms.txt | head -20

# Check for llms-full.txt
llms_full_code=$(curl -sL -o /dev/null -w "%{http_code}" "{url}/llms-full.txt")
echo "llms-full.txt: HTTP ${llms_full_code}"

# Check for RSL meta tags
grep -i 'ai-terms' /tmp/seo-homepage.html 2>/dev/null || echo "RSL ai-terms: ❌ Not found"
```

**Show the actual output** in your report. Do not guess crawler access status.

Check robots.txt for these user agents:

| Crawler | Token | Impact if Blocked |
|---------|-------|-------------------|
| GPTBot | `GPTBot` | No OpenAI training, but ChatGPT-User browsing still works |
| ChatGPT-User | `ChatGPT-User` | No real-time ChatGPT browsing |
| ClaudeBot | `ClaudeBot` | No Anthropic training |
| PerplexityBot | `PerplexityBot` | No Perplexity indexing |
| Google-Extended | `Google-Extended` | No Gemini training (Search unaffected) |

#### llms.txt Standard
Check for `{domain}/llms.txt` — an emerging standard for providing AI crawlers with structured content guidance:

```
# {Site Name}

## About
{Brief description of the site and its purpose}

## Key Content
- {URL}: {Description of content}
- {URL}: {Description of content}

## Preferred Citation Format
{How the site wants to be cited by AI systems}
```

Also check for `llms-full.txt` (complete version with more detail).

#### RSL 1.0 (Really Simple Licensing)
Check for machine-readable AI licensing terms:
- `<meta name="ai-terms" content="{url-to-terms}">`
- `<link rel="ai-terms" href="{url-to-terms}">`

### 6. Platform-Specific Optimization

| Platform | Key Factors |
|----------|-------------|
| **Google AI Overviews** | Structured content, authoritative sources, clear definitions |
| **ChatGPT (browsing)** | Recent content, specific data, clear authorship |
| **Perplexity** | Source diversity, quotable passages, structured claims |
| **Claude** | Well-organized content, technical accuracy, depth |

## Output

### GEO Report Structure
```markdown
## GEO Readiness Score: XX/100

### Platform Breakdown
| Platform | Readiness | Key Gap |
|----------|-----------|---------|
| Google AI Overviews | XX/100 | {gap} |
| ChatGPT | XX/100 | {gap} |
| Perplexity | XX/100 | {gap} |

### AI Crawler Access
| Crawler | Status | Recommendation |
|---------|--------|----------------|
| GPTBot | ✅ Allowed / ❌ Blocked | {rec} |
| PerplexityBot | ✅ Allowed / ❌ Blocked | {rec} |
| ClaudeBot | ✅ Allowed / ❌ Blocked | {rec} |

### llms.txt Status
{Present/Missing — if missing, generate recommended llms.txt}

### Brand Mention Analysis
{Summary of brand visibility across AI-cited sources}

### Citability Assessment
{Passage-level analysis of how citable key content is}

### Recommendations
#### Quick Wins
{Immediate improvements for AI visibility}

#### Medium Effort
{Content restructuring for better citability}

#### High Impact
{Strategic brand mention and authority building}
```
