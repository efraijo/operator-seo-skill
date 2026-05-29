#!/bin/zsh
# run-apify-ahrefs.sh — Real Apify Ahrefs scraper via radeance/ahrefs-scraper
# Usage: ./run-apify-ahrefs.sh {domain} {preset} [country] [keyword] [output]
# Presets: full | authority | traffic | keywords | competitors | backlinks | keyword_ideas
# Examples:
#   ./run-apify-ahrefs.sh modash.io full us "" /tmp/out.json
#   ./run-apify-ahrefs.sh modash.io keyword_ideas us "influencer marketing" /tmp/out.json
set -euo pipefail

DOMAIN=${1:?Usage: run-apify-ahrefs.sh domain preset [country] [keyword] [output]}
PRESET=${2:-full}
COUNTRY=${3:-us}
KEYWORD=${4:-}
OUTPUT=${5:-/dev/stdout}

# Load API token from env or .env file
if [[ -z "${APIFY_API_TOKEN:-}" ]]; then
  ENV_FILE="${SEO_ENV_FILE:-${HOME}/.config/seo-skill/.env}"
  [[ -f "$ENV_FILE" ]] && source "$ENV_FILE"
fi
TOKEN="${APIFY_API_TOKEN:?APIFY_API_TOKEN not set}"

ACTOR="radeance~ahrefs-scraper"
API="https://api.apify.com/v2"

echo "→ Apify Ahrefs: $DOMAIN (preset=$PRESET, country=$COUNTRY${KEYWORD:+, keyword=$KEYWORD})" >&2

# Build input JSON based on preset
# Actor uses flat include_* flags with url/keyword fields (NOT searchType)
case "$PRESET" in
  full)
    INPUT="{\"keyword\":\"${KEYWORD}\",\"url\":\"$DOMAIN\",\"country\":\"$COUNTRY\",\"mode\":\"subdomains\",\"include_web_authority\":true,\"include_traffic\":true,\"include_keywords\":true,\"include_keywords_difficulty\":false,\"include_keywords_ranking\":false,\"include_serp\":false,\"include_backlinks\":true,\"include_broken_links\":false,\"include_competitors\":true,\"include_top_websites\":false,\"category_top_websites\":\"all\",\"country_top_websites\":\"worldwide\"}"
    ;;
  authority)
    INPUT="{\"keyword\":\"${KEYWORD}\",\"url\":\"$DOMAIN\",\"country\":\"$COUNTRY\",\"mode\":\"subdomains\",\"include_web_authority\":true,\"include_traffic\":false,\"include_keywords\":false,\"include_keywords_difficulty\":false,\"include_keywords_ranking\":false,\"include_serp\":false,\"include_backlinks\":false,\"include_broken_links\":false,\"include_competitors\":false,\"include_top_websites\":false,\"category_top_websites\":\"all\",\"country_top_websites\":\"worldwide\"}"
    ;;
  traffic)
    INPUT="{\"keyword\":\"${KEYWORD}\",\"url\":\"$DOMAIN\",\"country\":\"$COUNTRY\",\"mode\":\"subdomains\",\"include_web_authority\":false,\"include_traffic\":true,\"include_keywords\":false,\"include_keywords_difficulty\":false,\"include_keywords_ranking\":false,\"include_serp\":false,\"include_backlinks\":false,\"include_broken_links\":false,\"include_competitors\":false,\"include_top_websites\":false,\"category_top_websites\":\"all\",\"country_top_websites\":\"worldwide\"}"
    ;;
  keywords)
    INPUT="{\"keyword\":\"${KEYWORD}\",\"url\":\"$DOMAIN\",\"country\":\"$COUNTRY\",\"mode\":\"subdomains\",\"include_web_authority\":false,\"include_traffic\":true,\"include_keywords\":true,\"include_keywords_difficulty\":true,\"include_keywords_ranking\":true,\"include_serp\":false,\"include_backlinks\":false,\"include_broken_links\":false,\"include_competitors\":false,\"include_top_websites\":false,\"category_top_websites\":\"all\",\"country_top_websites\":\"worldwide\"}"
    ;;
  competitors)
    INPUT="{\"keyword\":\"${KEYWORD}\",\"url\":\"$DOMAIN\",\"country\":\"$COUNTRY\",\"mode\":\"subdomains\",\"include_web_authority\":true,\"include_traffic\":true,\"include_keywords\":false,\"include_keywords_difficulty\":false,\"include_keywords_ranking\":false,\"include_serp\":false,\"include_backlinks\":false,\"include_broken_links\":false,\"include_competitors\":true,\"include_top_websites\":false,\"category_top_websites\":\"all\",\"country_top_websites\":\"worldwide\"}"
    ;;
  backlinks)
    INPUT="{\"keyword\":\"${KEYWORD}\",\"url\":\"$DOMAIN\",\"country\":\"$COUNTRY\",\"mode\":\"subdomains\",\"include_web_authority\":false,\"include_traffic\":false,\"include_keywords\":false,\"include_keywords_difficulty\":false,\"include_keywords_ranking\":false,\"include_serp\":false,\"include_backlinks\":true,\"include_broken_links\":true,\"include_competitors\":false,\"include_top_websites\":false,\"category_top_websites\":\"all\",\"country_top_websites\":\"worldwide\"}"
    ;;
  keyword_ideas)
    KW="${KEYWORD:?keyword_ideas preset requires a keyword as 4th argument}"
    INPUT="{\"keyword\":\"$KW\",\"url\":\"$DOMAIN\",\"country\":\"$COUNTRY\",\"mode\":\"subdomains\",\"include_web_authority\":true,\"include_traffic\":true,\"include_keywords\":true,\"include_keywords_difficulty\":true,\"include_keywords_ranking\":false,\"include_serp\":false,\"include_backlinks\":false,\"include_broken_links\":false,\"include_competitors\":false,\"include_top_websites\":false,\"category_top_websites\":\"all\",\"country_top_websites\":\"worldwide\"}"
    ;;
  *)
    echo "Unknown preset: $PRESET (available: full, authority, traffic, keywords, competitors, backlinks, keyword_ideas)" >&2; exit 1;;
esac

# Start synchronous run (waits up to 300s)
# Pipe directly to avoid shell variable mangling special chars in large JSON
TMPFILE=$(mktemp)
HTTP_CODE=$(curl -s -w "%{http_code}" --max-time 300 \
  "$API/acts/$ACTOR/run-sync-get-dataset-items?token=$TOKEN&timeout=120" \
  -X POST \
  -H "Content-Type: application/json" \
  -d "$INPUT" \
  -o "$TMPFILE")

if [[ $? -ne 0 ]]; then
  echo "✗ Apify request failed (curl error)" >&2
  rm -f "$TMPFILE"
  exit 1
fi

if [[ "$HTTP_CODE" != "200" && "$HTTP_CODE" != "201" ]]; then
  echo "✗ Apify returned HTTP $HTTP_CODE" >&2
  cat "$TMPFILE" >&2
  rm -f "$TMPFILE"
  exit 1
fi

# Validate JSON and format output
if python3 -c "import sys,json; d=json.load(open('$TMPFILE')); sys.exit(0 if isinstance(d,list) else 1)" 2>/dev/null; then
  python3 -m json.tool "$TMPFILE" > "$OUTPUT"
  COUNT=$(python3 -c "import json; print(len(json.load(open('$TMPFILE'))))" 2>/dev/null || echo "?")
  echo "✓ Saved to $OUTPUT ($COUNT results)" >&2
else
  cp "$TMPFILE" "$OUTPUT"
  echo "⚠ Non-array response saved to $OUTPUT" >&2
fi
rm -f "$TMPFILE"
