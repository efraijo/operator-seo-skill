#!/usr/bin/env python3
"""
Blog Vocabulary Analyzer — Identifies repeated words dragging down TTR.

Helps target vocabulary diversification edits by showing:
  1. Current TTR and how many unique words are needed to hit target
  2. Top repeated content words (excluding stopwords)
  3. Syllable distribution analysis

Usage:
    python blog_vocab_analyze.py <draft_path>
    python blog_vocab_analyze.py <draft_path> --target-ttr 0.42
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path


STOPWORDS = set(
    'the a an is are was were be been being have has had do does did will would '
    'shall should may might can could to of in for on with at by from as into '
    'through during before after above below and but or nor not so yet both '
    'either neither each every all any few more most other some such no only '
    'own same than too very just because if when while that this these those '
    'it its they their them we our you your who which what how where s re t ve '
    'll d m don doesn didn won wouldn couldn shouldn isn aren wasn weren hasn '
    'haven hadn'.split()
)

# Phase 2B.8 (seo-strategy/v2): canonical anti-slop list sourced from per-project
# voice.json via universal project_config loader. Falls back to embedded list if
# no project config / voice.json. Cited by blogger/references/constitution.md Art. 4.
import sys as _sys
_SEO_SCRIPTS = Path(__file__).resolve().parents[2] / 'seo' / 'scripts'
_sys.path.insert(0, str(_SEO_SCRIPTS))
try:
    from project_config import load_config as _load_config  # noqa: E402
except ImportError:
    _load_config = None  # type: ignore

_FALLBACK_FORBIDDEN = [
    'best in class', 'all-in-one', 'ai-powered', 'leverage', 'cutting-edge',
    'world-class', 'game-changing', 'paradigm shift', 'in conclusion',
    "in today's fast-paced", 'ever-evolving',
]
_FALLBACK_AI_SLOP = [
    'delve', 'tapestry', 'multifaceted', 'navigate the landscape',
    'harness the power', 'dive into', 'in this article we will',
    "let's explore", 'as we move forward',
]


def _load_voice_lists(project_root: str | None = None) -> tuple[list[str], list[str]]:
    """Returns (forbidden_phrases, ai_slop_tells) from project voice.json or fallback."""
    if _load_config is None:
        return _FALLBACK_FORBIDDEN, _FALLBACK_AI_SLOP
    cfg = _load_config(project_root)
    voice_path = cfg.get('voice_path')
    if not voice_path:
        return _FALLBACK_FORBIDDEN, _FALLBACK_AI_SLOP
    try:
        import json as _json
        data = _json.loads(Path(voice_path).read_text())
        return (
            data.get('forbidden_phrases', _FALLBACK_FORBIDDEN),
            data.get('ai_slop_tells', _FALLBACK_AI_SLOP),
        )
    except Exception:
        return _FALLBACK_FORBIDDEN, _FALLBACK_AI_SLOP


# Default lists — loaded from cwd-discovered project at import time.
# Callers wanting a specific project can call _load_voice_lists(project_root).
FORBIDDEN_PHRASES, AI_SLOP_WORDS = _load_voice_lists()


def find_banned_hits(body: str) -> dict:
    """Locate forbidden phrases + AI-slop tells in body text.

    Returns:
      {
        'forbidden': [(phrase, count), ...],
        'ai_slop':   [(phrase, count), ...],
      }
    """
    lowered = body.lower()
    forbidden_hits = [(p, lowered.count(p.lower())) for p in FORBIDDEN_PHRASES if p.lower() in lowered]
    slop_hits = [(p, lowered.count(p.lower())) for p in AI_SLOP_WORDS if p.lower() in lowered]
    return {'forbidden': forbidden_hits, 'ai_slop': slop_hits}


def count_syllables(word: str) -> int:
    """Estimate syllable count for a word."""
    word = word.lower().strip()
    if len(word) <= 3:
        return 1
    count = 0
    vowels = 'aeiouy'
    prev_vowel = False
    for char in word:
        is_vowel = char in vowels
        if is_vowel and not prev_vowel:
            count += 1
        prev_vowel = is_vowel
    if word.endswith('e') and count > 1:
        count -= 1
    if word.endswith('le') and len(word) > 2 and word[-3] not in vowels:
        count += 1
    return max(1, count)


def analyze(draft_path: Path, target_ttr: float = 0.42):
    content = draft_path.read_text(encoding='utf-8')

    # Strip frontmatter
    fm = re.match(r'^---.*?---\s*\n', content, re.DOTALL)
    body = content[fm.end():] if fm else content

    # Strip markdown/HTML
    body = re.sub(r'<[^>]+>', '', body)
    body = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\\1', body)
    body = re.sub(r'[*#|>\-]', '', body)
    body = re.sub(r'PLACEHOLDER:[^\n]*', '', body)

    words = re.findall(r'[a-z]+', body.lower())
    total = len(words)
    unique = len(set(words))
    current_ttr = unique / total if total else 0

    print(f'Total words: {total}')
    print(f'Unique words: {unique}')
    print(f'Current TTR: {current_ttr:.4f}')
    print(f'Target TTR:  {target_ttr}')

    needed_unique = int(target_ttr * total)
    gap = needed_unique - unique
    print(f'Unique needed for target: {needed_unique} (gap: {gap})')
    print()

    # Top repeated content words
    counter = Counter(words)
    filtered = [(w, c) for w, c in counter.most_common(200) if w not in STOPWORDS and c > 2]
    print('TOP REPEATED CONTENT WORDS (candidates for synonym replacement):')
    print(f'{"Word":<25} {"Count":>5}  {"Syllables":>9}  Suggestion')
    print('-' * 75)
    for w, cnt in filtered[:50]:
        syl = count_syllables(w)
        suggestion = ''
        if cnt >= 8:
            suggestion = '<-- HIGH PRIORITY'
        elif cnt >= 5:
            suggestion = '<-- medium priority'
        print(f'{w:<25} {cnt:>5}  {syl:>9}  {suggestion}')

    print()

    # Syllable distribution
    syl_counts = [count_syllables(w) for w in words]
    syl_dist = Counter(syl_counts)
    total_syls = len(syl_counts)
    print('SYLLABLE DISTRIBUTION:')
    for s in sorted(syl_dist.keys()):
        pct = syl_dist[s] / total_syls * 100
        bar = '#' * int(pct)
        print(f'  {s} syllable{"s" if s > 1 else " "}: {syl_dist[s]:>4} ({pct:5.1f}%) {bar}')

    # Mean and stdev
    import statistics
    mean_syl = statistics.mean(syl_counts)
    stdev_syl = statistics.stdev(syl_counts) if len(syl_counts) > 1 else 0
    variance = stdev_syl / mean_syl if mean_syl else 0
    print(f'\n  Mean syllables/word: {mean_syl:.3f}')
    print(f'  Stdev: {stdev_syl:.3f}')
    print(f'  Syllable variance (stdev/mean): {variance:.4f} (target: > 0.15)')

    print()
    print('STRATEGY:')
    if gap > 0:
        print(f'  Replace {gap}+ repeated words with unique synonyms to hit TTR {target_ttr}')
        print(f'  Focus on words with count >= 5 (replacing half their occurrences)')
    else:
        print(f'  TTR target already met!')

    if variance < 0.15:
        mono = syl_dist.get(1, 0)
        poly = sum(syl_dist.get(s, 0) for s in range(3, 10))
        print(f'  Mix in more polysyllabic words ({poly} currently) or monosyllabic ({mono})')
        print(f'  Try: "quintessentially", "disproportionately", "systematically", "infrastructure"')
        print(f'  And: "crux", "hub", "gap", "node", "core", "mesh", "flux", "arc"')

    # Phase 2B.8: anti-slop scan (Constitution Article 4 hard-fail surface)
    print()
    banned = find_banned_hits(body)
    fb, sl = banned['forbidden'], banned['ai_slop']
    if not fb and not sl:
        print('ANTI-SLOP SCAN: clean (no forbidden_phrases or ai_slop_tells found)')
    else:
        print('ANTI-SLOP SCAN: HIGH-severity hits (Constitution Article 4)')
        for phrase, count in fb:
            print(f'  forbidden:  "{phrase}" x{count}')
        for phrase, count in sl:
            print(f'  ai-slop:    "{phrase}" x{count}')
        print('  → blog_preflight.py + fact_checker.py will FAIL on these.')


def main():
    parser = argparse.ArgumentParser(description='Analyze blog vocabulary for TTR improvement')
    parser.add_argument('draft', help='Path to draft (.mdx)')
    parser.add_argument('--target-ttr', type=float, default=0.42, help='Target TTR (default: 0.42)')
    args = parser.parse_args()

    draft_path = Path(args.draft)
    if not draft_path.exists():
        print(f'ERROR: {draft_path} not found', file=sys.stderr)
        sys.exit(1)

    analyze(draft_path, args.target_ttr)


if __name__ == '__main__':
    main()
