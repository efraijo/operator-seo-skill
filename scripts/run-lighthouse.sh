#!/bin/bash
# SEO Agent: Lighthouse audit wrapper
# Usage: ./run-lighthouse.sh <url> [output-dir] [--strategy desktop|mobile]
# Returns: JSON report with performance, SEO, accessibility, best-practices scores
#
# Installed: npm i -g lighthouse (v13+)
# Docs: https://github.com/GoogleChrome/lighthouse

set -euo pipefail

URL="${1:?Usage: run-lighthouse.sh <url> [output-dir] [--strategy desktop|mobile]}"
OUTPUT_DIR="${2:-/tmp/seo-lighthouse}"

# Parse optional --strategy flag from any position
STRATEGY="desktop"
for arg in "$@"; do
  case "$arg" in
    --strategy) NEXT_IS_STRATEGY=1;;
    desktop|mobile) [[ "${NEXT_IS_STRATEGY:-}" == "1" ]] && STRATEGY="$arg" && unset NEXT_IS_STRATEGY;;
  esac
done

mkdir -p "$OUTPUT_DIR"

TIMESTAMP=$(date +%Y%m%d-%H%M%S)
DOMAIN=$(echo "$URL" | sed 's|https\?://||;s|/.*||')
REPORT_JSON="${OUTPUT_DIR}/${DOMAIN}-${TIMESTAMP}.json"
REPORT_HTML="${OUTPUT_DIR}/${DOMAIN}-${TIMESTAMP}.html"

echo "=== Lighthouse Audit (${STRATEGY}): ${URL} ==="
echo "Output: ${OUTPUT_DIR}"

# Find a Chromium-based browser
CHROME_PATH="${CHROME_PATH:-}"
if [ -z "$CHROME_PATH" ]; then
  for candidate in \
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" \
    "/Applications/Chromium.app/Contents/MacOS/Chromium" \
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"; do
    if [ -f "$candidate" ]; then
      CHROME_PATH="$candidate"
      break
    fi
  done
fi

if [ -z "$CHROME_PATH" ]; then
  echo "ERROR: No Chromium-based browser found. Install Chrome or Brave."
  exit 1
fi

echo "Using browser: ${CHROME_PATH}"

# Build strategy-specific flags
STRATEGY_FLAGS=""
if [ "$STRATEGY" = "mobile" ]; then
  STRATEGY_FLAGS="--emulated-form-factor=mobile --screenEmulation.mobile --throttling.cpuSlowdownMultiplier=4"
else
  STRATEGY_FLAGS="--emulated-form-factor=desktop --screenEmulation.disabled --throttling.cpuSlowdownMultiplier=1"
fi

CHROME_PATH="$CHROME_PATH" lighthouse "$URL" \
  --output=json,html \
  --output-path="${OUTPUT_DIR}/${DOMAIN}-${STRATEGY}-${TIMESTAMP}" \
  --chrome-flags="--headless=new --no-sandbox --disable-gpu" \
  --only-categories=performance,seo,accessibility,best-practices \
  $STRATEGY_FLAGS \
  --no-enable-error-reporting 2>&1 | tail -5

# Find the actual report file (Lighthouse names files based on URL + timestamp)
REPORT_JSON=$(find "$OUTPUT_DIR" -name "*.report.json" -type f 2>/dev/null | sort -r | head -1)
REPORT_HTML=$(find "$OUTPUT_DIR" -name "*.report.html" -type f 2>/dev/null | sort -r | head -1)

# Extract key scores from JSON
if [ -n "$REPORT_JSON" ] && [ -f "$REPORT_JSON" ]; then
  python3 -c "
import json
d = json.load(open('${REPORT_JSON}'))
cats = d.get('categories', {})
print('=== LIGHTHOUSE SCORES ===')
for key in ['performance', 'seo', 'accessibility', 'best-practices']:
    cat = cats.get(key, {})
    score = cat.get('score', 'N/A')
    score_pct = int(score * 100) if isinstance(score, (int, float)) else 'N/A'
    print(f'{cat.get(\"title\", key)}: {score_pct}/100')

# Extract CWV
audits = d.get('audits', {})
print()
print('=== CORE WEB VITALS ===')
for key in ['largest-contentful-paint', 'cumulative-layout-shift', 'total-blocking-time', 'speed-index', 'first-contentful-paint', 'interactive']:
    a = audits.get(key, {})
    if a:
        print(f'{a.get(\"title\", key)}: {a.get(\"displayValue\", \"N/A\")} (score: {a.get(\"score\", \"N/A\")})')

# Extract SEO audit failures
print()
print('=== SEO AUDIT FAILURES ===')
for key, audit in audits.items():
    if audit.get('score') == 0 and key in [a.get('id','') for a in cats.get('seo',{}).get('auditRefs',[])]:
        print(f'❌ {audit.get(\"title\",key)}: {audit.get(\"description\",\"\")[:100]}')
"
  echo ""
  echo "Full report: ${REPORT_JSON}"
  echo "HTML report: ${REPORT_HTML}"
else
  echo "ERROR: Lighthouse report not generated"
  exit 1
fi
