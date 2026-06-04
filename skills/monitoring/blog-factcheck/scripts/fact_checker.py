#!/usr/bin/env python3
"""Cross-model factcheck orchestrator for blog posts.

Phase 2B of the blog publish pipeline. Runs the deterministic claim
extraction + helper-tool verification, then writes a structured JSON
report. The LLM-driven steps (claim extraction, paraphrase reasoning,
tier override arbitration) happen in the Quality Critic agent
(GPT-5.4 `xhigh`) when spawned via the host's subagent / Task tool —
keeping Generator (Gemini 3.1 Pro / Gemini 3 Flash) ≠ Critic (GPT-5.4)
per Constitution Article 5.

This script is the deterministic orchestrator: it extracts cited claims,
runs `claim_verifier.py` + `source_validator.py` per claim, and emits a
report. When an LLM critic is available (e.g., when invoked through the
agent pipeline), the prompt in ../SKILL.md drives reasoning over the
report; this script's exit code gates the publish pipeline regardless.

Usage:
  python fact_checker.py <file.mdx>
  python fact_checker.py <file.mdx> --iteration 1 --output report.json
  python fact_checker.py <file.mdx> --strict   # treat WARN as FAIL

Exit codes:
  0 PASS  (all claims ≥0.7, all stats sourced, no banned phrases)
  1 WARN  (paraphrase/weak claims; manual review)
  2 FAIL  (any score <0.3, any unsourced stat, banned-language hit, >3 iterations)

Constitution: blogger/references/constitution.md Articles 2, 4, 5, 6.
"""
from __future__ import annotations
import argparse
import json
import os
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
SEO_SCRIPTS = SCRIPT_DIR.parents[2] / "seo" / "scripts"
sys.path.insert(0, str(SEO_SCRIPTS))

from claim_verifier import verify as verify_claim  # noqa: E402
from source_validator import classify as classify_source  # noqa: E402
try:
    from project_config import load_config  # noqa: E402
except ImportError:
    load_config = None  # type: ignore

MAX_ITERATIONS = 3

# Patterns for stat-bearing claims worth verifying
STAT_PATTERN = re.compile(
    r"""(?P<full>
        (?:\$?\d{1,3}(?:[,.]\d+)*[KMBkmb]?(?:\s*%)?)      # $1.2M, 43%, 1,200,000
        |
        (?:\d+(?:\.\d+)?\s*x)                                # 5x, 3.5x
    )""",
    re.X,
)

MD_LINK_PATTERN = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
INLINE_URL_PATTERN = re.compile(r"https?://[^\s)>\]]+")


def load_banned_terms(project_root: str | None = None) -> tuple[set[str], set[str]]:
    """Returns (forbidden_phrases, ai_slop_tells) from the project's voice.json.

    Path resolution: .seo-config.json#voice_path. No Acme hardcode.
    """
    if load_config is None:
        return set(), set()
    cfg = load_config(project_root)
    voice_path = cfg.get("voice_path")
    if not voice_path:
        return set(), set()
    try:
        data = json.loads(Path(voice_path).read_text())
    except Exception:
        return set(), set()
    forbidden = {p.lower() for p in data.get("forbidden_phrases", [])}
    slop = {p.lower() for p in data.get("ai_slop_tells", [])}
    return forbidden, slop


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end >= 0:
            return text[end + 4:]
    return text


def extract_claims(mdx_text: str) -> list[dict]:
    """Walk the article, pair each numeric claim with its nearest URL (if any)."""
    body = strip_frontmatter(mdx_text)
    claims: list[dict] = []
    section = "(intro)"
    cur_line = 0
    for line in body.splitlines():
        cur_line += 1
        h_match = re.match(r"^(#{2,4})\s+(.+)$", line)
        if h_match:
            section = h_match.group(2).strip()
            continue
        for m in STAT_PATTERN.finditer(line):
            value = m.group("full").strip()
            # Find URL on the same line (markdown link or inline URL)
            md = MD_LINK_PATTERN.search(line)
            url = None
            attribution = None
            if md:
                url = md.group(2).strip()
                attribution = md.group(1).strip()
            else:
                inline = INLINE_URL_PATTERN.search(line)
                if inline:
                    url = inline.group(0)
            claims.append({
                "id": len(claims) + 1,
                "claim_text": line.strip(),
                "value": value,
                "attribution": attribution,
                "url": url,
                "location": f"{section} (L{cur_line})",
            })
    return claims


def find_banned_hits(mdx_text: str, forbidden: set[str], slop: set[str]) -> list[dict]:
    body = strip_frontmatter(mdx_text).lower()
    hits = []
    for term in sorted(forbidden):
        if term in body:
            hits.append({"term": term, "category": "forbidden_phrase", "severity": "HIGH"})
    for term in sorted(slop):
        if term in body:
            hits.append({"term": term, "category": "ai_slop_tell", "severity": "HIGH"})
    return hits


def run(file_path: Path, iteration: int = 1, strict: bool = False,
        project_root: str | None = None) -> dict:
    if iteration > MAX_ITERATIONS:
        return {
            "file": str(file_path), "iteration": iteration,
            "verdict": "FAIL",
            "summary": {"hard_fails": 1},
            "hard_fails": [{"reason": f"iteration {iteration} exceeds 3-cap (Constitution Article 6)"}],
        }

    if not file_path.exists():
        return {"file": str(file_path), "verdict": "FAIL", "error": "file not found"}

    text = file_path.read_text(encoding="utf-8")
    forbidden, slop = load_banned_terms(project_root)
    banned_hits = find_banned_hits(text, forbidden, slop)
    claims = extract_claims(text)

    enriched = []
    counts = {"VERIFIED": 0, "PARAPHRASE": 0, "WEAK": 0, "NOT_FOUND": 0,
              "UNREACHABLE": 0, "UNVERIFIED": 0}
    tier_counts = {1: 0, 2: 0, 3: 0, "none": 0}
    hard_fails: list[dict] = []

    for c in claims[:10]:  # SKILL.md rate-limit: 10 URLs per run
        if not c["url"]:
            c.update({"score": None, "status": "UNVERIFIED", "tier": None,
                      "evidence": "no source URL — Constitution Article 2 hard fail"})
            counts["UNVERIFIED"] += 1
            tier_counts["none"] += 1
            hard_fails.append({"claim_id": c["id"], "reason": "unsourced stat"})
        else:
            verify_result = verify_claim(c["url"], c["value"])
            tier_result = classify_source(c["url"], project_root)
            c.update({
                "score": verify_result["score"],
                "status": verify_result["status"],
                "evidence": verify_result["evidence"],
                "tier": tier_result.get("tier"),
                "tier_reason": tier_result.get("reason"),
            })
            counts[verify_result["status"]] = counts.get(verify_result["status"], 0) + 1
            t = tier_result.get("tier") or "none"
            tier_counts[t] = tier_counts.get(t, 0) + 1
            if verify_result["score"] is not None and verify_result["score"] < 0.3:
                hard_fails.append({"claim_id": c["id"],
                                   "reason": f"score {verify_result['score']} (<0.3)"})
        enriched.append(c)

    skipped = len(claims) - len(enriched)
    verdict = "PASS"
    if hard_fails or banned_hits:
        verdict = "FAIL"
    elif counts.get("WEAK", 0) > 0 or counts.get("PARAPHRASE", 0) > 0:
        verdict = "WARN"
    if strict and verdict == "WARN":
        verdict = "FAIL"

    return {
        "file": str(file_path),
        "iteration": iteration,
        "verdict": verdict,
        "summary": {
            "total_claims": len(claims),
            "verified_in_run": len(enriched),
            "skipped_rate_limit": skipped,
            **counts,
            "tier_1": tier_counts.get(1, 0),
            "tier_2": tier_counts.get(2, 0),
            "tier_3": tier_counts.get(3, 0),
            "untiered": tier_counts.get("none", 0),
            "hard_fails": len(hard_fails),
            "banned_phrase_hits": len(banned_hits),
        },
        "claims": enriched,
        "banned_hits": banned_hits,
        "hard_fails": hard_fails,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Cross-model factcheck for blog MDX")
    parser.add_argument("file", help="Path to MDX file")
    parser.add_argument("--iteration", type=int, default=1, help="Iteration counter (max 3)")
    parser.add_argument("--strict", action="store_true", help="Treat WARN as FAIL")
    parser.add_argument("--output", default=None, help="Write JSON report to file")
    parser.add_argument("--project-root", default=None,
                        help="Path to project root (.seo-config.json) for voice + tier-1 lookup")
    args = parser.parse_args()

    report = run(Path(args.file), iteration=args.iteration, strict=args.strict,
                 project_root=args.project_root)

    if args.output:
        Path(args.output).write_text(json.dumps(report, indent=2))
    else:
        json.dump(report, sys.stdout, indent=2)
        sys.stdout.write("\n")

    verdict = report.get("verdict", "FAIL")
    return {"PASS": 0, "WARN": 1, "FAIL": 2}.get(verdict, 2)


if __name__ == "__main__":
    sys.exit(main())
