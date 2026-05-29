#!/bin/zsh
# extract-headings.sh — Extract all H1/H2/H3 headings from a domain for cannibalization check
# Usage: ./extract-headings.sh <domain> [--max-pages 30] [--output file]
# Output: JSON array of { url, h1[], h2[], h3[] } per page
# Requires: sitemap-generator-cli (run-sitemap-gen.sh), curl, python3
set -euo pipefail

DOMAIN="${1:?Usage: extract-headings.sh <domain> [--max-pages 30] [--output file]}"
MAX_PAGES=30
OUTPUT="/dev/stdout"

shift || true
while [[ $# -gt 0 ]]; do
  case "$1" in
    --max-pages) MAX_PAGES="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    *) shift;;
  esac
done

SCRIPTS_DIR="$(cd "$(dirname "$0")" && pwd)"
SITEMAP_FILE="/tmp/seo-headings-sitemap.xml"

echo "→ extract-headings: $DOMAIN (max $MAX_PAGES pages)" >&2

# Step 1: Crawl site to discover pages
echo "  Crawling sitemap..." >&2
"$SCRIPTS_DIR/run-sitemap-gen.sh" "https://$DOMAIN" "$SITEMAP_FILE" 2>/dev/null || true

# Extract URLs from sitemap XML
URLS=()
if [[ -f "$SITEMAP_FILE" ]]; then
  while IFS= read -r url; do
    URLS+=("$url")
  done < <(grep -oP '(?<=<loc>)[^<]+' "$SITEMAP_FILE" 2>/dev/null | head -"$MAX_PAGES")
fi

# Fallback: if sitemap crawl found nothing, try sitemap.xml directly
if [[ ${#URLS[@]} -eq 0 ]]; then
  echo "  Sitemap crawl empty, trying sitemap.xml..." >&2
  while IFS= read -r url; do
    URLS+=("$url")
  done < <(curl -sL "https://$DOMAIN/sitemap.xml" 2>/dev/null | grep -oP '(?<=<loc>)[^<]+' | head -"$MAX_PAGES")
fi

# Fallback: just use the homepage
if [[ ${#URLS[@]} -eq 0 ]]; then
  URLS=("https://$DOMAIN")
fi

echo "  Found ${#URLS[@]} pages to scan" >&2

# Step 2: Extract headings from each page
python3 -c "
import subprocess, re, json, sys

urls = sys.stdin.read().strip().split('\n')
results = []
dupes = {'h1': {}, 'h2': {}}

for url in urls:
    if not url.strip():
        continue
    try:
        html = subprocess.run(
            ['curl', '-sL', '-A', 'Mozilla/5.0 (compatible; SEOBot/1.0)', '--max-time', '10', url.strip()],
            capture_output=True, text=True, timeout=15
        ).stdout
    except:
        results.append({'url': url.strip(), 'error': 'fetch failed', 'h1': [], 'h2': [], 'h3': []})
        continue

    page = {'url': url.strip(), 'h1': [], 'h2': [], 'h3': []}
    for tag in ['h1', 'h2', 'h3']:
        matches = re.findall(rf'<{tag}[^>]*>(.*?)</{tag}>', html, re.S | re.I)
        for m in matches:
            clean = re.sub(r'<[^>]+>', '', m).strip()
            if clean:
                page[tag].append(clean)
                if tag in ('h1', 'h2'):
                    dupes[tag].setdefault(clean.lower(), []).append(url.strip())
    results.append(page)

# Find duplicates
cannibalization = []
for tag in ('h1', 'h2'):
    for heading, pages in dupes[tag].items():
        if len(pages) > 1:
            cannibalization.append({
                'tag': tag.upper(),
                'heading': heading,
                'pages': pages,
                'count': len(pages)
            })

output = {
    'domain': '$DOMAIN',
    'pages_scanned': len(results),
    'cannibalization_issues': len(cannibalization),
    'pages': results,
    'duplicates': sorted(cannibalization, key=lambda x: -x['count'])
}

print(json.dumps(output, indent=2))
" <<< "$(printf '%s\n' "${URLS[@]}")" > "$OUTPUT"

ISSUES=$(python3 -c "import json,sys; d=json.load(sys.stdin); print(d['cannibalization_issues'])" < "$OUTPUT" 2>/dev/null || echo "?")
echo "✓ Scanned ${#URLS[@]} pages, found $ISSUES cannibalization issues" >&2
[[ "$OUTPUT" != "/dev/stdout" ]] && echo "  Saved to $OUTPUT" >&2
