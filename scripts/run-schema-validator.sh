#!/bin/zsh
# run-schema-validator.sh — Extract and validate JSON-LD structured data from a URL
# Usage: ./run-schema-validator.sh "https://example.com" [--output file]
# No external dependencies beyond: pip3 install requests beautifulsoup4
set -euo pipefail

URL=""
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --output) OUTPUT="$2"; shift 2;;
    *) URL="$1"; shift;;
  esac
done

[[ -z "$URL" ]] && { echo "Usage: run-schema-validator.sh \"https://example.com\" [--output file]" >&2; exit 1; }

echo "→ Schema Validator: $URL" >&2

export _SCHEMA_URL="$URL"

python3 << 'PYEOF' > "$OUTPUT"
import requests, json, sys, os, re
from bs4 import BeautifulSoup

url = os.environ['_SCHEMA_URL']
headers = {'User-Agent': 'Mozilla/5.0 (compatible; SchemaValidator/1.0)'}

try:
    resp = requests.get(url, headers=headers, timeout=15, allow_redirects=True)
    resp.raise_for_status()
except Exception as e:
    print(json.dumps({'error': str(e), 'url': url}))
    sys.exit(1)

soup = BeautifulSoup(resp.text, 'html.parser')
result = {'url': url, 'schemas': [], 'issues': [], 'summary': {}}

# Required properties per common schema type
REQUIRED_PROPS = {
    'Product': ['name', 'image', 'description', 'offers'],
    'Organization': ['name', 'url'],
    'WebSite': ['name', 'url'],
    'WebPage': ['name'],
    'Article': ['headline', 'author', 'datePublished', 'image'],
    'BlogPosting': ['headline', 'author', 'datePublished', 'image'],
    'BreadcrumbList': ['itemListElement'],
    'FAQPage': ['mainEntity'],
    'HowTo': ['name', 'step'],
    'LocalBusiness': ['name', 'address', 'telephone'],
    'Review': ['itemReviewed', 'reviewRating', 'author'],
    'AggregateRating': ['ratingValue', 'reviewCount'],
    'Offer': ['price', 'priceCurrency', 'availability'],
    'ImageObject': ['url'],
    'VideoObject': ['name', 'description', 'thumbnailUrl', 'uploadDate'],
}

# Rich Results eligible types
RICH_RESULTS_TYPES = {
    'Product', 'Article', 'BlogPosting', 'FAQPage', 'HowTo',
    'BreadcrumbList', 'Review', 'AggregateRating', 'LocalBusiness',
    'Recipe', 'Event', 'VideoObject', 'Course', 'JobPosting',
}

def validate_schema(data, depth=0):
    schemas = []
    if isinstance(data, dict):
        schema_type = data.get('@type')
        if schema_type:
            # Handle array types like ["Product", "IndividualProduct"]
            if isinstance(schema_type, list):
                schema_type = schema_type[0]

            schema_info = {
                'type': schema_type,
                'properties': list(data.keys()),
                'property_count': len([k for k in data.keys() if not k.startswith('@')]),
                'valid': True,
                'errors': [],
                'warnings': [],
                'rich_results_eligible': schema_type in RICH_RESULTS_TYPES,
            }

            # Check required properties
            required = REQUIRED_PROPS.get(schema_type, [])
            for prop in required:
                if prop not in data or data[prop] is None or data[prop] == '':
                    schema_info['errors'].append(f"Missing required property: {prop}")
                    schema_info['valid'] = False

            # Check for empty values
            for key, value in data.items():
                if key.startswith('@'):
                    continue
                if value is None or value == '' or value == []:
                    schema_info['warnings'].append(f"Empty value for: {key}")

            # Product-specific checks
            if schema_type == 'Product':
                offers = data.get('offers', {})
                if isinstance(offers, dict):
                    if not offers.get('price') and not offers.get('lowPrice'):
                        schema_info['errors'].append("Product offer missing price or lowPrice")
                    if not offers.get('availability'):
                        schema_info['warnings'].append("Product offer missing availability")
                elif isinstance(offers, list):
                    for i, offer in enumerate(offers):
                        if not offer.get('price') and not offer.get('lowPrice'):
                            schema_info['errors'].append(f"Offer [{i}] missing price")

            # Article-specific checks
            if schema_type in ('Article', 'BlogPosting'):
                if not data.get('dateModified'):
                    schema_info['warnings'].append("Missing dateModified (recommended)")
                if not data.get('publisher'):
                    schema_info['warnings'].append("Missing publisher (recommended)")

            schemas.append(schema_info)

        # Recurse into nested objects
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                schemas.extend(validate_schema(value, depth + 1))

    elif isinstance(data, list):
        for item in data:
            schemas.extend(validate_schema(item, depth + 1))

    return schemas

# Extract and validate JSON-LD
all_schemas = []
raw_scripts = []
for script in soup.find_all('script', type='application/ld+json'):
    try:
        raw = script.string.strip()
        raw_scripts.append(raw[:500])
        data = json.loads(raw)

        # Handle @graph pattern
        if isinstance(data, dict) and '@graph' in data:
            for item in data['@graph']:
                all_schemas.extend(validate_schema(item))
        else:
            all_schemas.extend(validate_schema(data))
    except (json.JSONDecodeError, TypeError, AttributeError) as e:
        result['issues'].append(f"Invalid JSON-LD: {str(e)[:200]}")

# Also check for microdata
microdata_items = soup.find_all(attrs={'itemtype': True})
for item in microdata_items:
    itemtype = item.get('itemtype', '').split('/')[-1]
    if itemtype:
        result['issues'].append(f"Found microdata ({itemtype}) — consider migrating to JSON-LD for better Google support")

result['schemas'] = all_schemas
result['schemas_found'] = len(all_schemas)
result['json_ld_scripts'] = len(raw_scripts)

# Rich results eligibility
eligible = [s for s in all_schemas if s.get('rich_results_eligible')]
result['rich_results_eligible'] = len(eligible) > 0
result['rich_results_types'] = [s['type'] for s in eligible]

# Valid/invalid counts
result['summary'] = {
    'total_schemas': len(all_schemas),
    'valid': len([s for s in all_schemas if s['valid']]),
    'invalid': len([s for s in all_schemas if not s['valid']]),
    'with_warnings': len([s for s in all_schemas if s.get('warnings')]),
    'rich_results_eligible': len(eligible),
    'types_found': list(set(s['type'] for s in all_schemas)),
}

# Stderr summary
print(f"\n  Schemas found: {len(all_schemas)}", file=sys.stderr)
for s in all_schemas:
    status = "✅" if s['valid'] else "❌"
    rich = " [Rich Results]" if s['rich_results_eligible'] else ""
    print(f"    {status} {s['type']} ({s['property_count']} props){rich}", file=sys.stderr)
    for err in s['errors']:
        print(f"       ❌ {err}", file=sys.stderr)
    for warn in s['warnings']:
        print(f"       ⚠️  {warn}", file=sys.stderr)

if not all_schemas:
    print("  ⚠️  No structured data found!", file=sys.stderr)

print(json.dumps(result, indent=2, default=str))
PYEOF

echo "✓ Saved to $OUTPUT" >&2
