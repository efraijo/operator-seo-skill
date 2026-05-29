#!/usr/bin/env python3
"""
Blog Source Verifier — Cross-references draft claims against the research packet.

Catches hallucinated stats, wrong timelines, unsourced claims, and unvetted URLs
BEFORE the LLM critic sees the draft.

Usage:
    python blog_source_verify.py <draft_path> <packet1> [<packet2> ...]
    python blog_source_verify.py <draft_path> <packet1> <packet2> --format markdown
    python blog_source_verify.py <draft_path> <packet1> --format json

Exit codes:
    0 = PASS (all claims traceable)
    1 = WARN (minor issues, proceed with caution)
    2 = FAIL (untraceable claims found, must fix)
"""

import argparse
import json
import re
import sys
from pathlib import Path


# =============================================================================
# Research Packet Parser
# =============================================================================

def parse_research_packet(packet_path: Path) -> dict:
    """Parse a research packet and extract sources, stats, and URLs."""
    content = packet_path.read_text(encoding='utf-8')
    result = {
        'sources': [],       # [{name, tier, url, year}]
        'stats': [],         # [{value, text, source}]
        'source_urls': set(),  # All external URLs from Source Inventory
        'stat_numbers': {},  # {normalized_number: stat_text}
    }

    # -------------------------------------------------------------------------
    # Parse Source Inventory — flexible header matching
    # Matches: "## Source Inventory", "## 2. Source Inventory", etc.
    # -------------------------------------------------------------------------
    source_section = re.search(
        r'## (?:\d+\.\s*)?Source Inventory\s*\n(.*?)(?=\n## |\Z)',
        content, re.DOTALL
    )
    if source_section:
        for line in source_section.group(1).strip().split('\n'):
            line = line.strip()
            if not line or not re.match(r'^\d+\.', line):
                continue
            # Extract name
            name_match = re.search(r'\*\*([^*]+)\*\*', line)
            name = name_match.group(1) if name_match else ''
            # Extract tier
            tier_match = re.search(r'Tier\s+(\d+)', line)
            tier = int(tier_match.group(1)) if tier_match else 0
            # Extract URL — matches [URL](https://...), inline (https://...), or bare https://...
            url_match = re.search(r'\[URL\]\((https?://[^)]+)\)', line)
            if not url_match:
                url_match = re.search(r'\((https?://[^)]+)\)', line)
            if not url_match:
                url_match = re.search(r'(https?://\S+)', line)
            url = url_match.group(1).rstrip('.,;)') if url_match else ''
            # Extract year
            year_match = re.search(r',\s*(20\d{2})\s*,', line)
            if not year_match:
                year_match = re.search(r'(20\d{2})', line)
            year = year_match.group(1) if year_match else ''

            if name:
                result['sources'].append({
                    'name': name, 'tier': tier, 'url': url, 'year': year
                })
            if url:
                result['source_urls'].add(normalize_url(url))

    # Also extract URLs from *Sources:* lines and inline markdown links anywhere
    for m in re.finditer(r'\[(?:[^\]]*)\]\((https?://[^)]+)\)', content):
        result['source_urls'].add(normalize_url(m.group(1)))

    # Also extract bare URLs anywhere in the packet (not inside markdown links)
    for m in re.finditer(r'(?<!\()(https?://\S+)', content):
        url = m.group(1).rstrip('.,;)')
        result['source_urls'].add(normalize_url(url))

    # -------------------------------------------------------------------------
    # Parse statistics sections — flexible header matching
    # Matches: "## Statistics", "## 1. 2025-2026 Industry Deep-Dive Statistics",
    #          "## Chart Data", "## 3. Visual Media Data Points", etc.
    # -------------------------------------------------------------------------
    stat_keywords = [
        'Statistics', 'Stats', 'Chart Data', 'Competitive SERP Analysis',
        'Acme Differentiators', 'Recommendations', 'Industry',
        'Visual Media', 'Key.*Trends',
    ]
    # Find ALL ## sections
    sections = re.finditer(r'## (?:\d+\.\s*)?([^\n]+)\n(.*?)(?=\n## |\Z)',
                           content, re.DOTALL)
    for sec in sections:
        header = sec.group(1).strip()
        body = sec.group(2)
        # Check if header matches any of our stat-bearing keywords
        is_stat_section = any(
            re.search(kw, header, re.IGNORECASE) for kw in stat_keywords
        )
        if not is_stat_section:
            continue
        for line in body.strip().split('\n'):
            line = line.strip()
            if not line:
                continue
            # Extract all numbers from the line
            numbers = extract_numbers(line)
            source_match = re.search(r'\(([^)]+)\)', line)
            source = source_match.group(1) if source_match else ''

            if numbers:
                result['stats'].append({
                    'text': line,
                    'numbers': numbers,
                    'source': source,
                })
                # Index numbers for fast lookup
                for num in numbers:
                    result['stat_numbers'][num] = line

    return result


def normalize_url(url: str) -> str:
    """Normalize URL for comparison (strip trailing slash, lowercase domain)."""
    url = url.rstrip('/')
    # Lowercase the domain portion only
    match = re.match(r'(https?://)([^/]+)(.*)', url)
    if match:
        return match.group(1) + match.group(2).lower() + match.group(3)
    return url.lower()


def extract_numbers(text: str) -> list[str]:
    """Extract all significant numbers from text (percentages, dollars, counts)."""
    numbers = []
    # Percentages: 45%, 29.22%, 58.5%
    for m in re.finditer(r'(\d+(?:\.\d+)?)\s*%', text):
        numbers.append(m.group(1) + '%')
    # Dollar amounts: $1.2 trillion, $246.16 billion, $246.16B, $50k, $50,000
    for m in re.finditer(r'\$\s*(\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?)\s*(trillion|billion|million|thousand|T|B|M|k)?', text, re.IGNORECASE):
        val = m.group(1).replace(',', '')
        unit = (m.group(2) or '').lower()
        if unit == 'k' or unit == 'thousand':
            numbers.append(f'${val}k')
        else:
            numbers.append(f'${val}{unit}')
    # Multipliers: 3x, 5x
    for m in re.finditer(r'(\d+)x\b', text):
        numbers.append(m.group(1) + 'x')
    # Large plain numbers: 246.16, 29000, etc.
    for m in re.finditer(r'(?<!\$)(?<!\.)(\d{2,}(?:\.\d+)?)\b(?!%|x)', text):
        num = m.group(1)
        if float(num) >= 10:  # Only significant numbers
            numbers.append(num)
    return numbers


# =============================================================================
# Draft Analyzer
# =============================================================================

def analyze_draft(draft_path: Path) -> dict:
    """Extract claims, URLs, and numbers from the draft."""
    content = draft_path.read_text(encoding='utf-8')

    # Split frontmatter and body
    fm_match = re.match(r'^---\s*\n.*?\n---\s*\n', content, re.DOTALL)
    body = content[fm_match.end():] if fm_match else content
    body_offset = content[:fm_match.end()].count('\n') + 1 if fm_match else 1
    lines = body.split('\n')

    result = {
        'external_urls': [],   # [{url, line, anchor_text}]
        'numeric_claims': [],  # [{number, line, context, has_source}]
        'lines': lines,
        'body_offset': body_offset,
    }

    for i, line in enumerate(lines):
        line_num = body_offset + i

        # Extract external URLs (markdown links)
        for m in re.finditer(r'\[([^\]]*)\]\((https?://[^)]+)\)', line):
            anchor = m.group(1)
            url = m.group(2)
            result['external_urls'].append({
                'url': url,
                'normalized': normalize_url(url),
                'line': line_num,
                'anchor_text': anchor,
            })

        # Skip lines that aren't factual claims: CitationCapsules, images,
        # table source captions, table rows, table separators, bullet lists
        # with component breakdowns (e.g., "Authenticity (40%)")
        stripped = line.strip()
        if (stripped.startswith('<CitationCapsule>') or
            stripped.startswith('![') or
            stripped.startswith('*Source:') or
            stripped.startswith('*Sources:') or
            stripped.startswith('|') or
            stripped.startswith('- **') and re.search(r'\(\d+%\)', stripped)):
            continue

        # Extract numeric claims from body text and headings
        # Percentages (skip range patterns like "30-50%" — they're estimates, not precise claims)
        for m in re.finditer(r'(\d+(?:\.\d+)?)\s*%', line):
            # Check if this number is part of a range (e.g., "30-50%", "5% - 8%")
            before = line[max(0, m.start()-5):m.start()]
            after = line[m.end():m.end()+5]
            if re.search(r'\d+\s*[-–]\s*$', before) or re.search(r'^\s*[-–]\s*\d', after):
                continue  # Part of a range — skip
            context = line.strip()[:120]
            full_context = line.strip()
            # Check if there's a source link nearby (within 200 chars)
            nearby = line[max(0, m.start()-100):m.end()+100]
            has_source = bool(re.search(r'\[.*?\]\(https?://', nearby))
            result['numeric_claims'].append({
                'number': m.group(1) + '%',
                'raw_value': float(m.group(1)),
                'line': line_num,
                'context': context,
                'full_context': full_context,
                'has_source': has_source,
            })

        # Dollar amounts
        for m in re.finditer(r'\$\s*(\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?)\s*(trillion|billion|million|thousand|T|B|M|k)?', line, re.IGNORECASE):
            context = line.strip()[:120]
            full_context = line.strip()
            nearby = line[max(0, m.start()-100):m.end()+100]
            has_source = bool(re.search(r'\[.*?\]\(https?://', nearby))
            val = m.group(1).replace(',', '')
            unit = (m.group(2) or '').lower()
            num_label = f'${val}{" " + unit if unit else ""}'
            if unit == 'k' or unit == 'thousand':
                num_label = f'${val}k'
            result['numeric_claims'].append({
                'number': num_label,
                'raw_value': float(val) * (1000 if unit in ('k', 'thousand') else 1),
                'line': line_num,
                'context': context,
                'full_context': full_context,
                'has_source': has_source,
            })

        # Multipliers (3x, 5x)
        for m in re.finditer(r'(\d+)x\s+(higher|better|more|greater|faster)', line, re.IGNORECASE):
            context = line.strip()[:120]
            full_context = line.strip()
            nearby = line[max(0, m.start()-100):m.end()+100]
            has_source = bool(re.search(r'\[.*?\]\(https?://', nearby))
            result['numeric_claims'].append({
                'number': m.group(1) + 'x',
                'raw_value': float(m.group(1)),
                'line': line_num,
                'context': context,
                'full_context': full_context,
                'has_source': has_source,
            })

        # CAGR patterns
        for m in re.finditer(r'(\d+(?:\.\d+)?)\s*%\s*CAGR', line, re.IGNORECASE):
            # Already captured by percentage regex above
            pass

    return result


# =============================================================================
# Verification Engine
# =============================================================================

class Finding:
    def __init__(self, severity: str, check: str, message: str,
                 line: int = 0, evidence: str = '', fix: str = ''):
        self.severity = severity  # 'critical', 'high', 'medium', 'low'
        self.check = check
        self.message = message
        self.line = line
        self.evidence = evidence
        self.fix = fix


def _extract_numeric_value(num_str: str) -> float | None:
    """Extract the raw numeric value from a stat string like '63%', '$40billion', '3x'."""
    # Percentages
    m = re.match(r'(\d+(?:\.\d+)?)%', num_str)
    if m:
        return float(m.group(1))
    # Dollar amounts (normalize to base value — don't try to convert units)
    m = re.match(r'\$(\d+(?:\.\d+)?)', num_str)
    if m:
        return float(m.group(1))
    # Multipliers
    m = re.match(r'(\d+)x', num_str)
    if m:
        return float(m.group(1))
    # Plain numbers
    m = re.match(r'(\d+(?:\.\d+)?)', num_str)
    if m:
        return float(m.group(1))
    return None


def _find_near_miss(claim: dict, packet_values: list[tuple]) -> tuple[str, str] | None:
    """Find a packet number within 15% of the draft claim.
    
    Returns (packet_number_str, packet_context_text) or None.
    Only compares like-for-like: percentages with percentages, dollars with dollars.
    """
    claim_val = claim['raw_value']
    claim_num = claim['number']
    if claim_val == 0:
        return None

    # Determine claim type for like-for-like comparison
    claim_type = 'pct' if '%' in claim_num else 'dollar' if '$' in claim_num else 'other'

    best_match = None
    best_diff = float('inf')

    for pval, pn_str, pn_text in packet_values:
        if pval == 0:
            continue
        # Like-for-like: only compare percentages with percentages, etc.
        pn_type = 'pct' if '%' in pn_str else 'dollar' if '$' in pn_str else 'other'
        if claim_type != pn_type:
            continue

        # Relative difference
        diff = abs(claim_val - pval) / max(claim_val, pval)
        if diff <= 0.15 and diff > 0 and diff < best_diff:
            best_diff = diff
            best_match = (pn_str, pn_text)

    return best_match


def _is_product_claim(context: str) -> bool:
    """Detect unsourced product/marketing claim patterns.
    
    Matches patterns like:
    - "80% less time"
    - "3x higher ROI"
    - "50% faster"
    - "reduce by 40%"
    - "saving 80% of time"
    """
    product_patterns = [
        r'\d+%?\s*(less|more|faster|slower|higher|lower|better|greater|reduction|increase)',
        r'\d+x\s*(higher|better|more|greater|faster)',
        r'(reduce|save|saving|cut|eliminate|increase|improve)\w*\s+.*?\d+%',
        r'\d+%\s*(time|cost|budget|effort|speed|efficiency)\s*(saving|reduction|improvement)',
        r'in\s+\d+%\s+less\s+time',
        r'from\s+["\']?finding["\']?\s+to\s+["\']?signing["\']?',
    ]
    ctx_lower = context.lower()
    return any(re.search(p, ctx_lower) for p in product_patterns)


def verify(draft_data: dict, packet_data: dict) -> list[Finding]:
    """Cross-reference draft against research packet."""
    findings = []

    # =========================================================================
    # CHECK 1: Unvetted external URLs
    # Every external URL in the draft should appear in the research packet
    # =========================================================================
    packet_urls = packet_data['source_urls']
    seen_domains = set()  # Deduplicate: only flag each domain once
    for url_info in draft_data['external_urls']:
        normalized = url_info['normalized']
        # Check if domain matches any packet URL domain
        draft_domain = re.search(r'https?://([^/]+)', normalized)
        if not draft_domain:
            continue
        draft_domain = draft_domain.group(1).lower()

        # Allow known safe domains (the platform itself)
        safe_domains = {'acme.com', 'www.acme.com'}
        if draft_domain in safe_domains:
            continue

        # Check if exact URL is in packet
        if normalized in packet_urls:
            continue

        # Check if at least the domain is in any packet URL
        domain_found = any(
            draft_domain in pu for pu in packet_urls
        )
        if domain_found:
            continue  # Known source domain, different page — acceptable
        else:
            # Domain not in packet at all — flag once per domain
            if draft_domain in seen_domains:
                continue
            seen_domains.add(draft_domain)
            findings.append(Finding(
                'high', 'URL-UNVETTED',
                f'External URL domain not found in research packet source inventory',
                line=url_info['line'],
                evidence=f'{url_info["url"]} (domain: {draft_domain})',
                fix='Add this source to the research packet or remove from draft'
            ))

    # =========================================================================
    # CHECK 2: Numeric claims not in research packet
    # Every significant number should trace back to a stat in the packet.
    # Uses near-miss detection and product-claim pattern matching to
    # differentiate between inflated, marketing, and fabricated stats.
    # =========================================================================
    packet_numbers = packet_data['stat_numbers']

    # Pre-compute packet numeric values for near-miss matching
    packet_numeric_values = []
    for pn, ptext in packet_numbers.items():
        val = _extract_numeric_value(pn)
        if val is not None:
            packet_numeric_values.append((val, pn, ptext))

    for claim in draft_data['numeric_claims']:
        num = claim['number']
        # Try to find this number in the packet stats (exact match)
        if num in packet_numbers:
            continue

        # Try fuzzy match (e.g., "29.22%" might appear as "29.22% CAGR")
        found = False
        for pn in packet_numbers:
            if num.rstrip('%') in pn or pn.rstrip('%') in num:
                found = True
                break
            # Dollar amount fuzzy: "$246.16" matches "$246.16 Billion"
            if num.startswith('$') and pn.startswith('$'):
                num_val = re.search(r'\d+(?:\.\d+)?', num)
                pn_val = re.search(r'\d+(?:\.\d+)?', pn)
                if num_val and pn_val and num_val.group() == pn_val.group():
                    found = True
                    break

        if found:
            continue

        # -----------------------------------------------------------------
        # Product-claim detection (check FIRST — takes priority over
        # near-miss, since marketing claims are fundamentally different
        # from stat attributions even if a number happens to be close)
        # e.g., "80% less time", "3x higher ROI", "50% faster"
        # Uses full_context (not truncated) for pattern matching
        # -----------------------------------------------------------------
        is_product_claim = _is_product_claim(claim.get('full_context', claim['context']))

        # -----------------------------------------------------------------
        # Near-miss detection: is this number CLOSE to a packet number?
        # e.g., draft says "63%" but packet has "59%" — that's inflation
        # Threshold: within 15% relative difference
        # Only runs if NOT already identified as a product claim
        # -----------------------------------------------------------------
        near_miss = None if is_product_claim else _find_near_miss(claim, packet_numeric_values)

        # Number not in packet — classify based on context
        if claim['has_source']:
            # Has a source link but number isn't in packet
            findings.append(Finding(
                'medium', 'STAT-UNTRACKED',
                f'Numeric claim "{num}" has a source link but the stat is not in the research packet',
                line=claim['line'],
                evidence=claim['context'][:100],
                fix='Verify this stat against the source URL and add to research packet if valid'
            ))
        elif claim['raw_value'] < 10:
            # Trivial/contextual number — skip
            continue
        elif near_miss:
            # Close to a packet number — likely inflated/rounded, not fabricated
            pn_str, pn_text = near_miss
            findings.append(Finding(
                'high', 'STAT-INFLATED',
                f'Numeric claim "{num}" is unsourced and close to packet stat "{pn_str}" — '
                f'likely inflated or rounded from the real number',
                line=claim['line'],
                evidence=claim['context'][:100],
                fix=f'Replace with the exact stat from the research packet: "{pn_str}" '
                    f'(from: {pn_text[:80]})'
            ))
        elif is_product_claim:
            # Unsourced marketing claim pattern
            findings.append(Finding(
                'high', 'STAT-PRODUCT-CLAIM',
                f'Numeric claim "{num}" appears to be an unsourced product/marketing claim',
                line=claim['line'],
                evidence=claim['context'][:100],
                fix='Either add a source for this claim, rephrase without a specific number, '
                    'or remove the claim entirely'
            ))
        else:
            # No source, not in packet, no near-miss, not a product claim — fabricated
            findings.append(Finding(
                'critical', 'STAT-FABRICATED',
                f'Numeric claim "{num}" is unsourced AND not in the research packet — likely hallucinated',
                line=claim['line'],
                evidence=claim['context'][:100],
                fix='Remove this stat, replace with a sourced stat from the research packet, or add source'
            ))

    return findings


# =============================================================================
# Output Formatters
# =============================================================================

def format_markdown(findings: list[Finding], draft_path: str, packet_path: str) -> str:
    """Format findings as a markdown report."""
    sev_icon = {
        'critical': '🔴', 'high': '🟠', 'medium': '🟡', 'low': '🔵'
    }
    counts = {s: 0 for s in sev_icon}
    for f in findings:
        counts[f.severity] += 1

    if not findings:
        verdict = '✅ PASS'
    elif counts['critical'] > 0:
        verdict = '❌ FAIL'
    elif counts['high'] > 0:
        verdict = '⚠️ WARN'
    else:
        verdict = '✅ PASS'

    lines = [
        '## Source Verification Report',
        f'> Draft: `{draft_path}`',
        f'> Packet: `{packet_path}`',
        f'> Verdict: **{verdict}** | Findings: {len(findings)} '
        f'({sev_icon["critical"]}{counts["critical"]} '
        f'{sev_icon["high"]}{counts["high"]} '
        f'{sev_icon["medium"]}{counts["medium"]} '
        f'{sev_icon["low"]}{counts["low"]})',
        '',
    ]

    if findings:
        lines.append('### Findings')
        lines.append('| Severity | Check | Line | Issue |')
        lines.append('|----------|-------|------|-------|')
        for f in findings:
            icon = sev_icon.get(f.severity, '⚪')
            sev_label = f.severity.upper()
            lines.append(
                f'| {icon} {sev_label} | {f.check} | L{f.line} | {f.message} |'
                f' Evidence: {f.evidence} |'
            )
        lines.append('')
        lines.append('### Fix List')
        for i, f in enumerate(findings, 1):
            lines.append(f'{i}. **{f.check}** (L{f.line}) — {f.fix}')
    else:
        lines.append('### All claims are traceable to the research packet! ✅')

    lines.extend([
        '',
        '---',
        '*Generated by blog_source_verify.py — deterministic source cross-reference*',
    ])
    return '\n'.join(lines)


def format_json(findings: list[Finding], draft_path: str, packet_path: str) -> str:
    """Format findings as JSON."""
    counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0}
    for f in findings:
        counts[f.severity] += 1

    if counts['critical'] > 0:
        verdict = 'FAIL'
    elif counts['high'] > 0:
        verdict = 'WARN'
    else:
        verdict = 'PASS'

    return json.dumps({
        'draft': draft_path,
        'packet': packet_path,
        'verdict': verdict,
        'total_findings': len(findings),
        'by_severity': counts,
        'findings': [
            {
                'severity': f.severity,
                'check': f.check,
                'line': f.line,
                'message': f.message,
                'evidence': f.evidence,
                'fix': f.fix,
            }
            for f in findings
        ],
    }, indent=2)


# =============================================================================
# CLI
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description='Cross-reference blog draft against research packet'
    )
    parser.add_argument('draft', type=Path, help='Path to MDX draft')
    parser.add_argument('packets', type=Path, nargs='+',
                        help='Path(s) to research packet(s) — multiple allowed')
    parser.add_argument('--format', choices=['json', 'markdown'], default='json')
    parser.add_argument('--save', type=Path, help='Save report to file')
    args = parser.parse_args()

    if not args.draft.exists():
        print(f'Error: Draft not found: {args.draft}', file=sys.stderr)
        sys.exit(2)
    for p in args.packets:
        if not p.exists():
            print(f'Error: Research packet not found: {p}', file=sys.stderr)
            sys.exit(2)

    # Parse and merge all research packets
    merged_packet = {
        'sources': [],
        'stats': [],
        'source_urls': set(),
        'stat_numbers': {},
    }
    for p in args.packets:
        pd = parse_research_packet(p)
        merged_packet['sources'].extend(pd['sources'])
        merged_packet['stats'].extend(pd['stats'])
        merged_packet['source_urls'].update(pd['source_urls'])
        merged_packet['stat_numbers'].update(pd['stat_numbers'])

    draft_data = analyze_draft(args.draft)

    # Cross-reference
    findings = verify(draft_data, merged_packet)

    # Sort by severity
    severity_order = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}
    findings.sort(key=lambda f: severity_order.get(f.severity, 9))

    # Format output
    packet_paths = ', '.join(str(p) for p in args.packets)
    if args.format == 'markdown':
        output = format_markdown(findings, str(args.draft), packet_paths)
    else:
        output = format_json(findings, str(args.draft), packet_paths)

    # Save or print
    if args.save:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        args.save.write_text(output, encoding='utf-8')
        print(f'Report saved to {args.save}', file=sys.stderr)

    print(output)

    # Exit code
    counts = {'critical': 0, 'high': 0, 'medium': 0, 'low': 0}
    for f in findings:
        counts[f.severity] += 1
    if counts['critical'] > 0:
        sys.exit(2)
    elif counts['high'] > 0:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
