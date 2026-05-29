#!/bin/bash
# SEO Agent: pa11y accessibility audit wrapper
# Usage: ./run-accessibility.sh <url> [output-file]
# Returns: Accessibility issues that impact SEO rankings
#
# Installed: PUPPETEER_SKIP_DOWNLOAD=true npm i -g pa11y (v9+)
# Docs: https://github.com/pa11y/pa11y
# Note: Uses system Chrome. Set PUPPETEER_EXECUTABLE_PATH if needed.

set -euo pipefail

URL="${1:?Usage: run-accessibility.sh <url> [output-file]}"
OUTPUT="${2:-/tmp/seo-accessibility.json}"

# Find a Chromium-based browser
CHROME_PATH="${PUPPETEER_EXECUTABLE_PATH:-}"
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
  echo "ERROR: No Chromium-based browser found."
  exit 1
fi

echo "=== Accessibility Audit: ${URL} ==="
echo "Standard: WCAG2AA"
echo "Browser: ${CHROME_PATH}"

# Create temp config file for pa11y
PA11Y_CONFIG=$(mktemp /tmp/pa11y-config-XXXX.json)
cat > "$PA11Y_CONFIG" <<CONF
{
  "standard": "WCAG2AA",
  "chromeLaunchConfig": {
    "executablePath": "${CHROME_PATH}",
    "args": ["--no-sandbox", "--headless=new"]
  }
}
CONF

pa11y "$URL" \
  --config "$PA11Y_CONFIG" \
  --reporter json \
  > "$OUTPUT" 2>/dev/null || true

rm -f "$PA11Y_CONFIG"

# Parse results
python3 -c "
import json, sys
try:
    data = json.load(open('${OUTPUT}'))
    issues = data if isinstance(data, list) else data.get('issues', [])
    errors = [i for i in issues if i.get('type') == 'error']
    warnings = [i for i in issues if i.get('type') == 'warning']
    notices = [i for i in issues if i.get('type') == 'notice']
    
    print(f'=== ACCESSIBILITY SCORES ===')
    print(f'Errors: {len(errors)}')
    print(f'Warnings: {len(warnings)}')
    print(f'Notices: {len(notices)}')
    print()
    
    if errors:
        print('=== ERRORS (Critical for SEO) ===')
        for e in errors[:10]:
            print(f'❌ {e.get(\"message\", \"\")}')
            print(f'   Selector: {e.get(\"selector\", \"\")}')
            print(f'   Code: {e.get(\"code\", \"\")}')
            print()
    
    if warnings:
        print('=== WARNINGS ===')
        for w in warnings[:5]:
            print(f'⚠️  {w.get(\"message\", \"\")}')
            print()
except Exception as e:
    print(f'Parse error: {e}')
    print('Raw output:')
    print(open('${OUTPUT}').read()[:500])
"

echo "Full report: ${OUTPUT}"
