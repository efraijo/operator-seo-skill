#!/bin/zsh
# run-apify-moz.sh — Apify Moz scraper
# Usage: ./run-apify-moz.sh {domain1} [domain2] ... [--preset authority] [--output file]
# Presets: authority (default) | full
# Official schema: https://apify.com/radeance/moz-scraper (assumed)
set -euo pipefail

DOMAINS=()
PRESET="authority"
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --preset) PRESET="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    *) DOMAINS+=("$1"); shift;;
  esac
done

[[ ${#DOMAINS[@]} -eq 0 ]] && { echo "Usage: run-apify-moz.sh domain1 [domain2...] [--preset authority] [--output file]" >&2; exit 1; }

# Load API token
if [[ -z "${APIFY_API_TOKEN:-}" ]]; then
  ENV_FILE="${SEO_ENV_FILE:-${HOME}/.config/seo-skill/.env}"
  [[ -f "$ENV_FILE" ]] && source "$ENV_FILE"
fi
TOKEN="${APIFY_API_TOKEN:?APIFY_API_TOKEN not set}"

# NOTE: Actor ID TBD — update when confirmed
ACTOR="radeance~moz-scraper"
API="https://api.apify.com/v2"

URLS_JSON=$(printf '%s\n' "${DOMAINS[@]}" | python3 -c "
import sys, json
domains = [l.strip() for l in sys.stdin if l.strip()]
print(json.dumps(domains))
")

echo "→ Apify Moz: ${DOMAINS[*]} (preset=$PRESET)" >&2

# Official schema fields:
#   urls[], include_authority, include_history
case "$PRESET" in
  authority)
    INPUT="{\"urls\":$URLS_JSON,\"include_authority\":true,\"include_history\":false}"
    ;;
  full)
    INPUT="{\"urls\":$URLS_JSON,\"include_authority\":true,\"include_history\":true}"
    ;;
  *)
    echo "Unknown preset: $PRESET (use: authority, full)" >&2; exit 1;;
esac

TMPFILE=$(mktemp)
HTTP_CODE=$(curl -s -w "%{http_code}" --max-time 300 \
  "$API/acts/$ACTOR/run-sync-get-dataset-items?token=$TOKEN&timeout=120" \
  -X POST \
  -H "Content-Type: application/json" \
  -d "$INPUT" \
  -o "$TMPFILE")

if [[ $? -ne 0 ]]; then
  echo "✗ Apify Moz request failed (curl error)" >&2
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
