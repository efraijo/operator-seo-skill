#!/bin/bash
# estimate-revenue.sh — Project revenue impact from content cluster keyword volumes
# Usage: ./estimate-revenue.sh <cluster-plan.md> <product-price> [cvr%] [ctr-position]
#
# Reads a cluster plan markdown file, extracts keyword volumes, 
# applies organic CTR curves and conversion rates to estimate monthly revenue.
#
# Args:
#   cluster-plan.md   — Markdown file with keyword volumes (format: "X.XK/mo" or "XXX/mo")
#   product-price     — Product price in dollars (e.g., 5.99)
#   cvr%              — Conversion rate percentage (default: 2.0 for e-commerce)
#   ctr-position      — Average expected SERP position (default: 5)
#
# CTR Curve (Google 2025 averages):
#   Position 1: 39.8%, 2: 18.7%, 3: 10.2%, 4: 7.2%, 5: 5.1%
#   Position 6: 4.4%, 7: 3.0%, 8: 2.1%, 9: 1.5%, 10: 1.0%
#
# Industry CVR Benchmarks:
#   General e-commerce:     2.5-3.5%
#   THC/cannabis:           1.5-2.5% (higher regulation friction)
#   Health supplements:     2.0-3.0%
#   SaaS/software:          3.0-5.0%

set -euo pipefail

CLUSTER_FILE="${1:?Usage: estimate-revenue.sh <cluster-plan.md> <product-price> [cvr%] [ctr-position]}"
PRODUCT_PRICE="${2:?Product price required (e.g., 5.99)}"
CVR="${3:-2.0}"
AVG_POSITION="${4:-5}"

if [[ ! -f "$CLUSTER_FILE" ]]; then
  echo "ERROR: File not found: $CLUSTER_FILE" >&2
  exit 1
fi

echo "=== Revenue Projection ==="
echo "Cluster plan: $CLUSTER_FILE"
echo "Product price: \$$PRODUCT_PRICE"
echo "Conversion rate: ${CVR}%"
echo "Target avg SERP position: $AVG_POSITION"
echo ""

python3 -c "
import re, sys

# CTR curve by position (Google 2025)
CTR = {1: 39.8, 2: 18.7, 3: 10.2, 4: 7.2, 5: 5.1,
       6: 4.4, 7: 3.0, 8: 2.1, 9: 1.5, 10: 1.0}

cluster_file = '$CLUSTER_FILE'
price = float('$PRODUCT_PRICE')
cvr = float('$CVR') / 100
position = int('$AVG_POSITION')
ctr = CTR.get(position, 1.0) / 100

with open(cluster_file) as f:
    content = f.read()

# Extract volumes: match patterns like '2.4K/mo', '480/mo', '1.8K/mo'
volumes = re.findall(r'([\d.]+)K?/mo', content)
total_volume = 0
article_count = 0
for v in volumes:
    val = float(v)
    # Check if this was a K value by looking at original match
    pass

# More precise extraction
vol_matches = re.findall(r'([\d.]+)(K)?/mo', content)
total_volume = 0
article_count = 0
for val, k_suffix in vol_matches:
    num = float(val)
    if k_suffix:
        num *= 1000
    total_volume += num
    article_count += 1

monthly_traffic = total_volume * ctr
monthly_conversions = monthly_traffic * cvr
monthly_revenue = monthly_conversions * price
annual_revenue = monthly_revenue * 12

# Ramp-up projection (content takes 3-6 months to rank)
month3_traffic = total_volume * 0.15 * ctr  # 15% of potential at month 3
month6_traffic = total_volume * 0.45 * ctr  # 45% at month 6
month12_traffic = total_volume * 0.85 * ctr # 85% at month 12

print(f'=== KEYWORD VOLUME SUMMARY ===')
print(f'Articles found: {article_count}')
print(f'Combined monthly search volume: {total_volume:,.0f}')
print(f'')
print(f'=== ASSUMPTIONS ===')
print(f'Avg SERP position: #{position} (CTR: {ctr*100:.1f}%)')
print(f'Conversion rate: {cvr*100:.1f}%')
print(f'Product price / AOV: \${price:.2f}')
print(f'')
print(f'=== STEADY-STATE PROJECTION (Month 12+) ===')
print(f'Monthly organic traffic: {monthly_traffic:,.0f} visits')
print(f'Monthly conversions: {monthly_conversions:,.0f} orders')
print(f'Monthly revenue impact: \${monthly_revenue:,.0f}')
print(f'Annual revenue impact: \${annual_revenue:,.0f}')
print(f'')
print(f'=== RAMP-UP PROJECTION ===')
print(f'Month 3:  {month3_traffic:,.0f} visits → \${month3_traffic * cvr * price:,.0f}/mo')
print(f'Month 6:  {month6_traffic:,.0f} visits → \${month6_traffic * cvr * price:,.0f}/mo')
print(f'Month 12: {month12_traffic:,.0f} visits → \${month12_traffic * cvr * price:,.0f}/mo')
print(f'')
print(f'=== FOR REPORT ===')
print(f'\"If the 15-article content cluster achieves position #{position} avg,')
print(f' projected steady-state traffic = {monthly_traffic:,.0f}/mo,')
print(f' yielding ~\${monthly_revenue:,.0f}/mo at {cvr*100:.1f}% CVR and \${price:.2f} AOV.\"')
" 
