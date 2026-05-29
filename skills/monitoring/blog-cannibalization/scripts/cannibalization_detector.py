#!/usr/bin/env python3
"""Embedding-based blog cannibalization detector (Acme SEO + Blog skills).

Phase 2C of seo-strategy/v2. Universal — works for any project with a
`.seo-config.json` at its root. Reuses `gemini-embedding-2-preview` (768 dim)
matching the canonical pattern at
`social_listener/supabase/functions/_shared/embedding-provider.ts`.

This script is the Python port of that provider, scoped to the cannibalization
use case (corpus pairwise similarity, not search retrieval).

Pipeline:
  1. Discover MDX files in the project's content_dir (skip drafts/archive/, <500 words)
  2. Build focal extract per post: title + description + h1 + h2 list + first ~1500 words
  3. Embed each focal extract via Gemini batchEmbedContents (taskType=SEMANTIC_SIMILARITY,
     dim=768). Cache by content hash in <cache_dir>/cannibalization/embeddings.json.
  4. Compute pairwise cosine similarity. (L2-normalized → cosine == dot product.)
  5. Apply thresholds (default ≥0.85 HIGH, 0.75-0.85 MEDIUM) — overridable via --thresholds.
  6. Emit JSON report with merge / differentiate / canonical / no-action recommendations.

Modes:
  --audit              Full corpus pairwise audit (default)
  --check <file>       Compare one MDX against the rest of the corpus
  --recompute          Force re-embed all (ignore cache)
  --thresholds high=X,medium=Y   Override severity cutoffs

Constitution: blogger/references/constitution.md Article 7 (cosine ≥0.85 = cannibalization).
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
SEO_SCRIPTS = SCRIPT_DIR.parents[2] / "seo" / "scripts"
sys.path.insert(0, str(SEO_SCRIPTS))
from project_config import load_config, add_project_arg  # noqa: E402

GEMINI_API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"
DEFAULT_MODEL = "gemini-embedding-2-preview"
DEFAULT_DIM = 768
TASK_TYPE = "SEMANTIC_SIMILARITY"
MAX_BATCH = 100
MIN_WORDS = 500
FOCAL_WORD_BUDGET = 1400  # leaves room for title/headings under 2048-token cap

DEFAULT_THRESHOLDS = {"high": 0.85, "medium": 0.75}


# ---------------------------------------------------------------------------
# MDX extraction
# ---------------------------------------------------------------------------

def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Return (frontmatter_dict, body)."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end < 0:
        return {}, text
    fm_block = text[3:end]
    body = text[end + 4:]
    fm: dict[str, Any] = {}
    for line in fm_block.splitlines():
        m = re.match(r"^([a-zA-Z_][\w-]*):\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip().strip("'\"")
            fm[key] = val
    return fm, body


def extract_focal_text(mdx_path: Path) -> tuple[str, dict[str, Any]] | None:
    """Build the focal extract for embedding. Returns (text, meta) or None if too short."""
    raw = mdx_path.read_text(encoding="utf-8", errors="replace")
    fm, body = parse_frontmatter(raw)
    # Strip MDX/JSX components, code fences, html tags for word count
    cleaned = re.sub(r"```.*?```", " ", body, flags=re.S)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cleaned)
    words = re.findall(r"\w+", cleaned)
    if len(words) < MIN_WORDS:
        return None

    # Pull H1 / H2s from body
    h1 = ""
    h2s: list[str] = []
    for line in body.splitlines():
        m1 = re.match(r"^#\s+(.+)$", line)
        m2 = re.match(r"^##\s+(.+)$", line)
        if m1 and not h1:
            h1 = m1.group(1).strip()
        elif m2:
            h2s.append(m2.group(1).strip())

    # First ~FOCAL_WORD_BUDGET words of cleaned body
    intro = " ".join(words[:FOCAL_WORD_BUDGET])

    parts = [
        f"Title: {fm.get('title', '')}",
        f"Description: {fm.get('description', '')}",
        f"H1: {h1}",
        f"Sections: {' | '.join(h2s[:15])}",
        intro,
    ]
    focal = "\n\n".join(p for p in parts if p.strip())
    meta = {
        "slug": fm.get("slug", mdx_path.stem),
        "silo": fm.get("silo", ""),
        "title": fm.get("title", ""),
        "description": fm.get("description", ""),
        "word_count": len(words),
        "h1": h1,
        "h2_count": len(h2s),
    }
    return focal, meta


def discover_mdx(content_dir: Path) -> list[Path]:
    """All MDX under content_dir, excluding drafts/archive/ and visuals/."""
    if not content_dir.exists():
        return []
    files: list[Path] = []
    for p in content_dir.rglob("*.mdx"):
        if any(part in {"archive", "visuals", "node_modules", ".git"} for part in p.parts):
            continue
        files.append(p)
    return sorted(files)


# ---------------------------------------------------------------------------
# Gemini embedding (Python port of social_listener embedding-provider.ts)
# ---------------------------------------------------------------------------

def embed_batch(texts: list[str], api_key: str, model: str = DEFAULT_MODEL,
                dim: int = DEFAULT_DIM, retries: int = 3) -> list[list[float]]:
    if not texts:
        return []
    out: list[list[float]] = []
    for i in range(0, len(texts), MAX_BATCH):
        chunk = texts[i:i + MAX_BATCH]
        out.extend(_embed_chunk(chunk, api_key, model, dim, retries))
    return out


def _embed_chunk(texts: list[str], api_key: str, model: str, dim: int,
                 retries: int) -> list[list[float]]:
    url = f"{GEMINI_API_BASE}/{model}:batchEmbedContents"
    body = {
        "requests": [
            {
                "model": f"models/{model}",
                "content": {"parts": [{"text": t}]},
                "taskType": TASK_TYPE,
                "outputDimensionality": dim,
            }
            for t in texts
        ]
    }
    payload = json.dumps(body).encode()
    last_err: Exception | None = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(
                url, data=payload, method="POST",
                headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=120) as resp:
                data = json.loads(resp.read())
            embeds = data.get("embeddings", [])
            if len(embeds) != len(texts):
                raise RuntimeError(f"batch returned {len(embeds)} ≠ {len(texts)} requested")
            return [e["values"] for e in embeds]
        except (urllib.error.HTTPError, urllib.error.URLError, RuntimeError, json.JSONDecodeError) as e:
            last_err = e
            if attempt < retries:
                time.sleep(2 ** attempt)
    raise RuntimeError(f"Gemini batchEmbedContents failed after {retries + 1} attempts: {last_err}")


# ---------------------------------------------------------------------------
# Cache
# ---------------------------------------------------------------------------

def cache_path(cache_dir: str) -> Path:
    p = Path(cache_dir) / "cannibalization" / "embeddings.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def load_cache(cache_dir: str) -> dict[str, Any]:
    p = cache_path(cache_dir)
    if p.exists():
        try:
            return json.loads(p.read_text())
        except Exception:
            return {}
    return {}


def save_cache(cache_dir: str, cache: dict[str, Any]) -> None:
    cache_path(cache_dir).write_text(json.dumps(cache))


def content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


# ---------------------------------------------------------------------------
# Cosine similarity (vectors are L2-normalized by Gemini → dot product)
# ---------------------------------------------------------------------------

def cosine(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


# ---------------------------------------------------------------------------
# Main analysis
# ---------------------------------------------------------------------------

def parse_thresholds(s: str | None) -> dict[str, float]:
    if not s:
        return DEFAULT_THRESHOLDS.copy()
    out = DEFAULT_THRESHOLDS.copy()
    for part in s.split(","):
        if "=" not in part:
            continue
        k, v = part.split("=", 1)
        try:
            out[k.strip()] = float(v.strip())
        except ValueError:
            pass
    return out


def severity(score: float, thresholds: dict[str, float]) -> str:
    if score >= thresholds["high"]:
        return "HIGH"
    if score >= thresholds["medium"]:
        return "MEDIUM"
    return "CLEAN"


def recommend(score: float, thresholds: dict[str, float]) -> str:
    if score >= thresholds["high"]:
        return "MERGE_OR_CANONICAL"
    if score >= thresholds["medium"]:
        return "DIFFERENTIATE"
    return "NO_ACTION"


def collect_corpus(files: list[Path]) -> dict[str, dict[str, Any]]:
    corpus: dict[str, dict[str, Any]] = {}
    skipped: list[str] = []
    for f in files:
        item = extract_focal_text(f)
        if item is None:
            skipped.append(str(f))
            continue
        focal, meta = item
        meta["path"] = str(f)
        meta["focal_hash"] = content_hash(focal)
        corpus[str(f)] = {"focal": focal, "meta": meta}
    return corpus, skipped  # type: ignore


def ensure_embeddings(corpus: dict[str, dict[str, Any]], cache_dir: str,
                       api_key: str, recompute: bool) -> dict[str, list[float]]:
    cache = {} if recompute else load_cache(cache_dir)
    embeddings: dict[str, list[float]] = {}
    to_embed_paths: list[str] = []
    to_embed_texts: list[str] = []
    for path, item in corpus.items():
        h = item["meta"]["focal_hash"]
        if h in cache:
            embeddings[path] = cache[h]
        else:
            to_embed_paths.append(path)
            to_embed_texts.append(item["focal"])
    if to_embed_texts:
        new_vecs = embed_batch(to_embed_texts, api_key)
        for path, vec in zip(to_embed_paths, new_vecs):
            embeddings[path] = vec
            cache[corpus[path]["meta"]["focal_hash"]] = vec
        save_cache(cache_dir, cache)
    return embeddings


def audit(corpus: dict[str, dict[str, Any]], embeddings: dict[str, list[float]],
          thresholds: dict[str, float]) -> list[dict[str, Any]]:
    """Pairwise comparison; return findings sorted by severity desc."""
    paths = list(corpus.keys())
    findings: list[dict[str, Any]] = []
    for i in range(len(paths)):
        for j in range(i + 1, len(paths)):
            pa, pb = paths[i], paths[j]
            score = cosine(embeddings[pa], embeddings[pb])
            sev = severity(score, thresholds)
            if sev == "CLEAN":
                continue
            findings.append({
                "post_a": corpus[pa]["meta"]["slug"],
                "post_b": corpus[pb]["meta"]["slug"],
                "silo_a": corpus[pa]["meta"]["silo"],
                "silo_b": corpus[pb]["meta"]["silo"],
                "title_a": corpus[pa]["meta"]["title"],
                "title_b": corpus[pb]["meta"]["title"],
                "cosine": round(score, 4),
                "severity": sev,
                "recommendation": recommend(score, thresholds),
                "path_a": pa,
                "path_b": pb,
            })
    findings.sort(key=lambda f: f["cosine"], reverse=True)
    return findings


def check_one(target: Path, corpus: dict[str, dict[str, Any]],
              embeddings: dict[str, list[float]], thresholds: dict[str, float]
              ) -> list[dict[str, Any]]:
    target_path = str(target.resolve())
    if target_path not in corpus:
        return []
    findings: list[dict[str, Any]] = []
    for path in corpus:
        if path == target_path:
            continue
        score = cosine(embeddings[target_path], embeddings[path])
        sev = severity(score, thresholds)
        if sev == "CLEAN":
            continue
        findings.append({
            "target": corpus[target_path]["meta"]["slug"],
            "compared": corpus[path]["meta"]["slug"],
            "cosine": round(score, 4),
            "severity": sev,
            "recommendation": recommend(score, thresholds),
            "path": path,
        })
    findings.sort(key=lambda f: f["cosine"], reverse=True)
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Embedding-based blog cannibalization detector")
    add_project_arg(parser)
    parser.add_argument("--check", default=None, help="MDX file to compare against rest of corpus")
    parser.add_argument("--audit", action="store_true", help="Full pairwise audit (default)")
    parser.add_argument("--recompute", action="store_true", help="Ignore cache; re-embed all")
    parser.add_argument("--thresholds", default=None, help="e.g. high=0.85,medium=0.75")
    parser.add_argument("--output", default=None, help="Write JSON report to file")
    args = parser.parse_args()

    cfg = load_config(args.project_root)
    if cfg.get("_warning"):
        print(f"WARNING: {cfg['_warning']}", file=sys.stderr)
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY not set", file=sys.stderr)
        return 2

    content_dir = Path(cfg.get("content_dir", "content/blog"))
    if not content_dir.is_absolute():
        content_dir = (Path(cfg.get("_project_root") or ".") / content_dir).resolve()
    files = discover_mdx(content_dir)
    if not files:
        print(f"No MDX files in {content_dir}", file=sys.stderr)
        return 2

    corpus_skipped = collect_corpus(files)
    corpus, skipped = corpus_skipped  # type: ignore
    thresholds = parse_thresholds(args.thresholds)
    embeddings = ensure_embeddings(corpus, cfg["cache_dir"], api_key, args.recompute)

    if args.check:
        target = Path(args.check).resolve()
        findings = check_one(target, corpus, embeddings, thresholds)
        report = {"mode": "check", "target": str(target),
                  "findings": findings, "skipped": skipped, "thresholds": thresholds}
    else:
        findings = audit(corpus, embeddings, thresholds)
        report = {"mode": "audit", "project": cfg.get("slug"),
                  "corpus_size": len(corpus), "skipped": skipped,
                  "thresholds": thresholds, "summary": {
                      "high": sum(1 for f in findings if f["severity"] == "HIGH"),
                      "medium": sum(1 for f in findings if f["severity"] == "MEDIUM"),
                      "total_findings": len(findings),
                  }, "findings": findings}

    out = json.dumps(report, indent=2)
    if args.output:
        Path(args.output).write_text(out)
    else:
        print(out)

    high_count = sum(1 for f in findings if f["severity"] == "HIGH")
    return 2 if high_count > 0 else (1 if findings else 0)


if __name__ == "__main__":
    sys.exit(main())
