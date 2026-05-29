#!/bin/zsh
# run-apify-serp.sh — Real Google SERP scraper via apify/google-search-scraper
# Usage: ./run-apify-serp.sh "keyword1" "keyword2" ... [--country us] [--results 100] [--output file]
# Official schema: https://apify.com/apify/google-search-scraper
set -euo pipefail

KEYWORDS=()
COUNTRY="us"
NUM_RESULTS=100
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --country) COUNTRY="$2"; shift 2;;
    --results) NUM_RESULTS="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    *) KEYWORDS+=("$1"); shift;;
  esac
done

[[ ${#KEYWORDS[@]} -eq 0 ]] && { echo "Usage: run-apify-serp.sh \"kw1\" \"kw2\" [--country us] [--results 100] [--output file]" >&2; exit 1; }

# Load API token
if [[ -z "${APIFY_API_TOKEN:-}" ]]; then
  ENV_FILE="${SEO_ENV_FILE:-${HOME}/.config/seo-skill/.env}"
  [[ -f "$ENV_FILE" ]] && source "$ENV_FILE"
fi
TOKEN="${APIFY_API_TOKEN:?APIFY_API_TOKEN not set}"

ACTOR="apify~google-search-scraper"
API="https://api.apify.com/v2"

# Build queries as newline-separated string (official schema format)
QUERIES_STR=$(printf '%s\n' "${KEYWORDS[@]}" | python3 -c "
import sys, json
kws = [l.strip() for l in sys.stdin if l.strip()]
print(json.dumps('\n'.join(kws)))
")

echo "→ Apify SERP: ${KEYWORDS[*]} (country=$COUNTRY, results=$NUM_RESULTS)" >&2

# Official schema: queries (newline-delimited), resultsPerPage, maxPagesPerQuery,
# aiMode, perplexitySearch, chatGptSearch, maximumLeadsEnrichmentRecords,
# focusOnPaidAds, searchLanguage, languageCode, forceExactMatch,
# wordsInTitle, wordsInText, wordsInUrl, mobileResults,
# includeUnfilteredResults, saveHtml, saveHtmlToKeyValueStore, includeIcons
INPUT="{\"queries\":$QUERIES_STR,\"resultsPerPage\":$NUM_RESULTS,\"maxPagesPerQuery\":1,\"aiMode\":\"aiModeOff\",\"perplexitySearch\":{\"enablePerplexity\":false,\"returnImages\":false,\"returnRelatedQuestions\":false},\"chatGptSearch\":{\"enableChatGpt\":false},\"maximumLeadsEnrichmentRecords\":0,\"focusOnPaidAds\":false,\"searchLanguage\":\"\",\"languageCode\":\"\",\"forceExactMatch\":false,\"wordsInTitle\":[],\"wordsInText\":[],\"wordsInUrl\":[],\"mobileResults\":false,\"includeUnfilteredResults\":false,\"saveHtml\":false,\"saveHtmlToKeyValueStore\":true,\"includeIcons\":false}"

# Use temp file to avoid shell variable mangling large JSON
TMPFILE=$(mktemp)
HTTP_CODE=$(curl -s -w "%{http_code}" --max-time 300 \
  "$API/acts/$ACTOR/run-sync-get-dataset-items?token=$TOKEN&timeout=300" \
  -X POST \
  -H "Content-Type: application/json" \
  -d "$INPUT" \
  -o "$TMPFILE")

if [[ $? -ne 0 ]]; then
  echo "✗ Apify SERP request failed (curl error)" >&2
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
