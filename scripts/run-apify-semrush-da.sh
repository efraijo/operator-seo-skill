#!/bin/zsh
# run-apify-semrush-da.sh — Real Apify Semrush scraper via radeance/semrush-scraper
# Usage: ./run-apify-semrush-da.sh {domain1} [domain2] ... [--preset authority] [--keyword kw] [--output file]
# Presets: authority (default) | full | traffic | seo | competitors | ai_visibility
# Official schema: https://apify.com/radeance/semrush-scraper
set -euo pipefail

# Parse args: domains go first, --preset/--keyword/--output are flags
DOMAINS=()
PRESET="authority"
KEYWORD=""
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --preset) PRESET="$2"; shift 2;;
    --keyword) KEYWORD="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    *) DOMAINS+=("$1"); shift;;
  esac
done

[[ ${#DOMAINS[@]} -eq 0 ]] && { echo "Usage: run-apify-semrush-da.sh domain1 [domain2...] [--preset authority] [--keyword kw] [--output file]" >&2; exit 1; }

# Load API token
if [[ -z "${APIFY_API_TOKEN:-}" ]]; then
  ENV_FILE="${SEO_ENV_FILE:-${HOME}/.config/seo-skill/.env}"
  [[ -f "$ENV_FILE" ]] && source "$ENV_FILE"
fi
TOKEN="${APIFY_API_TOKEN:?APIFY_API_TOKEN not set}"

ACTOR="radeance~semrush-scraper"
API="https://api.apify.com/v2"

# Build URLs as plain domain strings: ["domain.com", "other.com"]
URLS_JSON=$(printf '%s\n' "${DOMAINS[@]}" | python3 -c "
import sys, json
domains = [l.strip() for l in sys.stdin if l.strip()]
print(json.dumps(domains))
")

echo "→ Apify Semrush: ${DOMAINS[*]} (preset=$PRESET${KEYWORD:+, keyword=$KEYWORD})" >&2

# Official schema fields:
#   urls[], keyword, country, include_overview, include_authority, include_traffic,
#   include_backlinks, include_ai_visibility, include_competitors,
#   include_keyword_volume, include_keywords_ranking, include_seo, include_serp,
#   include_top_websites, industry_top_websites, country_top_websites
case "$PRESET" in
  authority)
    INPUT="{\"urls\":$URLS_JSON,\"keyword\":\"$KEYWORD\",\"country\":\"us\",\"include_overview\":false,\"include_authority\":true,\"include_traffic\":false,\"include_backlinks\":false,\"include_ai_visibility\":false,\"include_competitors\":false,\"include_keyword_volume\":false,\"include_keywords_ranking\":false,\"include_seo\":false,\"include_serp\":false,\"include_top_websites\":false,\"industry_top_websites\":\"all\",\"country_top_websites\":\"global\"}"
    ;;
  full)
    INPUT="{\"urls\":$URLS_JSON,\"keyword\":\"$KEYWORD\",\"country\":\"us\",\"include_overview\":true,\"include_authority\":true,\"include_traffic\":true,\"include_backlinks\":true,\"include_ai_visibility\":true,\"include_competitors\":true,\"include_keyword_volume\":false,\"include_keywords_ranking\":false,\"include_seo\":false,\"include_serp\":false,\"include_top_websites\":false,\"industry_top_websites\":\"all\",\"country_top_websites\":\"global\"}"
    ;;
  traffic)
    INPUT="{\"urls\":$URLS_JSON,\"keyword\":\"$KEYWORD\",\"country\":\"us\",\"include_overview\":false,\"include_authority\":false,\"include_traffic\":true,\"include_backlinks\":false,\"include_ai_visibility\":false,\"include_competitors\":false,\"include_keyword_volume\":false,\"include_keywords_ranking\":false,\"include_seo\":false,\"include_serp\":false,\"include_top_websites\":false,\"industry_top_websites\":\"all\",\"country_top_websites\":\"global\"}"
    ;;
  seo)
    INPUT="{\"urls\":$URLS_JSON,\"keyword\":\"$KEYWORD\",\"country\":\"us\",\"include_overview\":true,\"include_authority\":true,\"include_traffic\":true,\"include_backlinks\":true,\"include_ai_visibility\":true,\"include_competitors\":true,\"include_keyword_volume\":false,\"include_keywords_ranking\":false,\"include_seo\":true,\"include_serp\":false,\"include_top_websites\":false,\"industry_top_websites\":\"all\",\"country_top_websites\":\"global\"}"
    ;;
  competitors)
    INPUT="{\"urls\":$URLS_JSON,\"keyword\":\"$KEYWORD\",\"country\":\"us\",\"include_overview\":false,\"include_authority\":true,\"include_traffic\":true,\"include_backlinks\":false,\"include_ai_visibility\":false,\"include_competitors\":true,\"include_keyword_volume\":false,\"include_keywords_ranking\":false,\"include_seo\":false,\"include_serp\":false,\"include_top_websites\":false,\"industry_top_websites\":\"all\",\"country_top_websites\":\"global\"}"
    ;;
  ai_visibility)
    INPUT="{\"urls\":$URLS_JSON,\"keyword\":\"$KEYWORD\",\"country\":\"us\",\"include_overview\":false,\"include_authority\":false,\"include_traffic\":false,\"include_backlinks\":false,\"include_ai_visibility\":true,\"include_competitors\":false,\"include_keyword_volume\":false,\"include_keywords_ranking\":false,\"include_seo\":false,\"include_serp\":false,\"include_top_websites\":false,\"industry_top_websites\":\"all\",\"country_top_websites\":\"global\"}"
    ;;
  *)
    echo "Unknown preset: $PRESET (use: authority, full, traffic, seo, competitors, ai_visibility)" >&2; exit 1;;
esac

# Use temp file to avoid shell variable mangling large JSON
TMPFILE=$(mktemp)
HTTP_CODE=$(curl -s -w "%{http_code}" --max-time 300 \
  "$API/acts/$ACTOR/run-sync-get-dataset-items?token=$TOKEN&timeout=120" \
  -X POST \
  -H "Content-Type: application/json" \
  -d "$INPUT" \
  -o "$TMPFILE")

if [[ $? -ne 0 ]]; then
  echo "✗ Apify Semrush request failed (curl error)" >&2
  rm -f "$TMPFILE"
  exit 1
fi

if [[ "$HTTP_CODE" != "200" && "$HTTP_CODE" != "201" ]]; then
  echo "✗ Apify returned HTTP $HTTP_CODE" >&2
  cat "$TMPFILE" >&2
  rm -f "$TMPFILE"
  exit 1
fi

if python3 -c "import sys,json; d=json.load(open('$TMPFILE')); sys.exit(0 if isinstance(d,list) else 1)" 2>/dev/null; then
  python3 -m json.tool "$TMPFILE" > "$OUTPUT"
  COUNT=$(python3 -c "import json; print(len(json.load(open('$TMPFILE'))))" 2>/dev/null || echo "?")
  echo "✓ Saved to $OUTPUT ($COUNT results)" >&2
else
  cp "$TMPFILE" "$OUTPUT"
  echo "⚠ Non-array response saved to $OUTPUT" >&2
fi
rm -f "$TMPFILE"
