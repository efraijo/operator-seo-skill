#!/bin/zsh
# run-seo-crawl.sh — Lightweight SEO crawler (Python, requests + BeautifulSoup)
# Extracts: title, H1, H2s, meta description, status code, canonical, schema types, word count
# Key output: duplicate_titles, duplicate_h1s, duplicate_descriptions → cannibalization detection
# Usage: ./run-seo-crawl.sh "https://example.com" [--max-pages 50] [--output file]
# No external dependencies beyond: pip3 install requests beautifulsoup4
set -euo pipefail

URL=""
MAX_PAGES=50
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --max-pages) MAX_PAGES="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    *) URL="$1"; shift;;
  esac
done

[[ -z "$URL" ]] && { echo "Usage: run-seo-crawl.sh \"https://example.com\" [--max-pages 50] [--output file]" >&2; exit 1; }

echo "→ SEO Crawl: $URL (max=$MAX_PAGES pages)" >&2

export _CRAWL_URL="$URL"
export _CRAWL_MAX="$MAX_PAGES"

python3 << 'PYEOF' > "$OUTPUT"
import requests, json, sys, os, time, re
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import defaultdict

start_url = os.environ['_CRAWL_URL']
max_pages = int(os.environ['_CRAWL_MAX'])
base_domain = urlparse(start_url).netloc

visited = set()
to_visit = [start_url]
pages = []
headers = {'User-Agent': 'Mozilla/5.0 (compatible; SEOCrawlBot/1.0)'}

def normalize_url(url):
    parsed = urlparse(url)
    return f"{parsed.scheme}://{parsed.netloc}{parsed.path}".rstrip('/')

def extract_page_data(url, resp):
    soup = BeautifulSoup(resp.text, 'html.parser')

    # Title
    title_tag = soup.find('title')
    title = title_tag.get_text(strip=True) if title_tag else None

    # H1
    h1_tags = soup.find_all('h1')
    h1s = [h.get_text(strip=True) for h in h1_tags]

    # H2s
    h2_tags = soup.find_all('h2')
    h2s = [h.get_text(strip=True) for h in h2_tags]

    # Meta description
    meta_desc = None
    meta_tag = soup.find('meta', attrs={'name': 'description'})
    if meta_tag:
        meta_desc = meta_tag.get('content', '').strip()

    # Canonical
    canonical = None
    link_canonical = soup.find('link', attrs={'rel': 'canonical'})
    if link_canonical:
        canonical = link_canonical.get('href', '').strip()

    # Schema.org types (JSON-LD)
    schema_types = []
    for script in soup.find_all('script', type='application/ld+json'):
        try:
            data = json.loads(script.string)
            if isinstance(data, dict) and '@type' in data:
                schema_types.append(data['@type'])
            elif isinstance(data, list):
                for item in data:
                    if isinstance(item, dict) and '@type' in item:
                        schema_types.append(item['@type'])
        except (json.JSONDecodeError, TypeError):
            pass

    # Word count (visible text only)
    for tag in soup(['script', 'style', 'nav', 'header', 'footer']):
        tag.decompose()
    text = soup.get_text(separator=' ', strip=True)
    word_count = len(text.split())

    # Internal links
    internal_links = []
    external_links = []
    for a in soup.find_all('a', href=True):
        href = urljoin(url, a['href'])
        parsed = urlparse(href)
        if parsed.netloc == base_domain:
            internal_links.append(normalize_url(href))
        elif parsed.scheme in ('http', 'https'):
            external_links.append(href)

    # Images without alt
    images = soup.find_all('img')
    missing_alt = [img.get('src', '')[:100] for img in images if not img.get('alt')]

    return {
        'url': url,
        'status': resp.status_code,
        'title': title,
        'h1': h1s[0] if h1s else None,
        'h1_count': len(h1s),
        'h2s': h2s,
        'meta_description': meta_desc,
        'canonical': canonical,
        'schema_types': schema_types,
        'word_count': word_count,
        'internal_links': len(internal_links),
        'external_links': len(external_links),
        'images_total': len(images),
        'images_missing_alt': len(missing_alt),
        'missing_alt_srcs': missing_alt[:5],
    }, internal_links

# Crawl
print(f"  Crawling {start_url} (max {max_pages} pages)...", file=sys.stderr)
while to_visit and len(pages) < max_pages:
    url = to_visit.pop(0)
    norm = normalize_url(url)
    if norm in visited:
        continue
    visited.add(norm)

    try:
        resp = requests.get(url, headers=headers, timeout=15, allow_redirects=True)
        if 'text/html' not in resp.headers.get('content-type', ''):
            continue
        page_data, internal_links = extract_page_data(url, resp)
        pages.append(page_data)
        print(f"  [{len(pages):>3}/{max_pages}] {resp.status_code} {url[:80]}", file=sys.stderr)

        # Add internal links to crawl queue
        for link in internal_links:
            if normalize_url(link) not in visited and link not in to_visit:
                to_visit.append(link)

        time.sleep(0.5)  # polite crawl delay
    except Exception as e:
        pages.append({'url': url, 'status': 0, 'error': str(e)})
        print(f"  [{len(pages):>3}/{max_pages}] ERR {url[:80]} — {e}", file=sys.stderr)

# Analysis
result = {'url': start_url, 'pages_crawled': len(pages), 'pages': pages}

# Status code distribution
status_dist = defaultdict(int)
for p in pages:
    status_dist[str(p.get('status', 0))] += 1
result['status_codes'] = dict(status_dist)

# Duplicate detection (cannibalization)
titles = defaultdict(list)
h1s_map = defaultdict(list)
descs = defaultdict(list)

for p in pages:
    if p.get('title'):
        titles[p['title'].lower()].append(p['url'])
    if p.get('h1'):
        h1s_map[p['h1'].lower()].append(p['url'])
    if p.get('meta_description'):
        descs[p['meta_description'].lower()].append(p['url'])

result['duplicate_titles'] = [{'title': t, 'urls': u} for t, u in titles.items() if len(u) > 1]
result['duplicate_h1s'] = [{'h1': h, 'urls': u} for h, u in h1s_map.items() if len(u) > 1]
result['duplicate_descriptions'] = [{'description': d[:100], 'urls': u} for d, u in descs.items() if len(u) > 1]

# Missing elements
result['missing_title'] = [p['url'] for p in pages if not p.get('title')]
result['missing_h1'] = [p['url'] for p in pages if not p.get('h1')]
result['missing_meta_description'] = [p['url'] for p in pages if not p.get('meta_description')]
result['multiple_h1'] = [{'url': p['url'], 'count': p['h1_count']} for p in pages if p.get('h1_count', 0) > 1]
result['missing_alt_images'] = sum(p.get('images_missing_alt', 0) for p in pages)

# Schema summary
all_schemas = []
for p in pages:
    all_schemas.extend(p.get('schema_types', []))
schema_counts = defaultdict(int)
for s in all_schemas:
    schema_counts[s] += 1
result['schema_types'] = dict(schema_counts)

# Summary stats
word_counts = [p.get('word_count', 0) for p in pages if p.get('word_count')]
result['content_stats'] = {
    'avg_word_count': round(sum(word_counts) / len(word_counts)) if word_counts else 0,
    'min_word_count': min(word_counts) if word_counts else 0,
    'max_word_count': max(word_counts) if word_counts else 0,
    'thin_pages': len([w for w in word_counts if w < 300]),
}

# Print summary to stderr
print(f"\n  Summary:", file=sys.stderr)
print(f"    Pages crawled: {len(pages)}", file=sys.stderr)
print(f"    Status codes: {dict(status_dist)}", file=sys.stderr)
print(f"    Duplicate titles: {len(result['duplicate_titles'])}", file=sys.stderr)
print(f"    Duplicate H1s: {len(result['duplicate_h1s'])}", file=sys.stderr)
print(f"    Duplicate descriptions: {len(result['duplicate_descriptions'])}", file=sys.stderr)
print(f"    Missing H1: {len(result['missing_h1'])}", file=sys.stderr)
print(f"    Missing meta description: {len(result['missing_meta_description'])}", file=sys.stderr)
print(f"    Schema types: {dict(schema_counts)}", file=sys.stderr)
print(f"    Avg word count: {result['content_stats']['avg_word_count']}", file=sys.stderr)
print(f"    Thin pages (<300 words): {result['content_stats']['thin_pages']}", file=sys.stderr)

print(json.dumps(result, indent=2, default=str))
PYEOF

echo "✓ Saved to $OUTPUT" >&2
