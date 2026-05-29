#!/bin/zsh
# run-apify-ubersuggest.sh — Apify Ubersuggest scraper via radeance/ubersuggest-scraper
# Usage: ./run-apify-ubersuggest.sh {domain1} [domain2] ... [--keyword kw] [--preset overview] [--output file]
# Presets: overview (default) | full | keywords | backlinks
# Official schema: https://apify.com/radeance/ubersuggest-scraper
set -euo pipefail

DOMAINS=()
KEYWORD=""
PRESET="overview"
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --keyword) KEYWORD="$2"; shift 2;;
    --preset) PRESET="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    *) DOMAINS+=("$1"); shift;;
  esac
done

[[ ${#DOMAINS[@]} -eq 0 ]] && { echo "Usage: run-apify-ubersuggest.sh domain1 [domain2...] [--keyword kw] [--preset overview] [--output file]" >&2; exit 1; }

# Load API token
if [[ -z "${APIFY_API_TOKEN:-}" ]]; then
  ENV_FILE="${SEO_ENV_FILE:-${HOME}/.config/seo-skill/.env}"
  [[ -f "$ENV_FILE" ]] && source "$ENV_FILE"
fi
TOKEN="${APIFY_API_TOKEN:?APIFY_API_TOKEN not set}"

ACTOR="radeance~ubersuggest-scraper"
API="https://api.apify.com/v2"

URLS_JSON=$(printf '%s\n' "${DOMAINS[@]}" | python3 -c "
import sys, json
domains = [l.strip() for l in sys.stdin if l.strip()]
print(json.dumps(domains))
")

echo "→ Apify Ubersuggest: ${DOMAINS[*]} (preset=$PRESET${KEYWORD:+, keyword=$KEYWORD})" >&2

# Official schema fields:
#   urls[], keyword, country, language, include_overview, include_backlinks_overview,
#   include_backlinks, include_keywords, include_top_pages
case "$PRESET" in
  overview)
    INPUT="{\"urls\":$URLS_JSON,\"keyword\":\"$KEYWORD\",\"country\":\"us\",\"language\":\"en\",\"include_overview\":true,\"include_backlinks_overview\":true,\"include_backlinks\":false,\"include_keywords\":false,\"include_top_pages\":false}"
    ;;
  full)
    INPUT="{\"urls\":$URLS_JSON,\"keyword\":\"$KEYWORD\",\"country\":\"us\",\"language\":\"en\",\"include_overview\":true,\"include_backlinks_overview\":true,\"include_backlinks\":true,\"include_keywords\":true,\"include_top_pages\":true}"
    ;;
  keywords)
    INPUT="{\"urls\":$URLS_JSON,\"keyword\":\"$KEYWORD\",\"country\":\"us\",\"language\":\"en\",\"include_overview\":false,\"include_backlinks_overview\":false,\"include_backlinks\":false,\"include_keywords\":true,\"include_top_pages\":true}"
    ;;
  backlinks)
    INPUT="{\"urls\":$URLS_JSON,\"keyword\":\"$KEYWORD\",\"country\":\"us\",\"language\":\"en\",\"include_overview\":false,\"include_backlinks_overview\":true,\"include_backlinks\":true,\"include_keywords\":false,\"include_top_pages\":false}"
    ;;
  *)
    echo "Unknown preset: $PRESET (use: overview, full, keywords, backlinks)" >&2; exit 1;;
esac

TMPFILE=$(mktemp)
HTTP_CODE=$(curl -s -w "%{http_code}" --max-time 300 \
  "$API/acts/$ACTOR/run-sync-get-dataset-items?token=$TOKEN&timeout=120" \
  -X POST \
  -H "Content-Type: application/json" \
  -d "$INPUT" \
  -o "$TMPFILE")

if [[ $? -ne 0 ]]; then
  echo "✗ Apify Ubersuggest request failed (curl error)" >&2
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
