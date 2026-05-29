#!/usr/bin/env python3
"""
SEO Strategy Validator — Title, meta description, link audit, slug hygiene.

Complements blog_validate.py (template/structural compliance) and ai_detect.py
(AI-tells). Focuses on subjective-leaning SEO checks that benefit from
deterministic measurement: title power words, meta CTA verbs, internal/external
link counts, anchor text quality, link distribution, slug hygiene, URL dedup.

Loads project config from configs/<project>.json (default: configs/acme.json).

Usage:
    python seo_check.py <draft_path>
    python seo_check.py <draft_path> --config <path>
    python seo_check.py <draft_path> --format json
    python seo_check.py <draft_path> --format markdown

Exit codes:
    0 = PASS (>= 90% of active checks pass)
    1 = WARN (70-89%)
    2 = FAIL (< 70%)
"""

import argparse
import json
import re
import sys
from pathlib import Path
from collections import Counter


# =============================================================================
# Frontmatter & body parsing (lightweight — defers structural to blog_validate)
# =============================================================================

def parse_frontmatter(content: str) -> tuple[dict, str]:
    """Return (frontmatter_dict, body)."""
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if not m:
        return {}, content

    fm_text = m.group(1)
    body = content[m.end():]
    fields = {}
    current_key = None
    current_val = ''
    list_buffer = None

    for line in fm_text.split('\n'):
        key_m = re.match(r'^([a-zA-Z_][a-zA-Z0-9_]*)\s*:\s*(.*)$', line)
        if key_m:
            if current_key:
                fields[current_key] = list_buffer if list_buffer is not None else current_val.strip()
            current_key = key_m.group(1)
            current_val = key_m.group(2).strip()
            list_buffer = None
        elif current_key and re.match(r'^\s*-\s+', line):
            if list_buffer is None:
                list_buffer = []
            list_buffer.append(re.sub(r'^\s*-\s+', '', line).strip())
        elif current_key and (line.startswith('  ') or line.startswith('\t')):
            current_val += ' ' + line.strip()

    if current_key:
        fields[current_key] = list_buffer if list_buffer is not None else current_val.strip()

    cleaned = {}
    for k, v in fields.items():
        if isinstance(v, str):
            v = v.strip()
            if v.startswith('>-'):
                v = v[2:].strip()
            elif v.startswith('>'):
                v = v[1:].strip()
            v = v.strip('"').strip("'")
        cleaned[k] = v

    return cleaned, body


def split_sections(body: str) -> list[tuple[str, str]]:
    """Split body into (heading, content) sections by H2."""
    sections = []
    current_heading = "INTRO"
    current_content = []
    for line in body.split('\n'):
        if re.match(r'^##\s+[^#]', line):
            sections.append((current_heading, '\n'.join(current_content)))
            current_heading = line.lstrip('#').strip()
            current_content = []
        else:
            current_content.append(line)
    sections.append((current_heading, '\n'.join(current_content)))
    return sections


# =============================================================================
# Issue model
# =============================================================================

class Issue:
    def __init__(self, check_id: str, severity: str, message: str,
                 evidence: str = '', fix: str = ''):
        self.check_id = check_id
        self.severity = severity  # 'critical', 'high', 'medium', 'low'
        self.message = message
        self.evidence = evidence
        self.fix = fix

    def to_dict(self):
        d = {'check': self.check_id, 'severity': self.severity, 'message': self.message}
        if self.evidence:
            d['evidence'] = self.evidence
        if self.fix:
            d['fix'] = self.fix
        return d


# =============================================================================
# Check series
# =============================================================================

def check_title(fm: dict, cfg: dict) -> tuple[list[Issue], dict, int, int]:
    """T-series: Title strategy."""
    issues = []
    stats = {}
    title = fm.get('title', '')
    title_cfg = cfg.get('title', {})
    min_len, max_len = title_cfg.get('min_len', 40), title_cfg.get('max_len', 60)
    power_words = [w.lower() for w in title_cfg.get('power_words', [])]

    title_lower = title.lower()
    title_clean = re.sub(r'[^\w\s]', ' ', title_lower)
    title_words = title_clean.split()
    stats['title_length'] = len(title)
    stats['title_word_count'] = len(title_words)

    checks = 0
    passed = 0

    # T1: Length
    checks += 1
    if min_len <= len(title) <= max_len:
        passed += 1
    else:
        issues.append(Issue('T1', 'high',
            f'Title length {len(title)} chars (target {min_len}-{max_len})',
            evidence=f'"{title}"',
            fix=f'Trim to {max_len} or expand to {min_len}'))

    # T2: Power word
    checks += 1
    found_power = [w for w in power_words if w in title_words]
    stats['title_power_words_found'] = found_power
    if found_power:
        passed += 1
    else:
        issues.append(Issue('T2', 'high',
            'Title contains no power word',
            evidence=f'"{title}"',
            fix=f'Add one of: {", ".join(power_words[:8])}'))

    # T3: First-half emphasis (any non-stop content word in first half = pass)
    checks += 1
    if len(title_words) >= 4:
        first_half = title_words[:len(title_words) // 2 + 1]
        stop_words = set(cfg.get('slug', {}).get('stop_words', []))
        meaningful = [w for w in first_half if w not in stop_words and len(w) > 2]
        if meaningful:
            passed += 1
        else:
            issues.append(Issue('T3', 'medium',
                'Title front-loaded with stop words / no meaningful keyword in first half',
                evidence=f'First half: {first_half}',
                fix='Move primary keyword to first half'))
    else:
        passed += 1

    return issues, stats, checks, passed


def check_description(fm: dict, cfg: dict) -> tuple[list[Issue], dict, int, int]:
    """M-series: Meta description strategy."""
    issues = []
    stats = {}
    desc = fm.get('description', '')
    desc_cfg = cfg.get('description', {})
    cta_verbs = [v.lower() for v in desc_cfg.get('cta_verbs', [])]
    require_digit = desc_cfg.get('require_digit', True)

    stats['description_length'] = len(desc)
    desc_lower = desc.lower()
    checks = 0
    passed = 0

    # M1: Contains digit / statistic
    checks += 1
    if not require_digit or re.search(r'\d', desc):
        passed += 1
    else:
        issues.append(Issue('M1', 'high',
            'Meta description has no digit / statistic',
            evidence=f'"{desc[:80]}..."',
            fix='Inject a hard number from the post (year, %, $, count)'))

    # M2: CTA verb
    checks += 1
    found_cta = next((v for v in cta_verbs if re.search(r'\b' + re.escape(v) + r'\b', desc_lower)), None)
    stats['cta_verb_found'] = found_cta
    if found_cta:
        passed += 1
    else:
        issues.append(Issue('M2', 'medium',
            'Meta description has no CTA verb',
            evidence=f'"{desc[:80]}..."',
            fix=f'End with one of: {", ".join(cta_verbs[:6])}'))

    # M3: Length already checked by blog_validate F7 — skip here to avoid duplicate

    return issues, stats, checks, passed


def extract_links(body: str, internal_prefix: str) -> tuple[list[dict], list[dict]]:
    """Extract markdown links from body, classified as internal vs external."""
    internal, external = [], []
    pattern = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    for m in pattern.finditer(body):
        anchor = m.group(1).strip()
        url = m.group(2).strip()
        offset = m.start()
        line_no = body[:offset].count('\n') + 1
        link = {'anchor': anchor, 'url': url, 'line': line_no, 'offset': offset}
        if url.startswith(internal_prefix) or (url.startswith('/') and not url.startswith('//')):
            internal.append(link)
        elif re.match(r'^https?://', url):
            external.append(link)
    return internal, external


def normalize_url(url: str) -> str:
    """Strip fragment and trailing slash for dedup comparison."""
    url = re.sub(r'#.*$', '', url)
    url = re.sub(r'\?.*$', '', url)
    return url.rstrip('/')


def check_links(fm: dict, body: str, cfg: dict) -> tuple[list[Issue], dict, int, int]:
    """L-series: Internal/external link audit."""
    issues = []
    stats = {}
    link_cfg = cfg.get('links', {})
    anchor_cfg = cfg.get('anchor', {})
    internal_prefix = link_cfg.get('internal_prefix', '/blog/')
    self_domain = link_cfg.get('self_domain_pattern', '')

    internal, external = extract_links(body, internal_prefix)
    stats['internal_link_count'] = len(internal)
    stats['external_link_count'] = len(external)

    checks = 0
    passed = 0

    # L1: Internal link count in range
    checks += 1
    imin, imax = link_cfg.get('internal_min', 3), link_cfg.get('internal_max', 10)
    if imin <= len(internal) <= imax:
        passed += 1
    else:
        issues.append(Issue('L1', 'high',
            f'Internal link count: {len(internal)} (target {imin}-{imax})',
            fix=f'{"Add" if len(internal) < imin else "Remove"} internal links'))

    # L2: External link count meets minimum
    checks += 1
    emin = link_cfg.get('external_min', 3)
    if len(external) >= emin:
        passed += 1
    else:
        issues.append(Issue('L2', 'high',
            f'External link count: {len(external)} (need >= {emin})',
            fix='Add citations to authoritative external sources'))

    # L3: No internal URL duplicates
    checks += 1
    int_urls = [normalize_url(l['url']) for l in internal]
    int_dupes = [u for u, c in Counter(int_urls).items() if c > 1]
    if not int_dupes:
        passed += 1
    else:
        issues.append(Issue('L3', 'high',
            f'Duplicate internal URLs: {len(int_dupes)}',
            evidence=', '.join(int_dupes[:3]),
            fix='Keep highest-quality anchor; remove duplicates'))

    # L4: No external URL duplicates
    checks += 1
    ext_urls = [normalize_url(l['url']) for l in external]
    ext_dupes = [u for u, c in Counter(ext_urls).items() if c > 1]
    if not ext_dupes:
        passed += 1
    else:
        issues.append(Issue('L4', 'high',
            f'Duplicate external URLs: {len(ext_dupes)}',
            evidence=', '.join(ext_dupes[:3]),
            fix='Deep-link the second instance to a different page on the same domain'))

    # L5: Anchor text descriptiveness
    checks += 1
    banned = [p.lower() for p in anchor_cfg.get('banned_phrases', [])]
    min_words = anchor_cfg.get('min_words', 2)
    allow_proper_noun = anchor_cfg.get('allow_proper_noun_single_word', True)
    bad_anchors = []
    for link in internal + external:
        anchor = link['anchor'].strip()
        a_lower = anchor.lower()
        if a_lower in banned:
            bad_anchors.append(link)
        elif len(anchor.split()) < min_words:
            tokens = anchor.split()
            # Exception: single-token proper noun (Forbes, Gartner, EMARKETER, Meta)
            if allow_proper_noun and len(tokens) == 1 and tokens[0][:1].isupper():
                continue
            bad_anchors.append(link)
    if not bad_anchors:
        passed += 1
    else:
        issues.append(Issue('L5', 'medium',
            f'Non-descriptive anchor text on {len(bad_anchors)} link(s)',
            evidence='; '.join(f'L{l["line"]}: "{l["anchor"]}"' for l in bad_anchors[:3]),
            fix=f'Use descriptive anchors >= {min_words} words; avoid generic phrases'))

    # L6: No self-links
    checks += 1
    slug = fm.get('slug', '')
    self_refs = []
    for link in internal:
        if slug and slug in link['url']:
            self_refs.append(link)
    if not self_refs:
        passed += 1
    else:
        issues.append(Issue('L6', 'medium',
            f'Self-link found ({len(self_refs)})',
            evidence='; '.join(f'L{l["line"]}: {l["url"]}' for l in self_refs[:2]),
            fix='Remove self-references'))

    # L7: Internal link distribution across H2 sections
    checks += 1
    sections = split_sections(body)
    sections_with_internal = 0
    body_sections = [s for s in sections if s[0] != 'INTRO']
    for heading, content in body_sections:
        if re.search(r'\[[^\]]+\]\(' + re.escape(internal_prefix), content) or \
           re.search(r'\[[^\]]+\]\(/[^)]+\)', content):
            sections_with_internal += 1
    coverage = sections_with_internal / len(body_sections) if body_sections else 0
    stats['internal_link_section_coverage'] = round(coverage, 2)
    min_coverage = link_cfg.get('distribution_min_section_coverage', 0.5)
    if coverage >= min_coverage:
        passed += 1
    else:
        issues.append(Issue('L7', 'medium',
            f'Internal links cover only {sections_with_internal}/{len(body_sections)} sections '
            f'({int(coverage * 100)}%; target >= {int(min_coverage * 100)}%)',
            fix='Spread internal links across more H2 sections'))

    # L8: External link distribution
    checks += 1
    sections_with_external = sum(
        1 for _, c in body_sections
        if re.search(r'\[[^\]]+\]\(https?://', c)
    )
    ext_coverage = sections_with_external / len(body_sections) if body_sections else 0
    stats['external_link_section_coverage'] = round(ext_coverage, 2)
    if ext_coverage >= min_coverage:
        passed += 1
    else:
        issues.append(Issue('L8', 'low',
            f'External links cover only {sections_with_external}/{len(body_sections)} sections '
            f'({int(ext_coverage * 100)}%)',
            fix='Spread citations across more sections'))

    return issues, stats, checks, passed


def check_slug(fm: dict, cfg: dict) -> tuple[list[Issue], dict, int, int]:
    """U-series: Slug / URL hygiene."""
    issues = []
    stats = {}
    slug = fm.get('slug', '')
    slug_cfg = cfg.get('slug', {})
    stats['slug_length'] = len(slug)

    checks = 0
    passed = 0

    # U1: Length
    checks += 1
    max_len = slug_cfg.get('max_len', 75)
    if len(slug) <= max_len:
        passed += 1
    else:
        issues.append(Issue('U1', 'medium', f'Slug length {len(slug)} > {max_len}',
                            evidence=slug, fix=f'Shorten to <= {max_len} chars'))

    # U2: Allowed chars (lowercase, digits, hyphens only)
    checks += 1
    pattern = slug_cfg.get('allowed_chars_pattern', r'^[a-z0-9-]+$')
    if re.match(pattern, slug):
        passed += 1
    else:
        issues.append(Issue('U2', 'high', f'Slug contains disallowed characters',
                            evidence=slug, fix=f'Use lowercase letters, digits, hyphens only'))

    # U3: No date segments
    checks += 1
    if not slug_cfg.get('forbid_dates', True) or not re.search(r'\b(19|20)\d{2}\b', slug):
        passed += 1
    else:
        issues.append(Issue('U3', 'medium', 'Slug contains a year segment',
                            evidence=slug, fix='Remove year from slug; use frontmatter date instead'))

    # U4: Stop word density
    checks += 1
    stop_words = set(slug_cfg.get('stop_words', []))
    slug_tokens = slug.split('-')
    stops_in_slug = [t for t in slug_tokens if t in stop_words]
    stats['slug_stop_words'] = stops_in_slug
    if len(stops_in_slug) <= 1:
        passed += 1
    else:
        issues.append(Issue('U4', 'low',
            f'Slug has {len(stops_in_slug)} stop words: {stops_in_slug}',
            evidence=slug, fix='Remove stop words: ' + ', '.join(stops_in_slug)))

    return issues, stats, checks, passed


# =============================================================================
# Orchestration
# =============================================================================

def run_checks(content: str, cfg: dict) -> dict:
    fm, body = parse_frontmatter(content)
    all_issues = []
    all_stats = {}
    total_checks = 0
    total_passed = 0

    for runner in (check_title, check_description, check_slug):
        issues, stats, c, p = runner(fm, cfg)
        all_issues.extend(issues)
        all_stats.update(stats)
        total_checks += c
        total_passed += p

    issues, stats, c, p = check_links(fm, body, cfg)
    all_issues.extend(issues)
    all_stats.update(stats)
    total_checks += c
    total_passed += p

    pct = (total_passed / total_checks * 100) if total_checks else 0
    if pct >= 90:
        verdict = 'PASS'
    elif pct >= 70:
        verdict = 'WARN'
    else:
        verdict = 'FAIL'

    return {
        'project': cfg.get('project', 'unknown'),
        'verdict': verdict,
        'pct': round(pct, 1),
        'total_checks': total_checks,
        'total_passed': total_passed,
        'stats': all_stats,
        'issues': [i.to_dict() for i in all_issues],
    }


# =============================================================================
# Output formatters
# =============================================================================

def format_markdown(result: dict, draft_path: str) -> str:
    lines = [
        '## SEO Strategy Check',
        f'> Draft: `{draft_path}`',
        f'> Project: **{result["project"]}** | Verdict: **{result["verdict"]}** '
        f'({result["total_passed"]}/{result["total_checks"]} = {result["pct"]}%)',
        '',
    ]

    if result['stats']:
        lines.append('### Stats')
        for k, v in result['stats'].items():
            lines.append(f'- `{k}`: {v}')
        lines.append('')

    if result['issues']:
        lines.append('### Issues')
        lines.append('| Severity | Check | Message | Fix |')
        lines.append('|---|---|---|---|')
        sev_order = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}
        for issue in sorted(result['issues'], key=lambda i: sev_order.get(i['severity'], 9)):
            sev = issue['severity'].upper()
            msg = issue['message'].replace('|', '\\|')
            fix = issue.get('fix', '—').replace('|', '\\|')
            lines.append(f'| {sev} | {issue["check"]} | {msg} | {fix} |')
    else:
        lines.append('### Issues')
        lines.append('_No issues found._')

    return '\n'.join(lines)


# =============================================================================
# CLI
# =============================================================================

DEFAULT_CONFIG = Path(__file__).parent.parent / 'configs' / 'acme.json'


def main():
    parser = argparse.ArgumentParser(description='SEO strategy validator (complements blog_validate.py)')
    parser.add_argument('draft', type=Path, help='Path to .mdx draft')
    parser.add_argument('--config', type=Path, default=DEFAULT_CONFIG,
                        help=f'Project config JSON (default: {DEFAULT_CONFIG.name})')
    parser.add_argument('--format', choices=['json', 'markdown'], default='json')
    args = parser.parse_args()

    if not args.draft.exists():
        print(f'ERROR: draft not found: {args.draft}', file=sys.stderr)
        sys.exit(2)
    if not args.config.exists():
        print(f'ERROR: config not found: {args.config}', file=sys.stderr)
        sys.exit(2)

    cfg = json.loads(args.config.read_text())
    content = args.draft.read_text()
    result = run_checks(content, cfg)

    if args.format == 'json':
        print(json.dumps(result, indent=2))
    else:
        print(format_markdown(result, str(args.draft)))

    if result['verdict'] == 'PASS':
        sys.exit(0)
    elif result['verdict'] == 'WARN':
        sys.exit(1)
    else:
        sys.exit(2)


if __name__ == '__main__':
    main()
