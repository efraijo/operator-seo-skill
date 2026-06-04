#!/bin/zsh
# generate-interlink-map.sh — Generate interlinking map from cluster plan + sitemap
# Usage: ./generate-interlink-map.sh <cluster-plan.md> <sitemap.xml|domain> [--output file]
# Output: Markdown interlinking map with anchor text rotation
# Requires: python3
set -euo pipefail

CLUSTER_PLAN="${1:?Usage: generate-interlink-map.sh <cluster-plan.md> <sitemap.xml|domain> [--output file]}"
SITEMAP_SOURCE="${2:?Missing sitemap.xml path or domain}"
OUTPUT="/dev/stdout"

shift 2 || true
while [[ $# -gt 0 ]]; do
  case "$1" in
    --output) OUTPUT="$2"; shift 2;;
    *) shift;;
  esac
done

echo "→ generate-interlink-map: cluster=$CLUSTER_PLAN sitemap=$SITEMAP_SOURCE" >&2

# If sitemap source is a domain (no file extension), fetch its sitemap
SITEMAP_FILE="$SITEMAP_SOURCE"
if [[ ! -f "$SITEMAP_SOURCE" ]]; then
  SITEMAP_FILE="/tmp/seo-interlink-sitemap.xml"
  echo "  Fetching sitemap from https://$SITEMAP_SOURCE/sitemap.xml..." >&2
  curl -sL "https://$SITEMAP_SOURCE/sitemap.xml" > "$SITEMAP_FILE" 2>/dev/null || true
fi

python3 -c "
import re, sys, json

# Read cluster plan
with open('$CLUSTER_PLAN', 'r') as f:
    cluster = f.read()

# Read sitemap
sitemap_urls = []
try:
    with open('$SITEMAP_FILE', 'r') as f:
        sitemap = f.read()
    sitemap_urls = re.findall(r'<loc>([^<]+)</loc>', sitemap)
except:
    pass

# Extract articles from cluster plan (look for table rows with URLs)
articles = []
pillar = None
product_url = None

# Try to extract product URL
product_match = re.search(r'Product:\s*(\S+)', cluster)
if product_match:
    product_url = product_match.group(1)

# Try to extract pillar
pillar_match = re.search(r'URL:\s*(\S+)', cluster)
if pillar_match:
    pillar = pillar_match.group(1)

# Extract table rows: | # | Title | URL | Words | ...
table_rows = re.findall(r'\|\s*\d+\s*\|\s*([^|]+)\|\s*([^|]+)\|', cluster)
for title, url in table_rows:
    title = title.strip()
    url = url.strip()
    if url and url.startswith('/'):
        articles.append({'title': title, 'url': url})

print('# Interlinking Map')
print()
print(f'> Generated from: {sys.argv[0] if len(sys.argv) > 0 else \"generate-interlink-map.sh\"}')
print(f'> Cluster plan: $CLUSTER_PLAN')
print(f'> Existing pages: {len(sitemap_urls)}')
print(f'> Cluster articles: {len(articles)}')
print()

# Pillar → Article links
if pillar:
    print('## Pillar Page Links')
    print(f'**Source:** {pillar}')
    print()
    print('| Target | Anchor Text | Link Type | Placement |')
    print('|--------|-------------|-----------|-----------|')
    if product_url:
        print(f'| {product_url} | [product name] | CTA | Above fold |')
    for i, art in enumerate(articles):
        # Rotate anchor text style
        styles = ['exact title', 'topic keyword', 'natural phrase', 'question form', 'benefit-focused']
        style = styles[i % len(styles)]
        print(f'| {art[\"url\"]} | [{style}] \"{art[\"title\"][:40]}\" | Contextual | Body |')
    print()

# Article → Pillar/Product links
if articles:
    print('## Article Links (Each Article)')
    print()
    print('| Source Article | Target | Anchor Text Style | Link Type |')
    print('|---------------|--------|-------------------|-----------|')
    for i, art in enumerate(articles):
        if pillar:
            print(f'| {art[\"url\"]} | {pillar} | topic keyword variant | Footer/sidebar |')
        if product_url:
            print(f'| {art[\"url\"]} | {product_url} | product benefit CTA | Contextual |')
        # Cross-link to 2 related articles
        related = [a for j, a in enumerate(articles) if j != i]
        for r in related[:2]:
            print(f'| {art[\"url\"]} | {r[\"url\"]} | natural topic phrase | Related |')
    print()

# Anchor text rotation guide
print('## Anchor Text Rotation Guide')
print()
print('**CRITICAL:** Never reuse the same anchor text for the same target across articles.')
print()
print('| Rotation Style | Example Pattern |')
print('|---------------|-----------------|')
print('| Exact keyword | \"modular workbench\" |')
print('| Long-tail variant | \"best modular workbench for small shops\" |')
print('| Natural phrase | \"learn more about modular workbenches\" |')
print('| Question form | \"what is a modular workbench?\" |')
print('| Benefit-focused | \"reconfigurable shop fixture\" |')
print('| Brand + keyword | \"Acme modular workbench\" |')
print('| Contextual phrase | \"as we discussed in our guide\" |')
print('| Generic + context | \"this comprehensive guide\" |')
print()

# Existing page opportunities
if sitemap_urls:
    print('## Existing Pages — Linking Opportunities')
    print()
    print('These pages already exist and may benefit from links to/from the cluster:')
    print()
    print('| Existing Page | Potential Link To | Reason |')
    print('|-------------- |------------------|--------|')
    for url in sitemap_urls[:10]:
        path = url.split('/')[-1] or url.split('/')[-2]
        print(f'| {url} | (review for relevance) | Existing topical page |')
    print()

print('## Anti-Spam Rules')
print()
print('1. **Week 1-2:** Publish articles, NO internal links yet')
print('2. **Week 3-4:** Add 1 internal link per article (pillar only)')
print('3. **Week 5-8:** Add product page links + cross-article links (1 per week)')
print('4. **Week 9-12:** Full interlinking active, monitor for over-optimization')
print('5. **Never** use identical anchor text for the same target across >2 articles')
" > "$OUTPUT"

echo "✓ Interlink map generated" >&2
[[ "$OUTPUT" != "/dev/stdout" ]] && echo "  Saved to $OUTPUT" >&2
