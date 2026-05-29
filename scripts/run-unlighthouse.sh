#!/bin/bash
# SEO Agent: Unlighthouse full-site Lighthouse audit wrapper
# Usage: ./run-unlighthouse.sh <url> [output-dir]
# Returns: Lighthouse audit across ALL pages of a site (not just one)
#
# Installed: PUPPETEER_SKIP_DOWNLOAD=true npm i -g unlighthouse (v0.17+)
# Docs: https://unlighthouse.dev/
# Note: Uses system Chrome via PUPPETEER_EXECUTABLE_PATH

set -euo pipefail

URL="${1:?Usage: run-unlighthouse.sh <url> [output-dir]}"
OUTPUT_DIR="${2:-/tmp/seo-unlighthouse}"
mkdir -p "$OUTPUT_DIR"

# Find system Chrome
CHROME_PATH="${PUPPETEER_EXECUTABLE_PATH:-}"
if [ -z "$CHROME_PATH" ]; then
  if [ -f "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ]; then
    CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
  elif [ -f "/Applications/Chromium.app/Contents/MacOS/Chromium" ]; then
    CHROME_PATH="/Applications/Chromium.app/Contents/MacOS/Chromium"
  fi
fi

echo "=== Unlighthouse Full-Site Audit: ${URL} ==="
echo "Output: ${OUTPUT_DIR}"
echo "This crawls and audits EVERY page — may take several minutes."

PUPPETEER_EXECUTABLE_PATH="$CHROME_PATH" unlighthouse-ci \
  --site "$URL" \
  --output-path "$OUTPUT_DIR" \
  --throttle \
  --samples 1 \
  --urls-limit 50 \
  2>&1 | tail -30

echo ""
echo "=== RESULTS ==="
if [ -d "$OUTPUT_DIR" ]; then
  # Parse the CI JSON report if available
  REPORT_FILE=$(find "$OUTPUT_DIR" -name "ci-result.json" -o -name "*.json" 2>/dev/null | head -1)
  if [ -n "$REPORT_FILE" ]; then
    python3 -c "
import json, sys
try:
    data = json.load(open('${REPORT_FILE}'))
    routes = data if isinstance(data, list) else data.get('routes', data.get('results', []))
    print(f'Pages audited: {len(routes)}')
    print()
    
    # Aggregate scores
    perf_scores = []
    seo_scores = []
    a11y_scores = []
    bp_scores = []
    
    for r in routes:
        cats = r.get('categories', r.get('report', {}).get('categories', {}))
        if isinstance(cats, dict):
            if 'performance' in cats: perf_scores.append(cats['performance'].get('score', 0))
            if 'seo' in cats: seo_scores.append(cats['seo'].get('score', 0))
            if 'accessibility' in cats: a11y_scores.append(cats['accessibility'].get('score', 0))
            if 'best-practices' in cats: bp_scores.append(cats['best-practices'].get('score', 0))
    
    def avg(scores):
        return int(sum(scores)/len(scores)*100) if scores else 'N/A'
    
    print('=== SITE-WIDE AVERAGES ===')
    print(f'Performance: {avg(perf_scores)}/100 ({len(perf_scores)} pages)')
    print(f'SEO: {avg(seo_scores)}/100 ({len(seo_scores)} pages)')
    print(f'Accessibility: {avg(a11y_scores)}/100 ({len(a11y_scores)} pages)')
    print(f'Best Practices: {avg(bp_scores)}/100 ({len(bp_scores)} pages)')
    
    # Worst pages
    if perf_scores:
        print()
        print('=== WORST PERFORMING PAGES ===')
        scored_routes = [(r, r.get('categories', r.get('report',{}).get('categories',{})).get('performance',{}).get('score',1)) for r in routes]
        scored_routes.sort(key=lambda x: x[1])
        for r, score in scored_routes[:5]:
            path = r.get('path', r.get('url', '?'))
            print(f'  {int(score*100)}/100 — {path}')
except Exception as e:
    print(f'Parse error: {e}')
"
  fi
  echo ""
  echo "Full report: ${OUTPUT_DIR}"
else
  echo "ERROR: Unlighthouse report not generated"
  exit 1
fi
