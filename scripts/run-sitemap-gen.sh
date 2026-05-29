#!/bin/bash
# SEO Agent: Sitemap generator wrapper
# Usage: ./run-sitemap-gen.sh <url> [output-file]
# Returns: Generated XML sitemap by crawling the site
#
# Installed: npm i -g sitemap-generator-cli (v7+)
# Docs: https://github.com/lgraubner/sitemap-generator-cli

set -euo pipefail

URL="${1:?Usage: run-sitemap-gen.sh <url> [output-file]}"
OUTPUT="${2:-/tmp/seo-sitemap-generated.xml}"

echo "=== Sitemap Generator: ${URL} ==="
echo "Crawling site to discover all pages..."

npx sitemap-generator "$URL" \
  --filepath "$OUTPUT" \
  --max-depth 4 \
  --verbose 2>&1 | tail -20

echo ""
echo "=== RESULTS ==="
if [ -f "$OUTPUT" ]; then
  URL_COUNT=$(grep -c '<loc>' "$OUTPUT" 2>/dev/null || echo "0")
  echo "URLs discovered: ${URL_COUNT}"
  echo "Sitemap saved: ${OUTPUT}"
  echo ""
  echo "=== SAMPLE URLs ==="
  grep '<loc>' "$OUTPUT" | head -20 | sed 's/.*<loc>//;s|</loc>||'
else
  echo "ERROR: Sitemap not generated"
  exit 1
fi
