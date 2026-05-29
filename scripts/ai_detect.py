#!/usr/bin/env python3
"""
AI Writing Detection — Deterministic statistical analysis for AI-generated text.

Measures 6 metrics across 3 categories:
  1. Rhythm: burstiness (sentence length variance), consecutive similarity
  2. Vocabulary: TTR (type-token ratio), syllable complexity variance
  3. Readability: per-paragraph readability variance, overall grade level

Uses textstat for readability scoring. Falls back to basic metrics if unavailable.

Usage:
    python ai_detect.py <draft_path>
    python ai_detect.py <draft_path> --format json
    python ai_detect.py <draft_path> --format markdown --save report.md

Exit codes:
    0 = LOW risk (5-6 metrics pass)
    1 = MODERATE risk (3-4 metrics pass)
    2 = HIGH risk (0-2 metrics pass — needs human editing)
"""

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

try:
    import textstat
    HAS_TEXTSTAT = True
except ImportError:
    HAS_TEXTSTAT = False


# =============================================================================
# Text Extraction
# =============================================================================

def extract_body(content: str) -> str:
    """Strip frontmatter, MDX components, images, tables from content."""
    body = re.sub(r'^---.*?---\s*\n', '', content, flags=re.DOTALL)
    body = re.sub(r'<[^>]+>.*?</[^>]+>', '', body, flags=re.DOTALL)
    body = re.sub(r'<[^>]+/?>', '', body)
    body = re.sub(r'!\[.*?\]\(.*?\)', '', body)
    body = re.sub(r'\|.*\|', '', body)
    body = re.sub(r'\*Sources?:.*', '', body)
    body = re.sub(r'^---$', '', body, flags=re.MULTILINE)
    # Strip markdown links but keep anchor text
    body = re.sub(r'\[([^\]]*)\]\([^)]+\)', r'\1', body)
    # Strip markdown formatting
    body = re.sub(r'\*\*([^*]+)\*\*', r'\1', body)
    body = re.sub(r'\*([^*]+)\*', r'\1', body)
    return body


def extract_paragraphs(body: str) -> list[str]:
    """Split body into paragraphs (non-empty blocks separated by blank lines)."""
    blocks = re.split(r'\n\s*\n', body)
    paragraphs = []
    for block in blocks:
        text = block.strip()
        # Skip headings, short fragments, and non-prose
        if not text or text.startswith('#') or len(text) < 40:
            continue
        paragraphs.append(text)
    return paragraphs


def extract_sentences(body: str) -> list[str]:
    """Extract sentences from body text."""
    sentences = re.findall(r'[^.!?]+[.!?]', body)
    return [s.strip() for s in sentences if len(s.strip()) > 10]


def extract_words(body: str) -> list[str]:
    """Extract cleaned word tokens."""
    words = body.lower().split()
    return [w.strip('.,!?;:\'"()[]{}*#>—–') for w in words if len(w) > 1]


# =============================================================================
# Metric Calculators
# =============================================================================

def calc_burstiness(sentences: list[str]) -> dict:
    """Sentence length variance — human writing has high variance."""
    lengths = [len(s.split()) for s in sentences]
    if len(lengths) < 2:
        return {'score': 0, 'pass': False, 'details': {}}

    mean_len = statistics.mean(lengths)
    stdev_len = statistics.stdev(lengths)
    score = stdev_len / mean_len if mean_len > 0 else 0

    short = sum(1 for l in lengths if l <= 10)
    medium = sum(1 for l in lengths if 10 < l <= 20)
    long_s = sum(1 for l in lengths if 20 < l <= 35)
    very_long = sum(1 for l in lengths if l > 35)

    return {
        'score': score,
        'pass': score > 0.4,
        'threshold': 0.4,
        'details': {
            'mean': mean_len,
            'stdev': stdev_len,
            'distribution': {'short': short, 'medium': medium,
                             'long': long_s, 'very_long': very_long},
            'lengths_sample': lengths[:25],
        },
    }


def calc_consecutive_similarity(sentences: list[str]) -> dict:
    """Adjacent sentence length similarity — AI clusters same-length sentences."""
    lengths = [len(s.split()) for s in sentences]
    if len(lengths) < 2:
        return {'score': 1.0, 'pass': False, 'details': {}}

    similar = sum(1 for i in range(1, len(lengths))
                  if abs(lengths[i] - lengths[i - 1]) <= 3)
    ratio = similar / (len(lengths) - 1)

    return {
        'score': ratio,
        'pass': ratio < 0.4,
        'threshold': 0.4,
        'details': {'similar_pairs': similar, 'total_pairs': len(lengths) - 1},
    }


def calc_ttr(words: list[str]) -> dict:
    """Type-Token Ratio — vocabulary diversity."""
    if not words:
        return {'score': 0, 'pass': False, 'details': {}}

    ttr = len(set(words)) / len(words)
    return {
        'score': ttr,
        'pass': ttr > 0.42,
        'threshold': 0.42,
        'details': {'unique_words': len(set(words)), 'total_words': len(words)},
    }


def calc_syllable_variance(sentences: list[str]) -> dict:
    """Per-sentence syllable complexity variance — AI is uniformly mid-complexity."""
    if not HAS_TEXTSTAT or len(sentences) < 3:
        return {'score': 0, 'pass': False, 'skipped': not HAS_TEXTSTAT, 'details': {}}

    complexities = []
    for s in sentences:
        words_in_s = s.split()
        if not words_in_s:
            continue
        total_syllables = sum(textstat.syllable_count(w) for w in words_in_s)
        avg_syllables = total_syllables / len(words_in_s)
        complexities.append(avg_syllables)

    if len(complexities) < 3:
        return {'score': 0, 'pass': False, 'details': {}}

    stdev = statistics.stdev(complexities)
    mean = statistics.mean(complexities)
    cv = stdev / mean if mean > 0 else 0  # Coefficient of variation

    return {
        'score': cv,
        'pass': cv > 0.15,
        'threshold': 0.15,
        'details': {'mean_syllables_per_word': round(mean, 2),
                     'stdev': round(stdev, 3)},
    }


def calc_readability_variance(paragraphs: list[str]) -> dict:
    """Per-paragraph Flesch-Kincaid variance — AI produces uniform readability."""
    if not HAS_TEXTSTAT or len(paragraphs) < 3:
        return {'score': 0, 'pass': False, 'skipped': not HAS_TEXTSTAT, 'details': {}}

    scores = []
    for p in paragraphs:
        try:
            fk = textstat.flesch_kincaid_grade(p)
            if fk > 0:  # Filter nonsense scores
                scores.append(fk)
        except Exception:
            continue

    if len(scores) < 3:
        return {'score': 0, 'pass': False, 'details': {}}

    stdev = statistics.stdev(scores)
    mean = statistics.mean(scores)

    return {
        'score': stdev,
        'pass': stdev > 2.0,
        'threshold': 2.0,
        'details': {
            'mean_grade': round(mean, 1),
            'stdev': round(stdev, 2),
            'paragraph_grades': [round(s, 1) for s in scores],
        },
    }


def calc_overall_readability(body: str) -> dict:
    """Overall readability grade — informational, not a pass/fail metric."""
    if not HAS_TEXTSTAT:
        return {'skipped': True, 'details': {}}

    return {
        'details': {
            'flesch_reading_ease': round(textstat.flesch_reading_ease(body), 1),
            'flesch_kincaid_grade': round(textstat.flesch_kincaid_grade(body), 1),
            'gunning_fog': round(textstat.gunning_fog(body), 1),
            'coleman_liau': round(textstat.coleman_liau_index(body), 1),
            'automated_readability': round(textstat.automated_readability_index(body), 1),
        },
    }


# =============================================================================
# Analysis Engine
# =============================================================================

def analyze(draft_path: Path) -> dict:
    """Run all AI detection metrics on a draft."""
    content = draft_path.read_text(encoding='utf-8')
    body = extract_body(content)
    paragraphs = extract_paragraphs(body)
    sentences = extract_sentences(body)
    words = extract_words(body)

    if len(sentences) < 5:
        return {'error': 'Too few sentences to analyze (need at least 5)'}

    metrics = {
        'burstiness': calc_burstiness(sentences),
        'consecutive_similarity': calc_consecutive_similarity(sentences),
        'ttr': calc_ttr(words),
        'syllable_variance': calc_syllable_variance(sentences),
        'readability_variance': calc_readability_variance(paragraphs),
    }

    readability = calc_overall_readability(body)

    # Count passes (skip metrics that couldn't run)
    active_metrics = {k: v for k, v in metrics.items() if not v.get('skipped')}
    total_pass = sum(1 for v in active_metrics.values() if v.get('pass'))
    total_active = len(active_metrics)

    # Risk level
    pass_ratio = total_pass / total_active if total_active > 0 else 0
    if pass_ratio >= 0.8:
        risk = 'LOW'
    elif pass_ratio >= 0.5:
        risk = 'MODERATE'
    else:
        risk = 'HIGH'

    return {
        'draft': str(draft_path),
        'sentences': len(sentences),
        'words': len(words),
        'paragraphs': len(paragraphs),
        'metrics': metrics,
        'readability': readability,
        'total_pass': total_pass,
        'total_active': total_active,
        'risk': risk,
        'has_textstat': HAS_TEXTSTAT,
    }


# =============================================================================
# Output Formatters
# =============================================================================

def format_text(r: dict) -> str:
    """Format results as human-readable text."""
    lines = []
    lines.append("=== AI WRITING DETECTION METRICS ===")
    lines.append(f"Draft: {r['draft']}")
    lines.append(f"Sentences: {r['sentences']}  Words: {r['words']}  Paragraphs: {r['paragraphs']}")
    if not r['has_textstat']:
        lines.append("NOTE: textstat not installed — readability metrics skipped")
    lines.append("")

    # --- Metric 1: Burstiness ---
    m = r['metrics']['burstiness']
    v = "PASS" if m['pass'] else ("BORDERLINE" if m['score'] > 0.3 else "FAIL")
    lines.append(f"1. BURSTINESS (sentence length variance)")
    lines.append(f"   Score: {m['score']:.3f}  (target: > {m['threshold']})")
    d = m['details']
    lines.append(f"   Mean: {d['mean']:.1f} words  StDev: {d['stdev']:.1f}")
    dist = d['distribution']
    lines.append(f"   Distribution: short={dist['short']} med={dist['medium']} "
                 f"long={dist['long']} vlong={dist['very_long']}")
    lines.append(f"   Verdict: {v}")
    lines.append("")

    # --- Metric 2: Consecutive Similarity ---
    m = r['metrics']['consecutive_similarity']
    v = "PASS" if m['pass'] else ("BORDERLINE" if m['score'] < 0.5 else "FAIL")
    lines.append(f"2. CONSECUTIVE SIMILARITY (adjacent sentence uniformity)")
    lines.append(f"   Score: {m['score']:.3f}  (target: < {m['threshold']})")
    lines.append(f"   Verdict: {v}")
    lines.append("")

    # --- Metric 3: TTR ---
    m = r['metrics']['ttr']
    v = "PASS" if m['pass'] else ("BORDERLINE" if m['score'] > 0.38 else "FAIL")
    lines.append(f"3. TYPE-TOKEN RATIO (vocabulary diversity)")
    lines.append(f"   Score: {m['score']:.3f}  (target: > {m['threshold']})")
    lines.append(f"   Unique: {m['details']['unique_words']} / {m['details']['total_words']}")
    lines.append(f"   Verdict: {v}")
    lines.append("")

    # --- Metric 4: Syllable Variance ---
    m = r['metrics']['syllable_variance']
    if m.get('skipped'):
        lines.append(f"4. SYLLABLE COMPLEXITY VARIANCE — skipped (textstat not installed)")
    else:
        v = "PASS" if m['pass'] else ("BORDERLINE" if m['score'] > 0.10 else "FAIL")
        lines.append(f"4. SYLLABLE COMPLEXITY VARIANCE")
        lines.append(f"   Score: {m['score']:.3f}  (target: > {m['threshold']})")
        lines.append(f"   Mean syllables/word: {m['details']['mean_syllables_per_word']}")
        lines.append(f"   Verdict: {v}")
    lines.append("")

    # --- Metric 5: Readability Variance ---
    m = r['metrics']['readability_variance']
    if m.get('skipped'):
        lines.append(f"5. READABILITY VARIANCE — skipped (textstat not installed)")
    else:
        v = "PASS" if m['pass'] else ("BORDERLINE" if m['score'] > 1.5 else "FAIL")
        lines.append(f"5. READABILITY VARIANCE (per-paragraph Flesch-Kincaid)")
        lines.append(f"   Score: {m['score']:.2f}  (target: > {m['threshold']})")
        d = m['details']
        lines.append(f"   Mean grade: {d['mean_grade']}  StDev: {d['stdev']}")
        grades = d.get('paragraph_grades', [])
        if grades:
            lines.append(f"   Per-paragraph: {grades}")
        lines.append(f"   Verdict: {v}")
    lines.append("")

    # --- Overall Readability (informational) ---
    rd = r.get('readability', {}).get('details', {})
    if rd:
        lines.append(f"READABILITY SCORES (informational):")
        lines.append(f"   Flesch Reading Ease: {rd.get('flesch_reading_ease', 'N/A')}")
        lines.append(f"   Flesch-Kincaid Grade: {rd.get('flesch_kincaid_grade', 'N/A')}")
        lines.append(f"   Gunning Fog: {rd.get('gunning_fog', 'N/A')}")
        lines.append(f"   Coleman-Liau: {rd.get('coleman_liau', 'N/A')}")
        lines.append("")

    # --- Overall ---
    lines.append(f"OVERALL: {r['total_pass']}/{r['total_active']} metrics pass")
    risk = r['risk']
    if risk == 'LOW':
        lines.append(">>> LOW AI DETECTION RISK")
    elif risk == 'MODERATE':
        lines.append(">>> MODERATE AI DETECTION RISK — consider varying sentence rhythm")
    else:
        lines.append(">>> HIGH AI DETECTION RISK — needs human editing pass")

    return '\n'.join(lines)


def format_markdown(r: dict) -> str:
    """Format results as markdown report."""
    lines = []
    lines.append("## AI Writing Detection Report")
    lines.append(f"> Draft: `{r['draft']}`")
    lines.append(f"> Risk: **{r['risk']}** | Metrics: {r['total_pass']}/{r['total_active']} pass")
    lines.append("")
    lines.append("### Metrics")
    lines.append("| # | Metric | Score | Target | Verdict |")
    lines.append("|---|--------|-------|--------|---------|")

    metric_names = {
        'burstiness': ('Burstiness', '>'),
        'consecutive_similarity': ('Consecutive Similarity', '<'),
        'ttr': ('Type-Token Ratio', '>'),
        'syllable_variance': ('Syllable Variance', '>'),
        'readability_variance': ('Readability Variance', '>'),
    }

    for i, (key, (name, direction)) in enumerate(metric_names.items(), 1):
        m = r['metrics'][key]
        if m.get('skipped'):
            lines.append(f"| {i} | {name} | — | — | ⏭️ skipped |")
        else:
            icon = "✅" if m['pass'] else "❌"
            lines.append(f"| {i} | {name} | {m['score']:.3f} | {direction} {m['threshold']} | {icon} |")

    # Readability scores
    rd = r.get('readability', {}).get('details', {})
    if rd:
        lines.append("")
        lines.append("### Readability Scores")
        lines.append("| Metric | Score |")
        lines.append("|--------|-------|")
        for k, v in rd.items():
            name = k.replace('_', ' ').title()
            lines.append(f"| {name} | {v} |")

    lines.extend(["", "---",
                   "*Generated by ai_detect.py — deterministic AI writing analysis*"])
    return '\n'.join(lines)


# =============================================================================
# CLI
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description='Deterministic AI writing detection for blog drafts'
    )
    parser.add_argument('draft', type=Path, help='Path to MDX/MD draft')
    parser.add_argument('--format', choices=['text', 'json', 'markdown'],
                        default='text')
    parser.add_argument('--save', type=Path, help='Save report to file')
    args = parser.parse_args()

    if not args.draft.exists():
        print(f"Error: {args.draft} not found", file=sys.stderr)
        sys.exit(2)

    result = analyze(args.draft)
    if 'error' in result:
        print(result['error'], file=sys.stderr)
        sys.exit(2)

    if args.format == 'json':
        output = json.dumps(result, indent=2, default=str)
    elif args.format == 'markdown':
        output = format_markdown(result)
    else:
        output = format_text(result)

    if args.save:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        args.save.write_text(output, encoding='utf-8')
        print(f"Report saved to {args.save}", file=sys.stderr)

    print(output)

    # Exit code based on risk
    risk = result['risk']
    sys.exit(0 if risk == 'LOW' else (1 if risk == 'MODERATE' else 2))


if __name__ == '__main__':
    main()
