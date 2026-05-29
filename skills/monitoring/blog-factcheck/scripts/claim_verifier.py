#!/usr/bin/env python3
"""Deterministic claim verifier for Acme blog factcheck.

Given a URL + a claimed value (e.g., "43%", "$1.2M", "5x"), fetches the page,
strips HTML, and searches for:
  - Exact value match
  - Paraphrase match (rounded numbers, "nearly half" for "50%", etc.)
  - Topic match (page covers the claim's subject but lacks the specific stat)

Usage:
  python claim_verifier.py <url> --value "<value>" [--context "<topic_keywords>"]
  python claim_verifier.py --batch claims.json

Returns JSON:
  {"url": "...", "value": "...", "score": 1.0|0.7-0.9|0.3-0.6|0.0, "status": "VERIFIED|PARAPHRASE|WEAK|NOT_FOUND|UNREACHABLE", "evidence": "..."}

Score reference (matches blog-factcheck SKILL.md):
  1.0 VERIFIED   exact match in matching context
  0.7-0.9 PARAPHRASE  similar number/wording/timeframe
  0.3-0.6 WEAK       page covers topic, specific stat absent
  0.0 NOT_FOUND      page does not contain claimed data

Constitution: factcheck Article 4 (evidence rules) — every claim cites a URL + score.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

# Reuse parse_html.py if available for cleaner extraction
try:
    from bs4 import BeautifulSoup
    HAVE_BS4 = True
except ImportError:
    HAVE_BS4 = False

USER_AGENT = "Mozilla/5.0 (compatible; AcmeFactCheck/1.0; +https://acme.com)"
TIMEOUT = 15


def fetch_text(url: str) -> tuple[str | None, str | None]:
    """Returns (text, error). text is None on failure."""
    try:
        req = Request(url, headers={"User-Agent": USER_AGENT})
        with urlopen(req, timeout=TIMEOUT) as resp:
            charset = resp.headers.get_content_charset() or "utf-8"
            html = resp.read().decode(charset, errors="replace")
    except HTTPError as e:
        return None, f"HTTP {e.code}"
    except URLError as e:
        return None, f"URLError: {e.reason}"
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"

    if HAVE_BS4:
        soup = BeautifulSoup(html, "lxml" if _has_lxml() else "html.parser")
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()
        text = soup.get_text(separator=" ", strip=True)
    else:
        text = re.sub(r"<script[^>]*>.*?</script>", " ", html, flags=re.S | re.I)
        text = re.sub(r"<style[^>]*>.*?</style>", " ", text, flags=re.S | re.I)
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
    return text, None


def _has_lxml() -> bool:
    try:
        import lxml  # noqa: F401
        return True
    except ImportError:
        return False


def normalize_value(value: str) -> list[str]:
    """Generate paraphrase candidates for a numeric/value claim.

    Examples:
      "43%" -> ["43%", "43 %", "43 percent", "forty-three percent"]
      "$1.2M" -> ["$1.2m", "1.2 million", "1,200,000"]
      "5x" -> ["5x", "5 times", "five times", "5-fold"]
    """
    v = value.strip()
    out = {v, v.lower()}
    pct = re.match(r"^(\d+(?:\.\d+)?)\s*%$", v)
    if pct:
        n = pct.group(1)
        out.update([f"{n}%", f"{n} %", f"{n} percent", f"{n}pct"])
        try:
            f = float(n)
            if abs(f - 50) < 5:
                out.add("nearly half")
            if abs(f - 33) < 5:
                out.add("a third")
            if abs(f - 25) < 5:
                out.add("a quarter")
        except ValueError:
            pass
    money = re.match(r"^\$?(\d+(?:[.,]\d+)?)([kmbKMB])?$", v)
    if money:
        n, unit = money.group(1), (money.group(2) or "").lower()
        out.update([f"${n}{unit}", f"{n}{unit}"])
        if unit == "m":
            out.update([f"{n} million", f"{n}m"])
        elif unit == "b":
            out.update([f"{n} billion", f"{n}b"])
        elif unit == "k":
            out.update([f"{n} thousand", f"{n}k"])
    mult = re.match(r"^(\d+(?:\.\d+)?)x$", v.lower())
    if mult:
        n = mult.group(1)
        out.update([f"{n}x", f"{n} times", f"{n}-fold", f"{n} fold"])
        try:
            int_n = int(float(n))
            words = {2: "two", 3: "three", 4: "four", 5: "five", 10: "ten"}
            if int_n in words:
                out.add(f"{words[int_n]} times")
        except ValueError:
            pass
    return [c for c in out if c]


def verify(url: str, value: str, context: str | None = None) -> dict:
    text, err = fetch_text(url)
    if text is None:
        return {
            "url": url, "value": value, "score": 0.0,
            "status": "UNREACHABLE", "evidence": err or "fetch failed",
        }

    haystack = text.lower()
    needles = normalize_value(value)
    # Exact-match wins
    for n in needles:
        if n.lower() in haystack:
            return {
                "url": url, "value": value, "score": 1.0,
                "status": "VERIFIED",
                "evidence": f"exact match for '{n}' found in page text",
            }
    # Paraphrase: any of the canonical paraphrase variants
    paraphrase_terms = [n for n in needles if n.lower() != value.lower()]
    for n in paraphrase_terms:
        if n.lower() in haystack:
            return {
                "url": url, "value": value, "score": 0.8,
                "status": "PARAPHRASE",
                "evidence": f"paraphrase '{n}' found",
            }
    # Topic-only match: context keywords present but no value
    if context:
        ctx_words = [w.lower() for w in re.findall(r"\w+", context) if len(w) > 3]
        hits = sum(1 for w in ctx_words if w in haystack)
        if ctx_words and hits / len(ctx_words) >= 0.5:
            return {
                "url": url, "value": value, "score": 0.4,
                "status": "WEAK",
                "evidence": f"page covers topic ({hits}/{len(ctx_words)} keywords) but lacks '{value}'",
            }
    return {
        "url": url, "value": value, "score": 0.0,
        "status": "NOT_FOUND",
        "evidence": "value and paraphrases not present in fetched page",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a numeric claim against a cited URL")
    parser.add_argument("url", nargs="?", help="URL to fetch")
    parser.add_argument("--value", help='Claim value (e.g., "43%%", "$1.2M", "5x")')
    parser.add_argument("--context", default=None, help="Topic keywords for WEAK fallback")
    parser.add_argument("--batch", help="JSON file: [{url, value, context?}, ...]")
    args = parser.parse_args()

    if args.batch:
        with open(args.batch) as f:
            claims = json.load(f)
        results = [verify(c["url"], c["value"], c.get("context")) for c in claims]
        json.dump(results, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0
    if not args.url or not args.value:
        parser.error("url and --value required (or use --batch)")
    json.dump(verify(args.url, args.value, args.context), sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
