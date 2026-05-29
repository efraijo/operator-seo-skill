#!/bin/zsh
# run-apify-rank-checker.sh — Check domain ranking for keywords using existing SERP scraper
# Usage: ./run-apify-rank-checker.sh {domain} "keyword1" "keyword2" ... [--country us] [--output file]
# Uses: apify/google-search-scraper (already rented) — searches each keyword, finds domain position
set -euo pipefail

DOMAIN=""
KEYWORDS=()
COUNTRY="us"
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --country) COUNTRY="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    *)
      if [[ -z "$DOMAIN" ]]; then
        DOMAIN="$1"
      else
        KEYWORDS+=("$1")
      fi
      shift;;
  esac
done

[[ -z "$DOMAIN" || ${#KEYWORDS[@]} -eq 0 ]] && { echo "Usage: run-apify-rank-checker.sh domain \"kw1\" \"kw2\" [--country us] [--output file]" >&2; exit 1; }

# Load API token
if [[ -z "${APIFY_API_TOKEN:-}" ]]; then
  ENV_FILE="${SEO_ENV_FILE:-${HOME}/.config/seo-skill/.env}"
  [[ -f "$ENV_FILE" ]] && source "$ENV_FILE"
fi
TOKEN="${APIFY_API_TOKEN:?APIFY_API_TOKEN not set}"

ACTOR="apify~google-search-scraper"
API="https://api.apify.com/v2"

# Build queries string (same format as run-apify-serp.sh)
QUERIES_STR=$(printf '%s\n' "${KEYWORDS[@]}" | python3 -c "
import sys, json
kws = [l.strip() for l in sys.stdin if l.strip()]
print(json.dumps(' \n '.join(kws)))
")

echo "→ Rank Checker: $DOMAIN — ${KEYWORDS[*]} (country=$COUNTRY, via SERP scraper)" >&2

INPUT="{\"queries\":$QUERIES_STR,\"countryCode\":\"$COUNTRY\",\"maxPagesPerQuery\":1,\"resultsPerPage\":100,\"languageCode\":\"en\",\"includeUnfilteredResults\":false,\"mobileResults\":false,\"saveHtml\":false,\"saveHtmlToKeyValueStore\":false,\"maxConcurrency\":10}"

RESULT=$(curl -s --max-time 300 \
  "$API/acts/$ACTOR/run-sync-get-dataset-items?token=$TOKEN&timeout=300" \
  -X POST \
  -H "Content-Type: application/json" \
  -d "$INPUT")

RC=$?
if [[ $RC -ne 0 ]]; then
  echo "✗ SERP request failed (curl exit $RC)" >&2
  exit 1
fi

# Parse SERP results and find domain positions
echo "$RESULT" | python3 -c "
import json, sys

domain = '$DOMAIN'.lower().replace('https://','').replace('http://','').rstrip('/')
data = json.load(sys.stdin)
results = []

for item in data:
    keyword = item.get('searchQuery', {}).get('term', 'unknown')
    organic = item.get('organicResults', [])
    found = False
    for i, r in enumerate(organic):
        url = (r.get('url','') or '').lower()
        if domain in url:
            results.append({
                'keyword': keyword,
                'position': i + 1,
                'url': r.get('url',''),
                'title': r.get('title',''),
                'snippet': (r.get('description','') or '')[:200],
                'found': True
            })
            found = True
            break
    if not found:
        results.append({
            'keyword': keyword,
            'position': None,
            'url': None,
            'title': None,
            'snippet': None,
            'found': False
        })

print(json.dumps(results, indent=2))
ranked = [r for r in results if r['found']]
not_found = [r for r in results if not r['found']]
print(f'✓ {len(ranked)}/{len(results)} keywords found in top 100', file=sys.stderr)
if ranked:
    for r in ranked:
        print(f'  #{r[\"position\"]:>3} — {r[\"keyword\"]}', file=sys.stderr)
if not_found:
    for r in not_found:
        print(f'  ---- — {r[\"keyword\"]} (not in top 100)', file=sys.stderr)
" > "$OUTPUT"

echo "✓ Saved to $OUTPUT" >&2
