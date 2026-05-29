#!/bin/bash
# SEO Agent: Broken link checker wrapper
# Usage: ./run-broken-links.sh <url> [output-file]
# Returns: List of broken links with status codes
#
# Installed: npm i -g broken-link-checker (v0.7+)
# Docs: https://github.com/stevenvachon/broken-link-checker

set -euo pipefail

URL="${1:?Usage: run-broken-links.sh <url> [output-file]}"
OUTPUT="${2:-/tmp/seo-broken-links.txt}"

echo "=== Broken Link Check: ${URL} ==="
echo "Scanning (recursive, max depth 2)..."

npx blc "$URL" \
  --recursive \
  --ordered \
  --exclude-external \
  --filter-level 1 \
  2>&1 | tee "$OUTPUT"

echo ""
echo "=== SUMMARY ==="
BROKEN=$(grep -c "BROKEN" "$OUTPUT" 2>/dev/null || echo "0")
TOTAL=$(grep -c "├──\|└──" "$OUTPUT" 2>/dev/null || echo "0")
echo "Total links checked: ${TOTAL}"
echo "Broken links found: ${BROKEN}"
echo "Full output: ${OUTPUT}"
