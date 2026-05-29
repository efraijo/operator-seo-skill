#!/usr/bin/env python3
"""
Blog Structural Validator — Deterministic v2.1 Template Compliance Linter

Zero-hallucination structural checks against delivery-template-v2.1.md.
Outputs a machine-readable report that can be piped into the quality critic
as pre-built context, eliminating the need for the LLM to scan formatting.

Usage:
    python blog_validate.py <draft_path>                    # Full validation
    python blog_validate.py <draft_path> --format markdown  # Markdown report
    python blog_validate.py <draft_path> --format json      # JSON output (default)

Exit codes:
    0 = PASS (all checks pass)
    1 = WARN (warnings only, publishable)
    2 = FAIL (critical violations, must fix)
"""

import argparse
import json
import re
import sys
from pathlib import Path


# =============================================================================
# Constants from delivery-template-v2.1.md
# =============================================================================

REQUIRED_FRONTMATTER = [
    'title', 'slug', 'description', 'date', 'author',
    'silo', 'coverImage', 'coverImageAlt', 'tags', 'lastUpdated',
]

BANNED_FRONTMATTER = [
    'ogImage', 'twitterCard', 'canonicalUrl', 'category',
    'authorRole', 'authorBio', 'authorImage', 'ai_assisted',
]

VALID_AUTHOR_IDS = [
    'max-eisenhardt', 'alex-rivera', 'jordan-chen', 'elioth-fraijo', 'acme-team',
]

VALID_SILOS = [
    'creator-analytics', 'ai-workflows', 'network-intelligence', 'industry',
]

ALLOWED_COMPONENTS = [
    'CitationCapsule', 'FAQPage', 'FAQItem',
]

DISALLOWED_COMPONENTS = [
    'TLDR', 'ToolUI', 'ToolForm', 'Button', 'CTA',
    'AuthorBio', 'RelatedPosts', 'Newsletter',
]

SUPABASE_URL_PREFIX = 'https://abzkebevxtauyijetrif.supabase.co/storage/v1/object/public/'
PLACEHOLDER_PREFIX = 'PLACEHOLDER:'
VISUALS_PREFIX = 'visuals/'


# =============================================================================
# Frontmatter Parsing (handles multi-line YAML values)
# =============================================================================

def parse_frontmatter(content: str) -> tuple[dict, list[tuple[int, str, str]], int, int]:
    """Parse YAML frontmatter into (fields_dict, field_lines, start_line, end_line).
    
    field_lines: list of (line_number, key, raw_line)
    """
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if not match:
        return {}, [], 0, 0

    fm_text = match.group(1)
    fm_start = 2  # line 1 is '---', fields start at line 2
    fm_end = content[:match.end()].count('\n')

    fields = {}
    field_lines = []
    lines = fm_text.split('\n')
    current_key = None
    current_value = ''

    for i, line in enumerate(lines):
        line_num = fm_start + i
        # Check if this is a new key
        key_match = re.match(r'^([a-zA-Z_][a-zA-Z0-9_]*)\s*:\s*(.*)', line)
        if key_match:
            # Save previous key
            if current_key:
                fields[current_key] = current_value.strip()
            current_key = key_match.group(1)
            current_value = key_match.group(2).strip()
            field_lines.append((line_num, current_key, line))
        elif current_key and (line.startswith('  ') or line.startswith('\t')):
            # Continuation of multi-line value
            current_value += ' ' + line.strip()
        elif line.strip().startswith('- ') and current_key == 'tags':
            # YAML array item
            current_value += '|YAML_ARRAY_ITEM|' + line.strip()[2:]

    # Save last key
    if current_key:
        fields[current_key] = current_value.strip()

    # Clean up quoted values for comparison
    cleaned = {}
    for k, v in fields.items():
        v = v.strip()
        if v.startswith('>-') or v.startswith('>'):
            v = v[2:].strip() if v.startswith('>-') else v[1:].strip()
        v = v.strip('"').strip("'")
        cleaned[k] = v

    return cleaned, field_lines, fm_start, fm_end


def get_body(content: str) -> tuple[str, int]:
    """Return body content and the line offset where body starts."""
    match = re.match(r'^---\s*\n.*?\n---\s*\n', content, re.DOTALL)
    if match:
        offset = content[:match.end()].count('\n') + 1
        return content[match.end():], offset
    return content, 1


def get_raw_frontmatter(content: str) -> str:
    """Return raw frontmatter text."""
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    return match.group(1) if match else ''


# =============================================================================
# Validation Checks
# =============================================================================

class Issue:
    def __init__(self, check_id: str, severity: str, message: str,
                 line: int = 0, evidence: str = '', fix: str = ''):
        self.check_id = check_id
        self.severity = severity  # 'critical', 'high', 'medium', 'low'
        self.message = message
        self.line = line
        self.evidence = evidence
        self.fix = fix

    def to_dict(self):
        d = {
            'check': self.check_id,
            'severity': self.severity,
            'message': self.message,
        }
        if self.line:
            d['line'] = self.line
        if self.evidence:
            d['evidence'] = self.evidence
        if self.fix:
            d['fix'] = self.fix
        return d

    def to_markdown_row(self):
        line_str = f"L{self.line}" if self.line else "—"
        sev_icon = {'critical': '🔴', 'high': '🟠', 'medium': '🟡', 'low': '🔵'}
        icon = sev_icon.get(self.severity, '⚪')
        return f"| {icon} {self.severity.upper()} | {self.check_id} | {line_str} | {self.message} |"


def validate_frontmatter(content: str) -> tuple[list[Issue], dict]:
    """F-series: Frontmatter compliance checks."""
    issues = []
    fm, field_lines, fm_start, fm_end = parse_frontmatter(content)
    raw_fm = get_raw_frontmatter(content)

    if not fm:
        issues.append(Issue('F0', 'critical', 'No frontmatter found', fix='Add YAML frontmatter delimited by ---'))
        return issues, {}

    # F1: Required fields
    for field in REQUIRED_FRONTMATTER:
        if field not in fm or not fm[field]:
            issues.append(Issue('F1', 'critical', f'Missing required field: {field}',
                                fix=f'Add {field} to frontmatter'))

    # F2: Banned fields
    for field in BANNED_FRONTMATTER:
        if field in fm:
            # Find line number
            line_num = 0
            for ln, key, _ in field_lines:
                if key == field:
                    line_num = ln
                    break
            issues.append(Issue('F2', 'critical', f'Banned field present: {field} (auto-generated by platform)',
                                line=line_num, fix=f'Remove {field} from frontmatter'))

    # F3: Author is valid ID
    author = fm.get('author', '')
    if author and author not in VALID_AUTHOR_IDS:
        issues.append(Issue('F3', 'critical', f'Invalid author ID: "{author}"',
                            evidence=f'Valid IDs: {", ".join(VALID_AUTHOR_IDS)}',
                            fix='Use an author ID, not a display name'))

    # F4: Silo is valid
    silo = fm.get('silo', '')
    if silo and silo not in VALID_SILOS:
        issues.append(Issue('F4', 'high', f'Invalid silo: "{silo}"',
                            evidence=f'Valid silos: {", ".join(VALID_SILOS)}',
                            fix='Use a valid silo value'))

    # F5: Tags format (YAML array vs JSON array)
    tags_line = None
    for ln, key, raw in field_lines:
        if key == 'tags':
            tags_line = (ln, raw)
            break
    if tags_line:
        _, raw = tags_line
        raw_value = raw.split(':', 1)[1].strip() if ':' in raw else ''
        if raw_value.startswith('['):
            issues.append(Issue('F5', 'high', 'Tags use JSON array format instead of YAML array',
                                line=tags_line[0],
                                evidence=f'Found: {raw_value[:60]}',
                                fix='Use YAML array:\ntags:\n  - Tag One\n  - Tag Two'))

    # F6: coverImage format
    cover_image = fm.get('coverImage', '')
    if cover_image:
        is_supabase = cover_image.startswith(SUPABASE_URL_PREFIX)
        is_placeholder = cover_image.upper().startswith(PLACEHOLDER_PREFIX)
        is_visuals = cover_image.startswith(VISUALS_PREFIX)
        if not is_supabase and not is_placeholder and not is_visuals:
            source = 'Unsplash' if 'unsplash.com' in cover_image else 'unknown'
            issues.append(Issue('F6', 'critical',
                                f'coverImage uses {source} URL instead of visuals/, Supabase, or PLACEHOLDER:',
                                evidence=f'URL: {cover_image[:80]}...',
                                fix=f'Use: visuals/cover.png or PLACEHOLDER: [description] or Supabase URL'))

    # F7: Description length
    desc = fm.get('description', '')
    if desc:
        desc_len = len(desc)
        if desc_len < 150:
            issues.append(Issue('F7', 'high', f'Description too short: {desc_len} chars (need 150-160)',
                                evidence=f'"{desc[:80]}..."'))
        elif desc_len > 160:
            issues.append(Issue('F7', 'high', f'Description too long: {desc_len} chars (need 150-160)',
                                evidence=f'"{desc[:80]}..."'))

    # F8: Slug quoting (should be unquoted per deployed files)
    for ln, key, raw in field_lines:
        if key == 'slug':
            raw_value = raw.split(':', 1)[1].strip() if ':' in raw else ''
            if raw_value.startswith('"') or raw_value.startswith("'"):
                issues.append(Issue('F8', 'medium', 'Slug should be unquoted',
                                    line=ln, evidence=f'Found: {raw_value}',
                                    fix=f'slug: {raw_value.strip("\"").strip("\\'")}'))
            break

    # F9: Date format
    date_val = fm.get('date', '')
    if date_val and not re.match(r'^\d{4}-\d{2}-\d{2}$', date_val):
        issues.append(Issue('F9', 'medium', f'Date not in YYYY-MM-DD format: "{date_val}"',
                            fix='Use format: 2026-03-03'))

    return issues, fm


def validate_body_structure(content: str) -> tuple[list[Issue], dict]:
    """B-series: Body structural checks."""
    issues = []
    body, body_offset = get_body(content)
    lines = body.split('\n')
    stats = {}

    # B1: No H1 in body
    for i, line in enumerate(lines):
        if re.match(r'^# [^#]', line):
            issues.append(Issue('B1', 'critical', 'H1 heading found in body (title comes from frontmatter)',
                                line=body_offset + i,
                                evidence=line.strip()[:80],
                                fix='Remove H1 or change to ## H2'))

    # B2: TL;DR format
    tldr_found = False
    tldr_correct = False
    for i, line in enumerate(lines):
        if 'TL;DR' in line or 'TLDR' in line:
            tldr_found = True
            if line.strip().startswith('> **TL;DR:**') or line.strip().startswith('> **TL;DR**'):
                tldr_correct = True
            elif '<TLDR>' in line or '<TLDR ' in line:
                issues.append(Issue('B2', 'critical', 'TL;DR uses <TLDR> component instead of blockquote',
                                    line=body_offset + i,
                                    evidence=line.strip()[:80],
                                    fix='Use: > **TL;DR:** summary text'))
            elif not line.strip().startswith('>'):
                issues.append(Issue('B2', 'high', 'TL;DR not in blockquote format',
                                    line=body_offset + i,
                                    evidence=line.strip()[:80],
                                    fix='Use: > **TL;DR:** summary text'))
            break
    if not tldr_found:
        issues.append(Issue('B2', 'high', 'No TL;DR section found',
                            fix='Add > **TL;DR:** summary near the top'))

    # B3: Horizontal rule count
    hr_lines = []
    in_frontmatter = True
    for i, full_line in enumerate(content.split('\n')):
        if i == 0 and full_line.strip() == '---':
            continue
        if in_frontmatter and full_line.strip() == '---':
            in_frontmatter = False
            continue
        if not in_frontmatter and re.match(r'^---\s*$', full_line):
            hr_lines.append(i + 1)

    stats['horizontal_rule_count'] = len(hr_lines)
    if len(hr_lines) > 1:
        issues.append(Issue('B3', 'critical',
                            f'{len(hr_lines)} horizontal rules found (max 0-1)',
                            evidence=f'Lines: {", ".join(f"L{n}" for n in hr_lines)}',
                            fix='Remove horizontal rules — do not use --- as section separators'))
    elif len(hr_lines) == 1:
        # 1 is acceptable but note it
        pass

    # B4: Standalone CTA links (link as sole content of a paragraph)
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped and re.match(r'^\[.+\]\(.+\)\s*$', stripped):
            # It's a line that's ONLY a link
            # Check it's not an image (starts with !)
            if not stripped.startswith('!'):
                # Check if previous and next non-empty lines exist (it's a standalone paragraph)
                prev_empty = i == 0 or not lines[i - 1].strip()
                next_empty = i >= len(lines) - 1 or not lines[i + 1].strip()
                if prev_empty or next_empty:
                    issues.append(Issue('B4', 'high',
                                        'Standalone CTA link on its own line',
                                        line=body_offset + i,
                                        evidence=stripped[:80],
                                        fix='Weave the link into a prose paragraph'))

    # B5: <script> tags
    for i, line in enumerate(lines):
        if '<script' in line.lower():
            issues.append(Issue('B5', 'critical', '<script> tag found (JSON-LD is auto-generated)',
                                line=body_offset + i, evidence=line.strip()[:80],
                                fix='Remove <script> tag'))

    # B6: HTML comments
    for i, line in enumerate(lines):
        if '<!--' in line:
            issues.append(Issue('B6', 'critical', 'HTML comment found (breaks MDX)',
                                line=body_offset + i, evidence=line.strip()[:80],
                                fix='Use {/* */} for MDX comments'))

    # B7: Inline SVG
    for i, line in enumerate(lines):
        if '<svg' in line.lower():
            issues.append(Issue('B7', 'critical', 'Inline SVG element found',
                                line=body_offset + i,
                                fix='Use markdown tables instead of SVG charts'))

    # B8: About the Author
    for i, line in enumerate(lines):
        if re.match(r'^#{2,3}\s+About\s+the\s+Author', line, re.IGNORECASE):
            issues.append(Issue('B8', 'critical', '"About the Author" section found (auto-rendered)',
                                line=body_offset + i,
                                fix='Remove — authors.json handles this'))

    # B9: Editorial markers
    markers = [
        (r'\[UNIQUE INSIGHT\]', '[UNIQUE INSIGHT]'),
        (r'\[ORIGINAL DATA\]', '[ORIGINAL DATA]'),
        (r'\[PERSONAL EXPERIENCE\]', '[PERSONAL EXPERIENCE]'),
        (r'\[INTERNAL-LINK:[^\]]*\]', '[INTERNAL-LINK:...]'),
        (r'\[VISUAL PLACEHOLDER:[^\]]*\]', '[VISUAL PLACEHOLDER:...]'),
        (r'\[IMAGE:[^\]]*\]', '[IMAGE:...]'),
        (r'\[CHART:[^\]]*\]', '[CHART:...]'),
    ]
    for pattern, label in markers:
        for m in re.finditer(pattern, body, re.IGNORECASE):
            line_num = body[:m.start()].count('\n') + body_offset
            issues.append(Issue('B9', 'critical', f'Editorial marker not stripped: {label}',
                                line=line_num, evidence=m.group(0)[:60],
                                fix='Remove all editorial markers before delivery'))

    return issues, stats


def validate_components(content: str) -> tuple[list[Issue], dict]:
    """C-series: Component usage checks."""
    issues = []
    body, body_offset = get_body(content)
    lines = body.split('\n')
    stats = {}

    # C1: FAQ uses <FAQPage> wrapper
    has_faq_page = '<FAQPage>' in body
    has_faq_item = '<FAQItem' in body
    faq_item_count = len(re.findall(r'<FAQItem', body))
    stats['faq_item_count'] = faq_item_count

    if has_faq_item and not has_faq_page:
        issues.append(Issue('C1', 'critical', '<FAQItem> found without <FAQPage> wrapper',
                            fix='Wrap all <FAQItem> in a single <FAQPage>'))

    # C2: FAQItem uses question="..." attribute (NOT <Question>/<Answer>)
    question_elements = re.findall(r'<Question>', body)
    answer_elements = re.findall(r'<Answer>', body)
    if question_elements or answer_elements:
        # Find line numbers
        for i, line in enumerate(lines):
            if '<Question>' in line or '<Answer>' in line:
                issues.append(Issue('C2', 'critical',
                                    'FAQItem uses <Question>/<Answer> sub-elements instead of question="..." attribute',
                                    line=body_offset + i,
                                    evidence=line.strip()[:80],
                                    fix='Use: <FAQItem question="Your question?">Answer text</FAQItem>'))
                break  # Report once

    # Also check for FAQItem without question attribute
    faq_items_without_question = re.findall(r'<FAQItem\s*>', body)
    if faq_items_without_question and not question_elements:
        for i, line in enumerate(lines):
            if '<FAQItem>' in line:
                issues.append(Issue('C2', 'critical',
                                    '<FAQItem> missing question="..." attribute',
                                    line=body_offset + i,
                                    fix='Use: <FAQItem question="Your question?">'))
                break

    # C3: CitationCapsule contains plain text only
    for m in re.finditer(r'<CitationCapsule>(.*?)</CitationCapsule>', body, re.DOTALL):
        block = m.group(1)
        if re.search(r'\*\*[^*]+\*\*', block):
            line_num = body[:m.start()].count('\n') + body_offset
            issues.append(Issue('C3', 'high', 'Markdown bold found in CitationCapsule (plain text only)',
                                line=line_num, fix='Remove ** formatting'))
        if re.search(r'\[[^\]]+\]\([^)]+\)', block):
            line_num = body[:m.start()].count('\n') + body_offset
            issues.append(Issue('C3', 'high', 'Markdown link found in CitationCapsule (plain text only)',
                                line=line_num, fix='Remove link formatting'))

    # C4: FAQItem answers contain plain text only
    for m in re.finditer(r'<FAQItem[^>]*>(.*?)</FAQItem>', body, re.DOTALL):
        block = m.group(1)
        # Skip if it contains <Question>/<Answer> (already flagged by C2)
        if '<Question>' in block:
            continue
        if re.search(r'\*\*[^*]+\*\*', block):
            line_num = body[:m.start()].count('\n') + body_offset
            issues.append(Issue('C4', 'high', 'Markdown bold found in FAQItem (plain text only)',
                                line=line_num, fix='Remove ** formatting'))
        if re.search(r'\[[^\]]+\]\([^)]+\)', block):
            line_num = body[:m.start()].count('\n') + body_offset
            issues.append(Issue('C4', 'high', 'Markdown link found in FAQItem (plain text only)',
                                line=line_num, fix='Remove link formatting'))

    # C5: Disallowed components
    for comp in DISALLOWED_COMPONENTS:
        pattern = f'<{comp}[\\s>/]'
        for m in re.finditer(pattern, body, re.IGNORECASE):
            line_num = body[:m.start()].count('\n') + body_offset
            issues.append(Issue('C5', 'critical', f'Disallowed component: <{comp}>',
                                line=line_num, fix=f'Remove <{comp}> — not in allowed component list'))

    # C6: CitationCapsule count
    cc_count = len(re.findall(r'<CitationCapsule[\s>]', body))
    stats['citation_capsule_count'] = cc_count
    if cc_count == 0:
        issues.append(Issue('C6', 'high', 'No CitationCapsule components found (target: 3-6)',
                            fix='Add 3-6 <CitationCapsule> blocks with key stats'))
    elif cc_count < 3:
        issues.append(Issue('C6', 'medium', f'Low CitationCapsule count: {cc_count} (target: 3-6)',
                            fix=f'Add {3 - cc_count} more CitationCapsule blocks'))

    # C7: FAQItem count
    if faq_item_count == 0:
        issues.append(Issue('C7', 'high', 'No FAQItem components found (target: 3-6)',
                            fix='Add FAQ section with 3-6 <FAQItem> entries'))
    elif faq_item_count < 3:
        issues.append(Issue('C7', 'medium', f'Low FAQItem count: {faq_item_count} (target: 3-6)'))

    # C8: FAQ section has H2 heading
    if has_faq_page or has_faq_item:
        faq_heading_found = False
        for i, line in enumerate(lines):
            if re.match(r'^##\s+.*FAQ', line, re.IGNORECASE):
                faq_heading_found = True
                break
        if not faq_heading_found:
            issues.append(Issue('C8', 'medium', 'FAQ section has no H2 heading',
                                fix='Add ## FAQ: [Topic] Questions before <FAQPage>'))

    return issues, stats


def validate_images(content: str, fm: dict) -> list[Issue]:
    """I-series: Image compliance checks."""
    issues = []
    body, body_offset = get_body(content)

    # I1 + I2: Inline images — alt text and URL format
    for m in re.finditer(r'!\[([^\]]*)\]\(([^)]+)\)', body):
        alt = m.group(1)
        url = m.group(2).strip()
        line_num = body[:m.start()].count('\n') + body_offset

        if not alt.strip():
            issues.append(Issue('I1', 'high', 'Image missing alt text',
                                line=line_num, evidence=f'URL: {url[:60]}',
                                fix='Add descriptive alt text for SEO/accessibility'))

        is_supabase = url.startswith(SUPABASE_URL_PREFIX)
        is_placeholder = url.upper().startswith(PLACEHOLDER_PREFIX)
        is_visuals = url.startswith(VISUALS_PREFIX)
        if not is_supabase and not is_placeholder and not is_visuals:
            source = 'Unsplash' if 'unsplash.com' in url else 'unknown'
            issues.append(Issue('I2', 'critical',
                                f'Inline image uses {source} URL instead of visuals/, PLACEHOLDER:, or Supabase',
                                line=line_num, evidence=f'URL: {url[:60]}',
                                fix='Use: ![Alt](visuals/filename.png) or ![Alt](PLACEHOLDER: description) or Supabase URL'))

    # I3: coverImageAlt in frontmatter
    if not fm.get('coverImageAlt'):
        issues.append(Issue('I3', 'high', 'Missing coverImageAlt in frontmatter',
                            fix='Add coverImageAlt: descriptive text for the cover image'))

    return issues


def validate_tables(content: str) -> tuple[list[Issue], dict]:
    """T-series: Table compliance checks."""
    issues = []
    body, body_offset = get_body(content)
    lines = body.split('\n')
    stats = {}

    # Find tables (header separator rows: |---|---|)
    table_ranges = []
    i = 0
    while i < len(lines):
        if re.match(r'^\|[-:| ]+\|$', lines[i].strip()):
            # This is a separator row — find the table bounds
            table_start = i - 1  # header row is above
            table_end = i + 1
            while table_end < len(lines) and lines[table_end].strip().startswith('|'):
                table_end += 1
            table_ranges.append((table_start, table_end - 1))
            i = table_end
        else:
            i += 1

    stats['table_count'] = len(table_ranges)

    # T1: Every table must have *Source: ...* caption below
    for start, end in table_ranges:
        has_caption = False
        # Check the lines immediately after the table (up to 2 lines after)
        for j in range(end + 1, min(end + 3, len(lines))):
            line = lines[j].strip()
            if not line:
                continue
            if line.startswith('*Source:') or line.startswith('*Sources:'):
                has_caption = True
                break
            # If we hit a non-empty, non-caption line, stop
            if line and not line.startswith('*'):
                break

        if not has_caption:
            issues.append(Issue('T1', 'high',
                                f'Table missing *Source: ...* caption',
                                line=body_offset + start,
                                evidence=f'Table at lines {body_offset + start}-{body_offset + end}',
                                fix='Add *Source: [Name](url) (Year)* immediately below the table'))
        else:
            # T2: Warn if table source is only internal/self-citation (Tier 4)
            for j in range(end + 1, min(end + 3, len(lines))):
                caption_line = lines[j].strip()
                if caption_line.startswith('*Source:') or caption_line.startswith('*Sources:'):
                    # Check if caption only references internal sources
                    has_external = bool(re.search(r'https?://(?!acme\.com)', caption_line))
                    is_internal_only = bool(re.search(
                        r'(?i)(internal|acme\s+(research|network|data|analysis|lab))',
                        caption_line
                    )) and not has_external
                    if is_internal_only:
                        issues.append(Issue('T2', 'medium',
                                            'Table source is internal/self-citation only (Tier 4)',
                                            line=body_offset + j,
                                            evidence=caption_line,
                                            fix='Add at least one external Tier 1-3 source alongside internal data'))
                    break

    # T3: Table separator row integrity — must be clean |---|---| pattern
    for start, end in table_ranges:
        sep_idx = start + 1
        if sep_idx < len(lines):
            sep_line = lines[sep_idx].strip()
            # Valid separator: only contains |, -, :, and spaces
            if not re.match(r'^\|[-:\s|]+\|$', sep_line):
                issues.append(Issue('T3', 'critical',
                                    'Table separator row is corrupted',
                                    line=body_offset + sep_idx,
                                    evidence=sep_line[:80],
                                    fix='Replace with clean separator: |---|---|---|'))

    return issues, stats


def validate_seo_structure(content: str) -> tuple[list[Issue], dict]:
    """S-series: SEO structural checks."""
    issues = []
    body, body_offset = get_body(content)
    stats = {}

    # Analyze headings
    headings = []
    for m in re.finditer(r'^(#{1,6})\s+(.+)$', body, re.MULTILINE):
        level = len(m.group(1))
        text = m.group(2).strip()
        line_num = body[:m.start()].count('\n') + body_offset
        is_question = text.rstrip().endswith('?')
        headings.append({
            'level': level, 'text': text, 'line': line_num,
            'is_question': is_question,
        })

    h2s = [h for h in headings if h['level'] == 2]
    h2_questions = [h for h in h2s if h['is_question']]

    stats['h2_count'] = len(h2s)
    stats['h2_question_count'] = len(h2_questions)
    stats['h2_question_ratio'] = round(len(h2_questions) / len(h2s) * 100, 1) if h2s else 0

    # S1: H2 question format (60-70% target)
    if h2s:
        ratio = len(h2_questions) / len(h2s)
        if ratio < 0.6:
            statement_h2s = [h for h in h2s if not h['is_question']]
            evidence_lines = ', '.join(f'L{h["line"]}: "{h["text"][:40]}"' for h in statement_h2s[:3])
            issues.append(Issue('S1', 'high',
                                f'H2 question ratio: {len(h2_questions)}/{len(h2s)} = {ratio*100:.0f}% (need 60-70%)',
                                evidence=f'Statement H2s: {evidence_lines}',
                                fix='Convert statement H2s to questions (e.g., "Understanding X" -> "What Is X?")'))

    # S2: Heading hierarchy (no skips)
    prev_level = 0
    for h in headings:
        if h['level'] > prev_level + 1 and prev_level > 0:
            issues.append(Issue('S2', 'medium',
                                f'Heading hierarchy skip: H{prev_level} -> H{h["level"]}',
                                line=h['line'], evidence=f'"{h["text"][:40]}"',
                                fix=f'Use H{prev_level + 1} instead of H{h["level"]}'))
        prev_level = h['level']

    # S3: Word count
    words = body.split()
    word_count = len(words)
    stats['word_count'] = word_count
    if word_count < 1500:
        issues.append(Issue('S3', 'high', f'Word count too low: {word_count} (need 1,500-3,000)',
                            fix='Expand content to at least 1,500 words'))
    elif word_count > 3000:
        issues.append(Issue('S3', 'medium', f'Word count high: {word_count} (target 1,500-3,000)'))

    # S4: Conclusion heading
    has_conclusion = False
    for h in h2s:
        if 'conclusion' in h['text'].lower():
            has_conclusion = True
            break
    if not has_conclusion and h2s:
        last_h2 = h2s[-1]
        issues.append(Issue('S4', 'low',
                            f'No "Conclusion" H2 found (last H2: "{last_h2["text"][:40]}")',
                            fix='Use "Conclusion: [Wrap-Up Title]" for the final H2'))

    return issues, stats


# =============================================================================
# Auto-Fix Engine
# =============================================================================

def fix_horizontal_rules(content: str) -> tuple[str, list[str]]:
    """Remove all horizontal rules (---) from body, keeping frontmatter delimiters."""
    applied = []
    match = re.match(r'^---\s*\n.*?\n---\s*\n', content, re.DOTALL)
    if not match:
        return content, applied

    frontmatter = content[:match.end()]
    body = content[match.end():]

    # Count before
    hr_count = len(re.findall(r'^---\s*$', body, re.MULTILINE))
    if hr_count > 1:
        # Remove all horizontal rules from body
        new_body = re.sub(r'^---\s*$\n?', '', body, flags=re.MULTILINE)
        # Clean up double blank lines left behind
        new_body = re.sub(r'\n{3,}', '\n\n', new_body)
        applied.append(f'Removed {hr_count} horizontal rules from body')
        return frontmatter + new_body, applied

    return content, applied


def fix_faq_syntax(content: str) -> tuple[str, list[str]]:
    """Convert <FAQItem><Question>Q</Question><Answer>A</Answer></FAQItem>
    to <FAQItem question="Q">A</FAQItem>."""
    applied = []

    # Pattern: <FAQItem>\n<Question>Q</Question>\n<Answer>A</Answer>\n</FAQItem>
    pattern = re.compile(
        r'<FAQItem\s*>\s*'
        r'<Question>\s*(.*?)\s*</Question>\s*'
        r'<Answer>\s*(.*?)\s*</Answer>\s*'
        r'</FAQItem>',
        re.DOTALL
    )

    matches = list(pattern.finditer(content))
    if matches:
        for m in reversed(matches):  # Reverse to preserve offsets
            question = m.group(1).strip()
            answer = m.group(2).strip()
            replacement = f'<FAQItem question="{question}">{answer}</FAQItem>'
            content = content[:m.start()] + replacement + content[m.end():]
        applied.append(f'Converted {len(matches)} FAQItem(s) from <Question>/<Answer> to question="..." syntax')

    return content, applied


def fix_image_urls(content: str) -> tuple[str, list[str]]:
    """Replace Unsplash/Pexels/Pixabay inline image URLs with PLACEHOLDER: format."""
    applied = []
    match = re.match(r'^---\s*\n.*?\n---\s*\n', content, re.DOTALL)
    if not match:
        return content, applied

    frontmatter = content[:match.end()]
    body = content[match.end():]

    stock_domains = ['unsplash.com', 'pexels.com', 'pixabay.com']

    def replace_image(m):
        alt = m.group(1)
        url = m.group(2)
        if any(domain in url for domain in stock_domains):
            desc = alt if alt.strip() else 'image description needed'
            applied.append(f'Replaced stock image URL with PLACEHOLDER: {desc[:40]}')
            return f'![{alt}](PLACEHOLDER: {desc})'
        return m.group(0)

    new_body = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', replace_image, body)

    # Also fix coverImage in frontmatter
    def replace_cover(m):
        key = m.group(1)
        url = m.group(2)
        if any(domain in url for domain in stock_domains):
            applied.append('Replaced coverImage stock URL with PLACEHOLDER')
            return f'{key}PLACEHOLDER: hero image for article'
        return m.group(0)

    new_fm = re.sub(r'(coverImage:\s*["\']?)([^"\'].*?)(["\']?\s*$)',
                    replace_cover, frontmatter, flags=re.MULTILINE)

    return new_fm + new_body, applied


def fix_tags_format(content: str) -> tuple[str, list[str]]:
    """Convert tags from JSON array ["A","B"] to YAML array format."""
    applied = []

    # Find tags line in frontmatter
    pattern = re.compile(r'^(tags:\s*)\[([^\]]+)\]\s*$', re.MULTILINE)
    m = pattern.search(content)
    if m:
        prefix = m.group(1).rstrip()
        items_raw = m.group(2)
        # Parse JSON-style items
        items = [item.strip().strip('"').strip("'") for item in items_raw.split(',')]
        yaml_lines = prefix + '\n' + '\n'.join(f'  - {item}' for item in items)
        content = content[:m.start()] + yaml_lines + content[m.end():]
        applied.append(f'Converted tags from JSON array to YAML array ({len(items)} items)')

    return content, applied


def fix_slug_quoting(content: str) -> tuple[str, list[str]]:
    """Remove quotes around slug value in frontmatter."""
    applied = []

    pattern = re.compile(r'^(slug:\s*)["\']([^"\']+)["\']\s*$', re.MULTILINE)
    m = pattern.search(content)
    if m:
        content = content[:m.start()] + m.group(1) + m.group(2) + content[m.end():]
        applied.append(f'Unquoted slug value: {m.group(2)}')

    return content, applied


def apply_auto_fixes(content: str) -> tuple[str, list[str]]:
    """Apply all deterministic auto-fixes in sequence. Returns (new_content, log)."""
    all_applied = []

    # Order matters: fix frontmatter first, then body
    content, fixes = fix_slug_quoting(content)
    all_applied.extend(fixes)

    content, fixes = fix_tags_format(content)
    all_applied.extend(fixes)

    content, fixes = fix_image_urls(content)
    all_applied.extend(fixes)

    content, fixes = fix_horizontal_rules(content)
    all_applied.extend(fixes)

    content, fixes = fix_faq_syntax(content)
    all_applied.extend(fixes)

    return content, all_applied


def fix_draft(draft_path: Path, write_back: bool = False) -> dict:
    """Run auto-fixes on a draft and optionally write back.
    
    Returns a report with:
    - fixes_applied: list of fix descriptions
    - pre_fix_verdict: verdict before fixes
    - post_fix_verdict: verdict after fixes (if any applied)
    - remaining_issues: issues that still need LLM/manual fix
    """
    try:
        content = draft_path.read_text(encoding='utf-8')
    except Exception as e:
        return {'error': str(e)}

    # Check before
    pre_report = validate(draft_path)
    pre_verdict = pre_report['verdict']

    # Apply fixes
    new_content, applied = apply_auto_fixes(content)

    if not applied:
        return {
            'fixes_applied': [],
            'pre_fix_verdict': pre_verdict,
            'post_fix_verdict': pre_verdict,
            'message': 'No auto-fixable issues found',
            'remaining_issues': pre_report['issues'],
        }

    # Write if requested
    if write_back:
        draft_path.write_text(new_content, encoding='utf-8')

    # Re-validate
    if write_back:
        post_report = validate(draft_path)
    else:
        # Validate the fixed content without writing
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.mdx', delete=False, encoding='utf-8') as f:
            f.write(new_content)
            temp_path = Path(f.name)
        post_report = validate(temp_path)
        temp_path.unlink()

    return {
        'fixes_applied': applied,
        'fixes_count': len(applied),
        'pre_fix_verdict': pre_verdict,
        'post_fix_verdict': post_report['verdict'],
        'pre_fix_issues': pre_report['total_issues'],
        'post_fix_issues': post_report['total_issues'],
        'written': write_back,
        'remaining_issues': post_report['issues'],
        'message': f'Applied {len(applied)} fixes. Verdict: {pre_verdict} → {post_report["verdict"]}',
    }


# =============================================================================
# Main Validator
# =============================================================================

def validate(draft_path: Path) -> dict:
    """Run all structural validation checks and return report."""
    try:
        content = draft_path.read_text(encoding='utf-8')
    except Exception as e:
        return {'error': str(e), 'verdict': 'ERROR'}

    all_issues = []
    all_stats = {}

    # Run all check groups
    fm_issues, fm = validate_frontmatter(content)
    all_issues.extend(fm_issues)

    # F10: Slug must match filename (minus .mdx extension)
    filename_stem = draft_path.stem  # e.g., "agentic-shift-final" from "agentic-shift-final.mdx"
    slug = fm.get('slug', '')
    if slug and filename_stem and slug != filename_stem:
        # Also check if slug is a substring (e.g., slug "agentic-shift" vs file "agentic-shift-final")
        all_issues.append(Issue('F10', 'medium',
                                f'Slug "{slug}" does not match filename "{filename_stem}.mdx"',
                                evidence=f'slug: {slug} | file: {filename_stem}.mdx',
                                fix=f'Rename file to {slug}.mdx or update slug to: {filename_stem}'))

    body_issues, body_stats = validate_body_structure(content)
    all_issues.extend(body_issues)
    all_stats.update(body_stats)

    comp_issues, comp_stats = validate_components(content)
    all_issues.extend(comp_issues)
    all_stats.update(comp_stats)

    img_issues = validate_images(content, fm)
    all_issues.extend(img_issues)

    table_issues, table_stats = validate_tables(content)
    all_issues.extend(table_issues)
    all_stats.update(table_stats)

    seo_issues, seo_stats = validate_seo_structure(content)
    all_issues.extend(seo_issues)
    all_stats.update(seo_stats)

    # Categorize
    critical = [i for i in all_issues if i.severity == 'critical']
    high = [i for i in all_issues if i.severity == 'high']
    medium = [i for i in all_issues if i.severity == 'medium']
    low = [i for i in all_issues if i.severity == 'low']

    # Determine verdict
    if critical:
        verdict = 'FAIL'
    elif high:
        verdict = 'WARN'
    else:
        verdict = 'PASS'

    return {
        'file': str(draft_path),
        'verdict': verdict,
        'total_issues': len(all_issues),
        'by_severity': {
            'critical': len(critical),
            'high': len(high),
            'medium': len(medium),
            'low': len(low),
        },
        'issues': [i.to_dict() for i in all_issues],
        'stats': all_stats,
    }


def format_markdown(report: dict) -> str:
    """Format report as markdown for LLM consumption."""
    lines = []
    verdict = report['verdict']
    verdict_icon = {'PASS': '✅', 'WARN': '⚠️', 'FAIL': '🔴', 'ERROR': '💀'}
    icon = verdict_icon.get(verdict, '❓')

    lines.append(f'## Structural Validation Report')
    lines.append(f'> File: `{report["file"]}`')
    lines.append(f'> Verdict: **{icon} {verdict}** | Issues: {report["total_issues"]} '
                 f'(🔴{report["by_severity"]["critical"]} 🟠{report["by_severity"]["high"]} '
                 f'🟡{report["by_severity"]["medium"]} 🔵{report["by_severity"]["low"]})')
    lines.append('')

    # Stats summary
    stats = report.get('stats', {})
    if stats:
        lines.append('### Stats')
        stat_items = []
        if 'word_count' in stats:
            stat_items.append(f'**Words**: {stats["word_count"]}')
        if 'h2_count' in stats:
            stat_items.append(f'**H2s**: {stats["h2_count"]} ({stats.get("h2_question_count", 0)} questions = {stats.get("h2_question_ratio", 0)}%)')
        if 'horizontal_rule_count' in stats:
            stat_items.append(f'**Horizontal rules**: {stats["horizontal_rule_count"]}')
        if 'table_count' in stats:
            stat_items.append(f'**Tables**: {stats["table_count"]}')
        if 'citation_capsule_count' in stats:
            stat_items.append(f'**CitationCapsules**: {stats["citation_capsule_count"]}')
        if 'faq_item_count' in stats:
            stat_items.append(f'**FAQItems**: {stats["faq_item_count"]}')
        lines.append(' | '.join(stat_items))
        lines.append('')

    # Issues table
    if report['issues']:
        lines.append('### Issues')
        lines.append('| Severity | Check | Line | Issue |')
        lines.append('|----------|-------|------|-------|')
        sev_icons = {'critical': '🔴', 'high': '🟠', 'medium': '🟡', 'low': '🔵'}
        for issue in report['issues']:
            icon = sev_icons.get(issue['severity'], '⚪')
            line_str = f"L{issue['line']}" if issue.get('line') else "—"
            msg = issue['message']
            if issue.get('evidence'):
                msg += f' | Evidence: {issue["evidence"][:60]}'
            lines.append(f'| {icon} {issue["severity"].upper()} | {issue["check"]} | {line_str} | {msg} |')
        lines.append('')

        # Fix list
        fixable = [i for i in report['issues'] if i.get('fix')]
        if fixable:
            lines.append('### Fix List')
            for idx, issue in enumerate(fixable, 1):
                lines.append(f'{idx}. **{issue["check"]}** (L{issue.get("line", "?")}) — {issue["fix"]}')
            lines.append('')
    else:
        lines.append('### All structural checks passed! ✅')
        lines.append('')

    lines.append('---')
    lines.append('*Generated by blog_validate.py — deterministic v2.1 template linter*')

    return '\n'.join(lines)


# =============================================================================
# CLI
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description='Blog Structural Validator — deterministic v2.1 template compliance linter'
    )
    parser.add_argument('draft_path', type=str, help='Path to the draft MDX file')
    parser.add_argument('--format', choices=['json', 'markdown'], default='json',
                        help='Output format (default: json)')
    parser.add_argument('--save', type=str, default=None,
                        help='Save markdown report to this path')
    parser.add_argument('--fix', action='store_true',
                        help='Apply deterministic auto-fixes (horizontal rules, FAQ syntax, image URLs, tags, slug quoting)')
    parser.add_argument('--write', action='store_true',
                        help='Write fixes back to the draft file (requires --fix)')

    args = parser.parse_args()

    draft_path = Path(args.draft_path).resolve()
    if not draft_path.exists():
        print(f"Error: File not found: {draft_path}", file=sys.stderr)
        sys.exit(3)

    if args.fix:
        # Fix mode: apply auto-fixes, then report remaining issues
        fix_report = fix_draft(draft_path, write_back=args.write)
        if args.format == 'markdown':
            lines = ['## Auto-Fix Report']
            lines.append(f'> File: `{draft_path}`')
            lines.append(f'> Verdict: **{fix_report["pre_fix_verdict"]}** → **{fix_report["post_fix_verdict"]}**')
            lines.append('')
            if fix_report.get('fixes_applied'):
                lines.append('### Fixes Applied')
                for i, fix in enumerate(fix_report['fixes_applied'], 1):
                    lines.append(f'{i}. {fix}')
                lines.append('')
            remaining = fix_report.get('remaining_issues', [])
            if remaining:
                lines.append(f'### Remaining Issues ({len(remaining)})')
                for issue in remaining:
                    sev = issue.get('severity', '?').upper()
                    lines.append(f'- **{sev}** ({issue["check"]}): {issue["message"]}')
                lines.append('')
            lines.append(f'Written: {"Yes" if args.write else "No (dry run)"}')
            lines.append('---')
            lines.append('*Generated by blog_validate.py --fix*')
            print('\n'.join(lines))
        else:
            print(json.dumps(fix_report, indent=2))

        # Exit based on post-fix verdict
        post = fix_report.get('post_fix_verdict', 'ERROR')
        if post == 'FAIL':
            sys.exit(2)
        elif post == 'WARN':
            sys.exit(1)
        else:
            sys.exit(0)
    else:
        # Check mode: validate and report
        report = validate(draft_path)

        if args.format == 'markdown' or args.save:
            md = format_markdown(report)
            if args.save:
                Path(args.save).write_text(md, encoding='utf-8')
                print(f"Report saved to: {args.save}", file=sys.stderr)
            if args.format == 'markdown':
                print(md)
            else:
                print(json.dumps(report, indent=2))
        else:
            print(json.dumps(report, indent=2))

        # Exit codes
        verdict = report.get('verdict', 'ERROR')
        if verdict == 'FAIL':
            sys.exit(2)
        elif verdict == 'WARN':
            sys.exit(1)
        else:
            sys.exit(0)


if __name__ == '__main__':
    main()
