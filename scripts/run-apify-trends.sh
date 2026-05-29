#!/bin/zsh
# run-apify-trends.sh — Google Trends via FREE pytrends Python library
# Usage: ./run-apify-trends.sh "keyword1" "keyword2" ... [--timeframe 12months] [--geo US] [--output file]
# No API key needed. Uses: pytrends (pip install pytrends)
set -euo pipefail

KEYWORDS=()
TIMEFRAME="today 12-m"
GEO="US"
OUTPUT="/dev/stdout"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --timeframe)
      case "$2" in
        1h)  TIMEFRAME="now 1-H";;
        4h)  TIMEFRAME="now 4-H";;
        1d)  TIMEFRAME="now 1-d";;
        7d)  TIMEFRAME="now 7-d";;
        30d) TIMEFRAME="today 1-m";;
        90d) TIMEFRAME="today 3-m";;
        12months|12m) TIMEFRAME="today 12-m";;
        5y)  TIMEFRAME="today 5-y";;
        *)   TIMEFRAME="$2";;
      esac
      shift 2;;
    --geo) GEO="$2"; shift 2;;
    --output) OUTPUT="$2"; shift 2;;
    *) KEYWORDS+=("$1"); shift;;
  esac
done

[[ ${#KEYWORDS[@]} -eq 0 ]] && { echo "Usage: run-apify-trends.sh \"kw1\" \"kw2\" [--timeframe 12months] [--geo US] [--output file]" >&2; exit 1; }

TERMS_JSON=$(printf '%s\n' "${KEYWORDS[@]}" | python3 -c "
import sys, json
kws = [l.strip() for l in sys.stdin if l.strip()]
print(json.dumps(kws))
")

echo "→ Google Trends: ${KEYWORDS[*]} (geo=$GEO, timeframe=$TIMEFRAME)" >&2

export _TRENDS_KW="$TERMS_JSON"
export _TRENDS_TF="$TIMEFRAME"
export _TRENDS_GEO="$GEO"

python3 << 'PYEOF' > "$OUTPUT"
import json, sys, os, time

keywords = json.loads(os.environ['_TRENDS_KW'])
timeframe = os.environ['_TRENDS_TF']
geo = os.environ['_TRENDS_GEO']

try:
    from pytrends.request import TrendReq
except ImportError:
    print(json.dumps({"error": "pytrends not installed. Run: pip3 install pytrends"}))
    sys.exit(1)

pytrends = TrendReq(hl='en-US', tz=360)
result = {"keywords": keywords, "geo": geo, "timeframe": timeframe}

# Process in batches of 5 (pytrends limit)
batch_size = 5
all_interest = {}
all_related = {}
all_rising = {}

for i in range(0, len(keywords), batch_size):
    batch = keywords[i:i+batch_size]
    try:
        pytrends.build_payload(batch, timeframe=timeframe, geo=geo)

        # Interest over time
        iot = pytrends.interest_over_time()
        if not iot.empty:
            for kw in batch:
                if kw in iot.columns:
                    values = iot[kw].tolist()
                    recent = values[-4:] if len(values) >= 4 else values
                    older = values[:4] if len(values) >= 4 else values
                    avg_recent = sum(recent) / len(recent) if recent else 0
                    avg_older = sum(older) / len(older) if older else 0
                    if avg_older > 0:
                        change_pct = round(((avg_recent - avg_older) / avg_older) * 100)
                    else:
                        change_pct = 0
                    trend_dir = "rising" if change_pct > 20 else ("falling" if change_pct < -20 else "stable")
                    all_interest[kw] = {
                        "current": int(values[-1]) if values else 0,
                        "avg_recent": round(avg_recent),
                        "avg_older": round(avg_older),
                        "change_pct": change_pct,
                        "trend": trend_dir,
                        "data_points": len(values)
                    }

        # Related queries
        related = pytrends.related_queries()
        for kw in batch:
            if kw in related and related[kw]['rising'] is not None:
                rising_df = related[kw]['rising']
                all_rising[kw] = []
                for _, row in rising_df.head(10).iterrows():
                    all_rising[kw].append({
                        "query": row.get("query", ""),
                        "value": int(row.get("value", 0))
                    })
            if kw in related and related[kw]['top'] is not None:
                top_df = related[kw]['top']
                all_related[kw] = []
                for _, row in top_df.head(10).iterrows():
                    all_related[kw].append({
                        "query": row.get("query", ""),
                        "value": int(row.get("value", 0))
                    })

        time.sleep(2)  # rate limit courtesy
    except Exception as e:
        print(f"  ⚠ Batch {batch} failed: {e}", file=sys.stderr)

result["interest_over_time"] = all_interest
result["related_queries"] = all_related
result["rising_queries"] = all_rising

# Summary
summary = []
for kw, data in all_interest.items():
    summary.append(f"  {data['trend'].upper():>8} ({data['change_pct']:+d}%) — {kw}")
if summary:
    print("Trend summary:", file=sys.stderr)
    for s in summary:
        print(s, file=sys.stderr)

print(json.dumps(result, indent=2, default=str))
PYEOF

echo "✓ Saved to $OUTPUT" >&2
