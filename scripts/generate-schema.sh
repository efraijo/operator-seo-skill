#!/bin/zsh
# generate-schema.sh — Generate product page JSON-LD schema stack
# Usage: ./generate-schema.sh --product "Name" --brand "Brand" --price 29.99 [options]
# Output: JSON-LD blocks for Product, Offer, FAQ, Breadcrumb (ready to paste)
# Requires: python3
set -euo pipefail

# Defaults
PRODUCT_NAME=""
BRAND_NAME=""
PRICE=""
CURRENCY="USD"
DESCRIPTION=""
URL=""
IMAGE_URL=""
SKU=""
AVAILABILITY="InStock"
CATEGORY=""
RATING=""
REVIEW_COUNT=""
FAQS=""
BREADCRUMBS=""
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --product) PRODUCT_NAME="$2"; shift 2;;
    --brand) BRAND_NAME="$2"; shift 2;;
    --price) PRICE="$2"; shift 2;;
    --currency) CURRENCY="$2"; shift 2;;
    --description) DESCRIPTION="$2"; shift 2;;
    --url) URL="$2"; shift 2;;
    --image) IMAGE_URL="$2"; shift 2;;
    --sku) SKU="$2"; shift 2;;
    --availability) AVAILABILITY="$2"; shift 2;;
    --category) CATEGORY="$2"; shift 2;;
    --rating) RATING="$2"; shift 2;;
    --review-count) REVIEW_COUNT="$2"; shift 2;;
    --faqs) FAQS="$2"; shift 2;;       # JSON file with [{q,a},...] or "q1|a1;;q2|a2"
    --breadcrumbs) BREADCRUMBS="$2"; shift 2;; # "Home>/;Category>/category/;Product"
    --output) OUTPUT="$2"; shift 2;;
    *) echo "Unknown option: $1" >&2; shift;;
  esac
done

[[ -z "$PRODUCT_NAME" ]] && { echo "Usage: generate-schema.sh --product \"Name\" --brand \"Brand\" --price 29.99 [options]" >&2; exit 1; }

echo "→ generate-schema: $PRODUCT_NAME by $BRAND_NAME (\$$PRICE $CURRENCY)" >&2

python3 -c "
import json, sys
from datetime import datetime

product = '$PRODUCT_NAME'
brand = '$BRAND_NAME'
price = '$PRICE'
currency = '$CURRENCY'
description = '$DESCRIPTION'
url = '$URL'
image_url = '$IMAGE_URL'
sku = '$SKU'
availability = '$AVAILABILITY'
category = '$CATEGORY'
rating = '$RATING'
review_count = '$REVIEW_COUNT'
faqs_input = '''$FAQS'''
breadcrumbs_input = '$BREADCRUMBS'

schemas = []

# 1. Product + Offer schema
product_schema = {
    '@context': 'https://schema.org',
    '@type': 'Product',
    'name': product,
    'description': description or f'{product} by {brand}',
}
if brand:
    product_schema['brand'] = {'@type': 'Brand', 'name': brand}
if image_url:
    product_schema['image'] = image_url
if sku:
    product_schema['sku'] = sku
if category:
    product_schema['category'] = category
if url:
    product_schema['url'] = url

# Offer
if price:
    product_schema['offers'] = {
        '@type': 'Offer',
        'price': price,
        'priceCurrency': currency,
        'availability': f'https://schema.org/{availability}',
        'url': url or '',
    }

# AggregateRating
if rating and review_count:
    product_schema['aggregateRating'] = {
        '@type': 'AggregateRating',
        'ratingValue': rating,
        'reviewCount': review_count,
        'bestRating': '5',
        'worstRating': '1',
    }

schemas.append(('Product + Offer', product_schema))

# 2. FAQ schema (if FAQs provided)
faq_items = []
if faqs_input.strip():
    # Try JSON file first
    try:
        faq_items = json.loads(faqs_input)
    except:
        # Parse \"q1|a1;;q2|a2\" format
        for pair in faqs_input.split(';;'):
            parts = pair.split('|', 1)
            if len(parts) == 2:
                faq_items.append({'q': parts[0].strip(), 'a': parts[1].strip()})

if faq_items:
    faq_schema = {
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        'mainEntity': [
            {
                '@type': 'Question',
                'name': faq['q'],
                'acceptedAnswer': {
                    '@type': 'Answer',
                    'text': faq['a']
                }
            }
            for faq in faq_items
        ]
    }
    schemas.append(('FAQ', faq_schema))

# 3. Breadcrumb schema (if breadcrumbs provided)
if breadcrumbs_input.strip():
    crumbs = breadcrumbs_input.split(';')
    breadcrumb_items = []
    for i, crumb in enumerate(crumbs):
        parts = crumb.split('>', 1)
        name = parts[0].strip()
        item_url = parts[1].strip() if len(parts) > 1 else ''
        entry = {
            '@type': 'ListItem',
            'position': i + 1,
            'name': name,
        }
        if item_url:
            entry['item'] = url.rstrip('/').rsplit('/', 1)[0] + item_url if url and not item_url.startswith('http') else item_url
        breadcrumb_items.append(entry)

    breadcrumb_schema = {
        '@context': 'https://schema.org',
        '@type': 'BreadcrumbList',
        'itemListElement': breadcrumb_items
    }
    schemas.append(('Breadcrumb', breadcrumb_schema))

# Output
print('<!-- Product Page Schema Stack -->')
print(f'<!-- Generated: {datetime.now().strftime(\"%Y-%m-%d %H:%M\")} -->')
print(f'<!-- Product: {product} by {brand} -->')
print()
for name, schema in schemas:
    print(f'<!-- {name} Schema -->')
    print('<script type=\"application/ld+json\">')
    print(json.dumps(schema, indent=2))
    print('</script>')
    print()

# Validation summary
print('<!-- Schema Validation Checklist:')
print(f'  [x] Product schema — name, brand, description')
if price:
    print(f'  [x] Offer schema — price: \${price} {currency}, availability: {availability}')
else:
    print(f'  [ ] Offer schema — MISSING (add --price)')
if rating and review_count:
    print(f'  [x] AggregateRating — {rating}/5 ({review_count} reviews)')
else:
    print(f'  [ ] AggregateRating — MISSING (add --rating and --review-count)')
if faq_items:
    print(f'  [x] FAQ schema — {len(faq_items)} questions')
else:
    print(f'  [ ] FAQ schema — MISSING (add --faqs)')
if breadcrumbs_input:
    print(f'  [x] Breadcrumb schema — {len(breadcrumbs_input.split(\";\"))} levels')
else:
    print(f'  [ ] Breadcrumb schema — MISSING (add --breadcrumbs)')
print('  [ ] Validate at https://search.google.com/test/rich-results')
print('-->')
" > "$OUTPUT"

echo "✓ Schema stack generated" >&2
[[ "$OUTPUT" != "/dev/stdout" ]] && echo "  Saved to $OUTPUT" >&2
