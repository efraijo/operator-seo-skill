#!/usr/bin/env python3
"""Universal project-config loader for Celavii SEO + Blog skills.

These skills are designed to run for multiple companies — Celavii, Max-Kick,
Line-by-Line, etc. Hardcoding `celavii.com`, `~/.config/celavii-seo/`, or
`.styles/celavii/voice.json` would break that.

Each project ships a `.seo-config.json` at its root:

    {
      "slug": "celavii",
      "domain": "celavii.com",
      "sitemap": "https://celavii.com/blog/sitemap.xml",
      "content_dir": "content/blog",
      "voice_path": ".styles/celavii/voice.json",
      "silos": ["ai-workflows", "creator-analytics", "industry", "network-intelligence"],
      "cache_dir": null,
      "tier_1_first_party": ["celavii.com"]
    }

Discovery rules:

1. CLI: `--project-root <path>` overrides everything
2. Env: $SEO_PROJECT_ROOT
3. Walk up from cwd looking for `.seo-config.json`
4. Fall back to a stub config (errors will surface where used)

The cache directory defaults to `~/.config/<slug>-seo/` (so multi-tenant
machines stay isolated) unless `cache_dir` is set explicitly.

Usage:
    from project_config import load_config
    cfg = load_config(project_root_arg=args.project_root)
    domain = cfg["domain"]
    voice = cfg["voice_path"]  # absolute path
    cache = cfg["cache_dir"]   # absolute path, exists()
"""
from __future__ import annotations
import json
import os
from pathlib import Path
from typing import Any

CONFIG_FILENAME = ".seo-config.json"
ENV_PROJECT_ROOT = "SEO_PROJECT_ROOT"


def _find_project_root(start: Path) -> Path | None:
    """Walk up from `start` looking for .seo-config.json. Returns None if not found."""
    current = start.resolve()
    for _ in range(20):  # cap depth
        if (current / CONFIG_FILENAME).exists():
            return current
        if current.parent == current:
            return None
        current = current.parent
    return None


def _stub_config(reason: str) -> dict[str, Any]:
    """Minimal config when no .seo-config.json found. Errors surface at use sites."""
    return {
        "slug": "unknown",
        "domain": None,
        "sitemap": None,
        "content_dir": "content/blog",
        "voice_path": None,
        "silos": [],
        "cache_dir": str(Path.home() / ".config" / "openclaw-seo" / "default"),
        "tier_1_first_party": [],
        "_project_root": None,
        "_loaded_from": None,
        "_warning": f"No .seo-config.json found ({reason}); using stub config",
    }


def load_config(project_root_arg: str | None = None) -> dict[str, Any]:
    """Load the project config with the discovery hierarchy.

    Args:
        project_root_arg: Optional CLI override (--project-root)

    Returns a dict with all config keys + absolute paths populated:
        slug, domain, sitemap, content_dir (abs), voice_path (abs or None),
        silos, cache_dir (abs, mkdir-ed), tier_1_first_party,
        _project_root (abs), _loaded_from (path)
    """
    if project_root_arg:
        root = Path(project_root_arg).resolve()
    elif os.environ.get(ENV_PROJECT_ROOT):
        root = Path(os.environ[ENV_PROJECT_ROOT]).resolve()
    else:
        root = _find_project_root(Path.cwd())
        if root is None:
            return _stub_config("not in a project tree")

    config_path = root / CONFIG_FILENAME
    if not config_path.exists():
        return _stub_config(f"no {CONFIG_FILENAME} at {root}")

    try:
        cfg: dict[str, Any] = json.loads(config_path.read_text())
    except Exception as e:
        return _stub_config(f"failed to parse {config_path}: {e}")

    # Resolve paths to absolute
    if cfg.get("content_dir"):
        cfg["content_dir"] = str((root / cfg["content_dir"]).resolve())
    if cfg.get("voice_path"):
        candidate = root / cfg["voice_path"]
        cfg["voice_path"] = str(candidate.resolve()) if candidate.exists() else None

    # Cache dir: explicit > slug-derived > generic
    if not cfg.get("cache_dir"):
        slug = cfg.get("slug", "openclaw")
        cfg["cache_dir"] = str(Path.home() / ".config" / f"{slug}-seo")
    cache = Path(cfg["cache_dir"]).expanduser()
    cache.mkdir(parents=True, exist_ok=True)
    cfg["cache_dir"] = str(cache)

    cfg.setdefault("tier_1_first_party", [])
    cfg.setdefault("silos", [])
    cfg["_project_root"] = str(root)
    cfg["_loaded_from"] = str(config_path)
    return cfg


def add_project_arg(parser) -> None:
    """Adds the standard --project-root argument to an argparse parser."""
    parser.add_argument(
        "--project-root", default=None,
        help=f"Path to project root (containing {CONFIG_FILENAME}). "
             f"Falls back to ${ENV_PROJECT_ROOT}, then walks up from cwd.",
    )


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Inspect resolved project config")
    add_project_arg(parser)
    args = parser.parse_args()
    cfg = load_config(args.project_root)
    print(json.dumps(cfg, indent=2))
