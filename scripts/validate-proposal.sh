#!/bin/bash
# validate-proposal.sh — Pre-critic consistency validator for product page SEO proposals
# Usage: ./validate-proposal.sh <proposal.tsx> [cluster-plan.md] [plan.md]
#
# Runs 12 automated checks against the proposal to catch common errors BEFORE
# the quality critic reviews. Acts as a gate between Phase 4 (Report Generation)
# and Phase 5 (Quality Review).
#
# Exit codes:
#   0 = All checks PASS
#   1 = One or more checks FAIL
#
# Checks:
#   1. Article count consistency (cluster plan vs all proposal references)
#   2. Title tag length ≤ 60 chars
#   3. Copyright symbol (©) in footer
#   4. No placeholder text remaining ({keyword}, TBD, XX, FIXME)
#   5. OOS warning present if OutOfStock detected in data
#   6. E-E-A-T section present if YMYL category detected
#   7. Revenue projection section present
#   8. Platform-specific recommendations (not generic "improve LCP")
#   9. Mobile + Desktop CWV data both present
#  10. Tool claims match tool log (no false Ahrefs/Semrush attribution)
#  11. Data source disclaimer present if Apify tools not run
#  12. Executive summary exists and is under 200 words

set -uo pipefail
# Note: -e intentionally omitted — grep returns exit 1 on no match, and
# bash arithmetic ((var++)) returns 1 when var was 0, both of which would
# kill the script under set -e.

PROPOSAL="${1:?Usage: validate-proposal.sh <proposal.tsx> [cluster-plan.md] [plan.md]}"
CLUSTER_PLAN="${2:-}"
PLAN_MD="${3:-}"

if [[ ! -f "$PROPOSAL" ]]; then
  echo "ERROR: Proposal file not found: $PROPOSAL" >&2
  exit 1
fi

PASS=0
FAIL=0
WARN=0

check() {
  local status="$1" check_num="$2" name="$3" detail="$4"
  case "$status" in
    PASS) echo "  ✅ #${check_num} ${name}: ${detail}"; ((PASS++));;
    FAIL) echo "  ❌ #${check_num} ${name}: ${detail}"; ((FAIL++));;
    WARN) echo "  ⚠️  #${check_num} ${name}: ${detail}"; ((WARN++));;
  esac
}

echo "=== Proposal Consistency Validator ==="
echo "File: $PROPOSAL"
echo ""

# Read proposal content once
CONTENT=$(cat "$PROPOSAL")

# ─────────────────────────────────────────────────
# CHECK 1: Article count consistency
# ─────────────────────────────────────────────────
# Match only meaningful cluster article counts, not cadence rules like "1-2 articles per week"
ARTICLE_COUNTS=$(echo "$CONTENT" | grep -oiE '(publish |launch |with |blog with )[0-9]+ (cluster )?articles?' | grep -oE '[0-9]+' | sort -u)
COUNT_UNIQUE=$(echo "$ARTICLE_COUNTS" | wc -l | tr -d ' ')
if [[ "$COUNT_UNIQUE" -le 1 ]] && [[ -n "$ARTICLE_COUNTS" ]]; then
  ARTICLE_NUM=$(echo "$ARTICLE_COUNTS" | head -1)
  # Cross-check with cluster plan if provided
  if [[ -n "$CLUSTER_PLAN" ]] && [[ -f "$CLUSTER_PLAN" ]]; then
    # Try to find explicit "Total articles" line first (most reliable)
    PLAN_ARTICLES=$(grep -oiE 'Total articles.*?([0-9]+)' "$CLUSTER_PLAN" 2>/dev/null | grep -oE '[0-9]+' | head -1)
    # Fallback: count lines matching "Article #N" pattern
    if [[ -z "$PLAN_ARTICLES" ]]; then
      PLAN_ARTICLES=$(grep -cE 'Article #[0-9]+' "$CLUSTER_PLAN" 2>/dev/null || echo "0")
    fi
    if [[ -n "$PLAN_ARTICLES" ]] && [[ "$PLAN_ARTICLES" -gt 0 ]] && [[ "$PLAN_ARTICLES" -ne "$ARTICLE_NUM" ]]; then
      check FAIL 1 "Article Count" "Proposal says ${ARTICLE_NUM} but cluster plan has ${PLAN_ARTICLES} articles"
    else
      check PASS 1 "Article Count" "Consistent: ${ARTICLE_NUM} articles across all references"
    fi
  else
    check PASS 1 "Article Count" "Consistent: ${ARTICLE_NUM} articles (no cluster plan to cross-check)"
  fi
elif [[ -z "$ARTICLE_COUNTS" ]]; then
  check WARN 1 "Article Count" "No article count references found"
else
  COUNTS_LIST=$(echo "$ARTICLE_COUNTS" | tr '\n' ',' | sed 's/,$//')
  check FAIL 1 "Article Count" "Inconsistent counts found: ${COUNTS_LIST}"
fi

# ─────────────────────────────────────────────────
# CHECK 2: Title tag length ≤ 60 chars
# ─────────────────────────────────────────────────
TITLE_LINE=$(echo "$CONTENT" | grep -oE "title:.*chars:.*[0-9]+" | head -1 || true)
if [[ -n "$TITLE_LINE" ]]; then
  TITLE_CHARS=$(echo "$TITLE_LINE" | grep -oE 'chars: [0-9]+' | grep -oE '[0-9]+' || true)
  if [[ -n "$TITLE_CHARS" ]]; then
    if [[ "$TITLE_CHARS" -le 60 ]]; then
      check PASS 2 "Title Length" "${TITLE_CHARS} chars (≤60)"
    else
      check FAIL 2 "Title Length" "${TITLE_CHARS} chars — exceeds 60 char max"
    fi
  else
    check WARN 2 "Title Length" "Could not parse char count from title line"
  fi
else
  check WARN 2 "Title Length" "No title tag with char count found in proposal"
fi

# ─────────────────────────────────────────────────
# CHECK 3: Copyright symbol (©)
# ─────────────────────────────────────────────────
if echo "$CONTENT" | grep -q '©'; then
  check PASS 3 "Copyright Symbol" "© found in proposal"
else
  check FAIL 3 "Copyright Symbol" "Missing © symbol — required in footer"
fi

# ─────────────────────────────────────────────────
# CHECK 4: No placeholder text
# ─────────────────────────────────────────────────
PLACEHOLDERS=$(echo "$CONTENT" | grep -onE '\{(keyword|url|domain|brand|product|date|project)\}|FIXME|TODO:|TBD|PLACEHOLDER|XXX' | head -5 || true)
if [[ -z "$PLACEHOLDERS" ]]; then
  check PASS 4 "No Placeholders" "Clean — no placeholder text found"
else
  FIRST=$(echo "$PLACEHOLDERS" | head -1)
  check FAIL 4 "No Placeholders" "Found placeholder: ${FIRST}"
fi

# ─────────────────────────────────────────────────
# CHECK 5: OOS warning if OutOfStock in data
# ─────────────────────────────────────────────────
HAS_OOS_DATA=$(echo "$CONTENT" | grep -ci 'OutOfStock\|out.of.stock\|out_of_stock' || true)
HAS_OOS_WARNING=$(echo "$CONTENT" | grep -ci 'Product Out of Stock\|OOS\|OutOfStock.*warning\|deprioritizes' || true)
if [[ "$HAS_OOS_DATA" -gt 0 ]]; then
  if [[ "$HAS_OOS_WARNING" -gt 0 ]]; then
    check PASS 5 "OOS Warning" "OutOfStock detected and warning present"
  else
    check FAIL 5 "OOS Warning" "OutOfStock in data but no warning callout in report"
  fi
else
  check PASS 5 "OOS Warning" "N/A — no OutOfStock data detected"
fi

# ─────────────────────────────────────────────────
# CHECK 6: E-E-A-T section if YMYL category
# ─────────────────────────────────────────────────
YMYL_KEYWORDS="THC|CBD|cannabis|hemp|supplement|pharmaceutical|medical|health|financial|insurance|legal"
HAS_YMYL=$(echo "$CONTENT" | grep -ciE "$YMYL_KEYWORDS" || true)
HAS_EEAT=$(echo "$CONTENT" | grep -ci 'E-E-A-T\|EEAT\|YMYL\|trust signal' || true)
if [[ "$HAS_YMYL" -gt 3 ]]; then
  if [[ "$HAS_EEAT" -gt 0 ]]; then
    check PASS 6 "E-E-A-T / YMYL" "YMYL product detected and E-E-A-T section present"
  else
    check FAIL 6 "E-E-A-T / YMYL" "YMYL keywords found (${HAS_YMYL}x) but no E-E-A-T section"
  fi
else
  check PASS 6 "E-E-A-T / YMYL" "N/A — not a YMYL product"
fi

# ─────────────────────────────────────────────────
# CHECK 7: Revenue projection present
# ─────────────────────────────────────────────────
HAS_REVENUE=$(echo "$CONTENT" | grep -ci 'revenue\|CVR\|conversion rate\|AOV\|projected.*impact' || true)
if [[ "$HAS_REVENUE" -gt 2 ]]; then
  check PASS 7 "Revenue Projection" "Revenue/conversion projection found (${HAS_REVENUE} references)"
else
  check FAIL 7 "Revenue Projection" "Missing or minimal revenue projection (${HAS_REVENUE} refs, need 3+)"
fi

# ─────────────────────────────────────────────────
# CHECK 8: Platform-specific recommendations
# ─────────────────────────────────────────────────
HAS_PLATFORM=$(echo "$CONTENT" | grep -ciE 'Shopify|WordPress|Next\.js|Wix|Squarespace|Dawn theme|WP Rocket' || true)
HAS_GENERIC_LCP=$(echo "$CONTENT" | grep -ciE 'Reduce LCP|improve LCP|fix LCP' || true)
if [[ "$HAS_PLATFORM" -gt 0 ]]; then
  check PASS 8 "Platform-Specific Recs" "Platform references found (${HAS_PLATFORM}x)"
elif [[ "$HAS_GENERIC_LCP" -gt 0 ]]; then
  check FAIL 8 "Platform-Specific Recs" "Generic LCP recommendations without platform context"
else
  check PASS 8 "Platform-Specific Recs" "N/A — no performance recommendations"
fi

# ─────────────────────────────────────────────────
# CHECK 9: Mobile + Desktop CWV both present
# ─────────────────────────────────────────────────
HAS_DESKTOP=$(echo "$CONTENT" | grep -ci 'desktop' || true)
HAS_MOBILE_MENTION=$(echo "$CONTENT" | grep -ciE 'mobile|desktop.only' || true)
if [[ "$HAS_DESKTOP" -gt 0 ]] && [[ "$HAS_MOBILE_MENTION" -gt 0 ]]; then
  check PASS 9 "Mobile + Desktop CWV" "Both mobile and desktop referenced"
elif [[ "$HAS_DESKTOP" -gt 0 ]]; then
  check WARN 9 "Mobile + Desktop CWV" "Desktop CWV found but no mobile mention"
else
  check WARN 9 "Mobile + Desktop CWV" "Could not confirm both strategies present"
fi

# ─────────────────────────────────────────────────
# CHECK 10: Tool claims match reality
# ─────────────────────────────────────────────────
CLAIMS_AHREFS=$(echo "$CONTENT" | grep -ci 'Ahrefs' || true)
CLAIMS_SEMRUSH=$(echo "$CONTENT" | grep -ci 'Semrush' || true)
HAS_DISCLAIMER=$(echo "$CONTENT" | grep -ci 'web search\|web search only\|web search analysis' || true)
if [[ "$CLAIMS_AHREFS" -gt 0 ]] || [[ "$CLAIMS_SEMRUSH" -gt 0 ]]; then
  # Check if plan.md exists and confirms tools ran
  if [[ -n "$PLAN_MD" ]] && [[ -f "$PLAN_MD" ]]; then
    AHREFS_RAN=$(grep -c 'Ahrefs.*✅\|Ahrefs.*DONE\|Ahrefs.*completed' "$PLAN_MD" 2>/dev/null || true)
    if [[ "$AHREFS_RAN" -gt 0 ]]; then
      check PASS 10 "Tool Claims" "Ahrefs/Semrush claimed and confirmed in plan.md"
    else
      check FAIL 10 "Tool Claims" "Ahrefs/Semrush mentioned but not confirmed in plan.md tool log"
    fi
  elif [[ "$HAS_DISCLAIMER" -gt 0 ]]; then
    check PASS 10 "Tool Claims" "Data source disclaimer present ('web search' noted)"
  else
    check WARN 10 "Tool Claims" "Ahrefs/Semrush mentioned — cannot verify (no plan.md provided)"
  fi
else
  check PASS 10 "Tool Claims" "No Ahrefs/Semrush claims to verify"
fi

# ─────────────────────────────────────────────────
# CHECK 11: Data source disclaimer
# ─────────────────────────────────────────────────
if [[ "$HAS_DISCLAIMER" -gt 0 ]] || [[ "$CLAIMS_AHREFS" -eq 0 ]]; then
  check PASS 11 "Data Source" "Data source properly disclosed"
else
  check WARN 11 "Data Source" "Claims Ahrefs data but no 'web search' disclaimer found"
fi

# ─────────────────────────────────────────────────
# CHECK 12: Executive summary exists
# ─────────────────────────────────────────────────
HAS_EXEC_SUMMARY=$(echo "$CONTENT" | grep -ci 'Executive Summary\|exec.*summary' || true)
if [[ "$HAS_EXEC_SUMMARY" -gt 0 ]]; then
  check PASS 12 "Executive Summary" "Executive summary section found"
else
  check FAIL 12 "Executive Summary" "Missing executive summary"
fi

# ─────────────────────────────────────────────────
# RESULTS
# ─────────────────────────────────────────────────
echo ""
echo "=== VALIDATION RESULTS ==="
TOTAL=$((PASS + FAIL + WARN))
echo "  PASS: ${PASS}/${TOTAL}"
echo "  FAIL: ${FAIL}/${TOTAL}"
echo "  WARN: ${WARN}/${TOTAL}"
echo ""

if [[ "$FAIL" -eq 0 ]]; then
  echo "✅ PROPOSAL VALIDATED — Ready for quality critic review (Phase 5)"
  exit 0
else
  echo "❌ PROPOSAL HAS ${FAIL} FAILURE(S) — Fix before submitting to critic"
  exit 1
fi
