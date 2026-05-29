#!/bin/zsh
# run-apify-autocomplete.sh — Google Autocomplete via FREE Google Suggest API
# Usage: ./run-apify-autocomplete.sh "seed1" "seed2" ... [--depth 2] [--output file]
# No API key needed. Uses: http://suggestqueries.google.com/complete/search
set -euo pipefail

SEEDS=()
DEPTH=1
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --depth) DEPTH="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    *) SEEDS+=("$1"); shift;;
  esac
done

[[ ${#SEEDS[@]} -eq 0 ]] && { echo "Usage: run-apify-autocomplete.sh \"seed1\" \"seed2\" [--depth 1] [--output file]" >&2; exit 1; }

echo "→ Google Autocomplete: ${SEEDS[*]} (depth=$DEPTH)" >&2

python3 -c "
import urllib.request, urllib.parse, json, sys, time

seeds = $( printf '%s\n' "${SEEDS[@]}" | python3 -c "import sys,json; print(json.dumps([l.strip() for l in sys.stdin if l.strip()]))" )
depth = $DEPTH
all_suggestions = []
seen = set()

def fetch_suggestions(query):
    url = 'http://suggestqueries.google.com/complete/search?client=firefox&q=' + urllib.parse.quote(query)
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        resp = urllib.request.urlopen(req, timeout=10)
        data = json.loads(resp.read().decode())
        return data[1] if len(data) > 1 else []
    except Exception as e:
        print(f'  ⚠ Failed for \"{query}\": {e}', file=sys.stderr)
        return []

# Depth 1: direct suggestions for each seed
for seed in seeds:
    suggestions = fetch_suggestions(seed)
    for s in suggestions:
        if s.lower() not in seen:
            seen.add(s.lower())
            all_suggestions.append({'suggestion': s, 'seed': seed, 'depth': 1})
    time.sleep(0.3)  # rate limit courtesy

# Depth 2+: expand top suggestions
if depth >= 2:
    depth1_suggestions = [s['suggestion'] for s in all_suggestions[:20]]  # limit to top 20
    for sub_seed in depth1_suggestions:
        suggestions = fetch_suggestions(sub_seed)
        for s in suggestions:
            if s.lower() not in seen:
                seen.add(s.lower())
                all_suggestions.append({'suggestion': s, 'seed': sub_seed, 'depth': 2})
        time.sleep(0.3)

# Also try common modifiers for broader coverage
modifiers = ['best', 'vs', 'how to', 'for', 'near me', 'buy', 'review']
for seed in seeds[:3]:  # limit to first 3 seeds
    for mod in modifiers:
        query = f'{seed} {mod}'
        suggestions = fetch_suggestions(query)
        for s in suggestions:
            if s.lower() not in seen:
                seen.add(s.lower())
                all_suggestions.append({'suggestion': s, 'seed': query, 'depth': 1})
        time.sleep(0.2)

print(json.dumps(all_suggestions, indent=2))
print(f'✓ {len(all_suggestions)} unique suggestions', file=sys.stderr)
" > "$OUTPUT"

echo "✓ Saved to $OUTPUT" >&2
