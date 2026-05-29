#!/bin/zsh
# run-pagespeed.sh — Google PageSpeed Insights API
# Usage: ./run-pagespeed.sh "https://example.com" [--strategy mobile|desktop] [--output file]
# Set GOOGLE_API_KEY env var for higher quota (free tier: 25K/day with key, 0/day without)
# Docs: https://developers.google.com/speed/docs/insights/v5/get-started
set -euo pipefail

URL=""
STRATEGY="mobile"
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --strategy) STRATEGY="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    *) URL="$1"; shift;;
  esac
done

[[ -z "$URL" ]] && { echo "Usage: run-pagespeed.sh \"https://example.com\" [--strategy mobile|desktop] [--output file]" >&2; exit 1; }

# Load API key if available
if [[ -z "${GOOGLE_API_KEY:-}" ]]; then
  ENV_FILE="${SEO_ENV_FILE:-${HOME}/.config/seo-skill/.env}"
  [[ -f "$ENV_FILE" ]] && source "$ENV_FILE"
fi

API="https://www.googleapis.com/pagespeedonline/v5/runPagespeed"
ENCODED_URL=$(python3 -c "import urllib.parse; print(urllib.parse.quote('$URL', safe=''))")
CATEGORIES="category=PERFORMANCE&category=SEO&category=ACCESSIBILITY&category=BEST_PRACTICES"
FULL_URL="$API?url=$ENCODED_URL&strategy=$STRATEGY&$CATEGORIES"

if [[ -n "${GOOGLE_API_KEY:-}" ]]; then
  FULL_URL="$FULL_URL&key=$GOOGLE_API_KEY"
  echo "→ PageSpeed Insights: $URL (strategy=$STRATEGY, with API key)" >&2
else
  echo "→ PageSpeed Insights: $URL (strategy=$STRATEGY, no API key — may hit quota)" >&2
fi

# Pipe curl output directly to python to avoid shell quoting issues
curl -s --max-time 120 "$FULL_URL" | python3 -c "
import json, sys

data = json.load(sys.stdin)

# Check for error
if 'error' in data:
    print(json.dumps({'error': data['error'].get('message', str(data['error']))}, indent=2))
    sys.exit(1)

result = {}

# Field data (real Chrome users — CrUX)
crux = data.get('loadingExperience', {}).get('metrics', {})
if crux:
    result['field_data'] = {}
    metric_map = {
        'LARGEST_CONTENTFUL_PAINT_MS': 'lcp_ms',
        'FIRST_CONTENTFUL_PAINT_MS': 'fcp_ms',
        'CUMULATIVE_LAYOUT_SHIFT_SCORE': 'cls',
        'INTERACTION_TO_NEXT_PAINT': 'inp_ms',
        'EXPERIMENTAL_TIME_TO_FIRST_BYTE': 'ttfb_ms',
    }
    for key, name in metric_map.items():
        if key in crux:
            p75 = crux[key].get('percentile', crux[key].get('distributions', [{}]))
            cat = crux[key].get('category', 'N/A')
            result['field_data'][name] = {'p75': p75, 'rating': cat}

# Lab data (Lighthouse synthetic)
audits = data.get('lighthouseResult', {}).get('audits', {})
lab_metrics = {
    'first-contentful-paint': 'fcp',
    'largest-contentful-paint': 'lcp',
    'cumulative-layout-shift': 'cls',
    'total-blocking-time': 'tbt',
    'speed-index': 'si',
    'interactive': 'tti',
}
result['lab_data'] = {}
for audit_key, name in lab_metrics.items():
    if audit_key in audits:
        result['lab_data'][name] = {
            'value': audits[audit_key].get('numericValue'),
            'display': audits[audit_key].get('displayValue', ''),
            'score': audits[audit_key].get('score'),
        }

# Category scores
categories = data.get('lighthouseResult', {}).get('categories', {})
result['scores'] = {}
for cat_key, cat_data in categories.items():
    result['scores'][cat_key] = round((cat_data.get('score', 0) or 0) * 100)

# Opportunities (performance improvements)
result['opportunities'] = []
for key, audit in audits.items():
    if audit.get('details', {}).get('type') == 'opportunity' and audit.get('numericValue', 0) > 0:
        result['opportunities'].append({
            'title': audit.get('title', key),
            'savings_ms': round(audit.get('numericValue', 0)),
            'description': audit.get('description', '')[:200],
        })
result['opportunities'].sort(key=lambda x: x['savings_ms'], reverse=True)
result['opportunities'] = result['opportunities'][:10]

result['url'] = data.get('id', '')
result['strategy'] = '$STRATEGY'

print(json.dumps(result, indent=2))
" > "$OUTPUT"

echo "✓ Saved to $OUTPUT" >&2
