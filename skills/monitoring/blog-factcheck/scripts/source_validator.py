#!/usr/bin/env python3
"""Source-tier classifier for Acme blog factcheck.

Phase 2B of seo-strategy/v2. Classifies a source URL into:
  Tier 1: peer-reviewed, primary platform analytics, first-party Acme, IMH 2026
  Tier 2: vendor research with methodology disclosure
  Tier 3: practitioner blogs, news roundups, secondary aggregators

Usage:
  python source_validator.py <url>
  python source_validator.py --batch < urls.txt

Returns JSON:
  {"url": "...", "tier": 1|2|3, "domain": "...", "reason": "..."}

Constitution: blog-factcheck Article 2 (sourced claims) + factcheck SKILL.md Step 4.
"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

# Universal: load tier_1_first_party from project config (.seo-config.json).
# Falls back to the curated industry Tier 1 list below if no project config.
SCRIPT_DIR = Path(__file__).resolve().parent
SEO_SCRIPTS = SCRIPT_DIR.parents[2] / "seo" / "scripts"
sys.path.insert(0, str(SEO_SCRIPTS))
try:
    from project_config import load_config  # noqa: E402
except ImportError:  # script can still run standalone
    load_config = None  # type: ignore

# Curated industry Tier 1 — peer-reviewed / primary platform / IMH.
# Per-project first-party domains (e.g. acme.com, your-project.com) are added
# at runtime from `.seo-config.json#tier_1_first_party`.
INDUSTRY_TIER_1 = {
    # Peer-reviewed / academic
    "nature.com", "arxiv.org", "ssrn.com", "ieeexplore.ieee.org",
    "pubmed.ncbi.nlm.nih.gov", "scholar.google.com", "jstor.org",
    # Platform primary
    "developers.google.com", "support.google.com",
    "business.tiktok.com", "newsroom.tiktok.com",
    "business.instagram.com", "about.instagram.com",
    "business.x.com", "developer.x.com",
    "business.linkedin.com",
    "creators.youtube.com", "youtube.com/creators",
    # Industry-canonical attribution
    "influencermarketinghub.com",
}


def build_tier_1_domains(project_root_arg: str | None = None) -> set[str]:
    """Industry Tier 1 + per-project first-party domains from .seo-config.json."""
    domains = set(INDUSTRY_TIER_1)
    if load_config is None:
        return domains
    cfg = load_config(project_root_arg)
    for d in cfg.get("tier_1_first_party", []) or []:
        domains.add(d.lower().lstrip("www."))
    return domains


# Module-level: populated lazily on first classify() call to avoid load on import.
TIER_1_DOMAINS: set[str] | None = None

TIER_2_DOMAINS = {
    # Reputable vendor research with methodology
    "buffer.com", "sproutsocial.com", "socialinsider.io",
    "vidiq.com", "animalz.co", "backlinko.com", "ahrefs.com",
    "semrush.com", "moz.com", "searchenginejournal.com",
    "searchengineland.com", "hubspot.com",
    # Recognized creator-economy research
    "hypeauditor.com", "modash.io", "later.com", "creatorhandbook.net",
    "creatoreconomy.so",
    # Marketing analyst studies
    "emarketer.com", "statista.com", "gartner.com", "forrester.com",
    "edelman.com",
}


def domain_of(url: str) -> str:
    parsed = urlparse(url)
    host = (parsed.netloc or "").lower()
    if host.startswith("www."):
        host = host[4:]
    return host


def classify(url: str, project_root: str | None = None) -> dict:
    global TIER_1_DOMAINS
    if TIER_1_DOMAINS is None:
        TIER_1_DOMAINS = build_tier_1_domains(project_root)
    if not url or not url.startswith(("http://", "https://")):
        return {"url": url, "tier": None, "domain": "", "reason": "invalid URL"}
    domain = domain_of(url)
    if domain in TIER_1_DOMAINS:
        return {"url": url, "tier": 1, "domain": domain, "reason": "Tier 1: primary/peer-reviewed/first-party"}
    if domain in TIER_2_DOMAINS:
        return {"url": url, "tier": 2, "domain": domain, "reason": "Tier 2: vendor research"}
    for t1 in TIER_1_DOMAINS:
        if domain.endswith("." + t1):
            return {"url": url, "tier": 1, "domain": domain, "reason": f"Tier 1: subdomain of {t1}"}
    for t2 in TIER_2_DOMAINS:
        if domain.endswith("." + t2):
            return {"url": url, "tier": 2, "domain": domain, "reason": f"Tier 2: subdomain of {t2}"}
    return {"url": url, "tier": 3, "domain": domain, "reason": "Tier 3: practitioner / news / aggregator (attribution required)"}


def main() -> int:
    parser = argparse.ArgumentParser(description="Classify source URL into Tier 1/2/3")
    parser.add_argument("url", nargs="?", help="URL to classify")
    parser.add_argument("--batch", action="store_true", help="Read URLs from stdin (one per line)")
    parser.add_argument("--project-root", default=None,
                        help="Path to project root (.seo-config.json) for first-party domains")
    args = parser.parse_args()

    if args.batch:
        results = [classify(line.strip(), args.project_root) for line in sys.stdin if line.strip()]
        json.dump(results, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0
    if not args.url:
        parser.error("URL required (or use --batch)")
    json.dump(classify(args.url, args.project_root), sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
