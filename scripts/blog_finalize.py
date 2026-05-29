#!/usr/bin/env python3
"""
Blog Finalize — Last-Mile Auto-Fix Script

Runs deterministic checks on a blog draft and auto-fixes what it can.
Produces a JSON report of what was fixed, what needs manual attention,
and whether the draft is ready for publication.

Usage:
    # Check only (no modifications)
    python blog_finalize.py <draft_path> --check

    # Auto-fix what's possible
    python blog_finalize.py <draft_path> --fix

    # Auto-fix and write back to file
    python blog_finalize.py <draft_path> --fix --write

Example:
    python blog_finalize.py projects/acme/content/blog/drafts/article.mdx --fix --write
"""

import argparse
import json
import re
import sys
from pathlib import Path
from datetime import datetime


AI_PHRASES = [
    "in today's digital landscape",
    "it's important to note",
    "in conclusion",
    "dive into", "deep dive",
    "game-changer", "game changer",
    "navigate the landscape",
    "revolutionize", "revolutionizing",
    "comprehensive guide",
    "in the ever-evolving world",
    "seamlessly", "seamless integration",
    "empower", "empowering",
    "cutting-edge", "state-of-the-art",
    "harness the power",
    "at its core",
    "tapestry", "rich tapestry",
    "leverage",
    "delve into", "delve deeper",
    "realm of",
    "myriad of",
    "plethora of",
    "paradigm shift",
    "synergy", "synergize",
    "robust solution",
    "holistic approach",
    "elevate your",
    "unlock the potential",
    "streamline your",
    "take it to the next level",
]

AI_PHRASE_REPLACEMENTS = {
    "leverage": "use",
    "utilize": "use",
    "in today's digital landscape": "today",
    "it's important to note": "notably",
    "in conclusion": "to summarize",
    "game-changer": "breakthrough",
    "game changer": "breakthrough",
    "seamlessly": "smoothly",
    "seamless integration": "smooth integration",
    "cutting-edge": "advanced",
    "state-of-the-art": "modern",
    "harness the power": "use the power",
    "delve into": "explore",
    "delve deeper": "explore further",
    "myriad of": "many",
    "plethora of": "many",
    "paradigm shift": "fundamental change",
    "robust solution": "reliable solution",
    "holistic approach": "comprehensive approach",
    "elevate your": "improve your",
    "unlock the potential": "tap into the potential",
    "streamline your": "simplify your",
    "take it to the next level": "go further",
    "dive into": "explore",
    "deep dive": "thorough look",
    "navigate the landscape": "work through",
    "realm of": "area of",
    "empower": "enable",
    "empowering": "enabling",
    "revolutionize": "transform",
    "revolutionizing": "transforming",
    "at its core": "fundamentally",
}


def extract_frontmatter(content: str) -> dict:
    """Extract YAML frontmatter as a dict."""
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if not match:
        return {}
    fm_text = match.group(1)
    result = {}
    current_key = None
    for line in fm_text.split('\n'):
        # YAML array item (e.g., "  - influencer marketing")
        if line.strip().startswith('- ') and current_key:
            item = line.strip()[2:].strip()
            if current_key in result:
                result[current_key] += ', ' + item
            else:
                result[current_key] = item
            continue
        if ':' in line and not line.startswith(' ') and not line.startswith('\t'):
            key, _, value = line.partition(':')
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            current_key = key if key else None
            if key and value:
                result[key] = value
            elif key:
                # Key with no inline value — may have YAML array items below
                # Mark as present but empty; array items will fill it in
                result.setdefault(key, '')
    return result


def get_frontmatter_span(content: str) -> tuple[int, int] | None:
    """Return (start, end) byte offsets of the frontmatter block including delimiters."""
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if match:
        return match.start(), match.end()
    return None


def add_frontmatter_field(content: str, field: str, value: str) -> str:
    """Insert a field into existing frontmatter, before the closing ---."""
    match = re.match(r'^(---\s*\n)(.*?)(\n---\s*\n)', content, re.DOTALL)
    if not match:
        return content
    prefix = match.group(1)
    fm_body = match.group(2)
    suffix = match.group(3)
    rest = content[match.end():]
    return f'{prefix}{fm_body}\n{field}: "{value}"{suffix}{rest}'


def check_frontmatter(content: str) -> dict:
    """Check frontmatter completeness and return issues + auto-fixes."""
    fm = extract_frontmatter(content)
    issues = []
    auto_fixes = []

    required = ['title', 'description', 'slug', 'date', 'author']
    for field in required:
        if not fm.get(field):
            issues.append({
                'field': field,
                'severity': 'critical' if field in ('title', 'slug') else 'high',
                'message': f"Missing frontmatter field: {field}",
                'auto_fixable': False,
            })

    # lastUpdated can be auto-added if missing
    if not fm.get('lastUpdated'):
        issues.append({
            'field': 'lastUpdated',
            'severity': 'medium',
            'message': "Missing recommended field: lastUpdated",
            'auto_fixable': True,
            'fix_value': datetime.now().strftime('%Y-%m-%d'),
        })
        auto_fixes.append({
            'action': 'add_frontmatter',
            'field': 'lastUpdated',
            'value': datetime.now().strftime('%Y-%m-%d'),
        })

    # NOTE: ogImage, twitterCard are BANNED in v2.1 — auto-generated by platform.
    # Do NOT recommend adding them.

    return {'issues': issues, 'auto_fixes': auto_fixes}


def check_ai_phrases(content: str) -> dict:
    """Detect AI phrases and propose replacements."""
    issues = []
    auto_fixes = []

    lines = content.split('\n')

    # Find content start (skip frontmatter)
    in_frontmatter = False
    content_start = 0
    for i, line in enumerate(lines):
        if i == 0 and line.strip() == '---':
            in_frontmatter = True
            continue
        if in_frontmatter and line.strip() == '---':
            content_start = i + 1
            break

    for line_num, line in enumerate(lines[content_start:], start=content_start + 1):
        stripped = line.strip().lower()
        if stripped.startswith(('```', '<svg', '<script', '<!--', '<rect', '<text', '<line', '<path', '<defs')):
            continue

        line_lower = line.lower()
        for phrase in AI_PHRASES:
            if phrase in line_lower:
                if phrase == "leverage" and any(w in line_lower for w in ['financial', 'debt', 'ratio', 'buyout']):
                    continue
                # Skip if in a CitationCapsule or blockquote
                if line.strip().startswith('>') or '<CitationCapsule>' in line:
                    continue

                replacement = AI_PHRASE_REPLACEMENTS.get(phrase)
                issues.append({
                    'phrase': phrase,
                    'line': line_num,
                    'severity': 'high',
                    'message': f"AI phrase '{phrase}' on line {line_num}",
                    'auto_fixable': replacement is not None,
                    'replacement': replacement,
                    'context': line.strip()[:120],
                })
                if replacement:
                    auto_fixes.append({
                        'action': 'replace_phrase',
                        'old': phrase,
                        'new': replacement,
                        'line': line_num,
                    })

    return {'issues': issues, 'auto_fixes': auto_fixes}


KNOWN_INTERNAL_LINKS = {
    # keyword fragments → (path, default anchor text)
    'creator intelligence': ('/solutions/creator-intelligence/', 'creator intelligence solutions'),
    'social intelligence': ('/solutions/creator-intelligence/', 'social intelligence solutions'),
    'influencer discovery': ('/features/influencer-discovery/', 'influencer discovery'),
    'automated discovery': ('/features/influencer-discovery/', 'automated influencer discovery'),
    'engagement calculator': ('/tools/engagement-calculator/', 'engagement calculator'),
    'engagement rate': ('/tools/engagement-calculator/', 'engagement rate calculator'),
    'pricing': ('/pricing/', 'pricing'),
    'api': ('/docs/external-api-v1/', 'external API'),
    'external api': ('/docs/external-api-v1/', 'external API v1'),
    'demo': ('/pricing/', 'book a demo'),
    'book a demo': ('/pricing/', 'book a demo'),
    'agentic': ('/blog/chat-based-creator-research/', 'agentic creator research'),
    'chat-based': ('/blog/chat-based-creator-research/', 'chat-based creator research'),
    'network intelligence': ('/solutions/creator-intelligence/', 'network intelligence'),
    'social mentions': ('/blog/social-mentions-lead-generation/', 'social mention monitoring'),
    'fake follower': ('/blog/fake-followers-explained/', 'fake follower detection'),
}


def resolve_internal_links(content: str, project_path: Path | None = None) -> dict:
    """Resolve [INTERNAL-LINK: anchor → target] placeholders into real links.

    Uses a known sitemap + keyword matching. If project_path is provided,
    also scans content/blog/drafts/ for slug-based paths.
    """
    issues = []
    auto_fixes = []

    # Build extended link map from project drafts if available
    link_map = dict(KNOWN_INTERNAL_LINKS)
    if project_path:
        drafts_dir = project_path / 'content' / 'blog' / 'drafts'
        if drafts_dir.exists():
            for draft_file in drafts_dir.glob('*.md*'):
                try:
                    draft_content = draft_file.read_text(encoding='utf-8')
                    fm = extract_frontmatter(draft_content)
                    slug = fm.get('slug', '')
                    title = fm.get('title', '')
                    if slug and title:
                        # Add title keywords as lookup keys
                        title_lower = title.lower()
                        link_map[title_lower] = (f'/blog/{slug}/', title)
                        # Also add first 3 significant words
                        words = [w for w in title_lower.split() if len(w) > 3][:3]
                        if words:
                            link_map[' '.join(words)] = (f'/blog/{slug}/', title)
                except Exception:
                    continue

    # Find all [INTERNAL-LINK: ...] patterns
    pattern = re.compile(
        r'\[INTERNAL-LINK:\s*([^\]→]+?)(?:\s*→\s*([^\]]+))?\]',
        re.IGNORECASE,
    )

    for m in pattern.finditer(content):
        full_match = m.group(0)
        anchor_hint = m.group(1).strip()
        target_hint = (m.group(2) or '').strip()
        line_num = content[:m.start()].count('\n') + 1

        # Try to resolve: check target_hint first, then anchor_hint
        resolved_path = None
        resolved_anchor = None

        for hint in [target_hint.lower(), anchor_hint.lower()]:
            if not hint:
                continue
            # Exact match
            if hint in link_map:
                resolved_path, resolved_anchor = link_map[hint]
                break
            # Substring match — find best overlap
            best_score = 0
            for key, (path, anchor) in link_map.items():
                # Check if key words appear in the hint or vice versa
                key_words = set(key.split())
                hint_words = set(hint.split())
                overlap = len(key_words & hint_words)
                if overlap > best_score:
                    best_score = overlap
                    resolved_path = path
                    resolved_anchor = anchor
            if best_score >= 1:
                break

        if resolved_path:
            # Use target_hint as anchor text if it reads well, otherwise use resolved_anchor
            anchor_text = target_hint if target_hint and len(target_hint) < 80 else resolved_anchor
            replacement = f'[{anchor_text}]({resolved_path})'
            auto_fixes.append({
                'action': 'resolve_internal_link',
                'old': full_match,
                'new': replacement,
                'line': line_num,
            })
        else:
            issues.append({
                'type': 'Unresolved internal link',
                'line': line_num,
                'severity': 'critical',
                'message': f"Cannot resolve internal link on line {line_num}: {full_match[:80]}",
                'auto_fixable': False,
            })

    return {'issues': issues, 'auto_fixes': auto_fixes}


# =============================================================================
# V2.1 COMPLIANCE CHECKS
# =============================================================================

VALID_AUTHOR_IDS = ['max-eisenhardt', 'alex-rivera', 'jordan-chen', 'acme-team']
VALID_SILOS = ['creator-analytics', 'ai-workflows', 'network-intelligence', 'industry', 'influencer-marketing']
BANNED_FRONTMATTER_FIELDS = ['ogImage', 'twitterCard', 'canonicalUrl', 'category', 'authorRole', 'authorBio', 'authorImage', 'editor', 'reviewer', 'excerpt']
EDITORIAL_MARKERS = [
    r'\[UNIQUE INSIGHT\]',
    r'\[ORIGINAL DATA\]',
    r'\[PERSONAL EXPERIENCE\]',
    r'\[INTERNAL-LINK:[^\]]*\]',
    r'\[VISUAL PLACEHOLDER:[^\]]*\]',
]


def check_v21_banned_elements(content: str) -> dict:
    """Check for elements banned in v2.1 template."""
    issues = []
    auto_fixes = []

    # Strip frontmatter for body checks
    body = content
    fm_match = re.match(r'^---\s*\n.*?\n---\s*\n', content, re.DOTALL)
    if fm_match:
        body = content[fm_match.end():]

    # 1. Check for <script> tags (should be auto-generated)
    script_matches = list(re.finditer(r'<script[^>]*>.*?</script>', content, re.DOTALL | re.IGNORECASE))
    for m in script_matches:
        line_num = content[:m.start()].count('\n') + 1
        issues.append({
            'type': 'banned_element',
            'element': '<script>',
            'line': line_num,
            'severity': 'critical',
            'message': f"v2.1 VIOLATION: <script> tag on line {line_num} — JSON-LD is auto-generated",
            'auto_fixable': True,
        })
        auto_fixes.append({
            'action': 'remove_pattern',
            'pattern': m.group(0),
            'line': line_num,
        })

    # 2. Check for H1 heading in body (title comes from frontmatter)
    h1_matches = list(re.finditer(r'^# [^\n]+', body, re.MULTILINE))
    for m in h1_matches:
        line_num = content[:content.index(m.group(0))].count('\n') + 1 if m.group(0) in content else 0
        issues.append({
            'type': 'banned_element',
            'element': 'H1 heading',
            'line': line_num,
            'severity': 'critical',
            'message': f"v2.1 VIOLATION: H1 heading in body on line {line_num} — title comes from frontmatter",
            'auto_fixable': True,
        })
        auto_fixes.append({
            'action': 'remove_pattern',
            'pattern': m.group(0) + '\n',
            'line': line_num,
        })

    # 3. Check for HTML comments (breaks MDX)
    html_comment_matches = list(re.finditer(r'<!--.*?-->', content, re.DOTALL))
    for m in html_comment_matches:
        line_num = content[:m.start()].count('\n') + 1
        issues.append({
            'type': 'banned_element',
            'element': 'HTML comment',
            'line': line_num,
            'severity': 'critical',
            'message': f"v2.1 VIOLATION: HTML comment on line {line_num} — use {{/* */}} instead",
            'auto_fixable': False,
        })

    # 4. Check for "About the Author" section
    about_match = re.search(r'#{2,3}\s*About the Author.*?(?=^#{2,3}|\Z)', body, re.MULTILINE | re.DOTALL | re.IGNORECASE)
    if about_match:
        line_num = body[:about_match.start()].count('\n') + 1
        issues.append({
            'type': 'banned_element',
            'element': 'About the Author section',
            'line': line_num,
            'severity': 'critical',
            'message': f"v2.1 VIOLATION: 'About the Author' section — this is auto-rendered from authors.json",
            'auto_fixable': True,
        })
        auto_fixes.append({
            'action': 'remove_pattern',
            'pattern': about_match.group(0),
            'line': line_num,
        })

    # 5. Check for audioUrl leaked into body text
    audiourl_body_matches = list(re.finditer(r'^audioUrl:.*$', body, re.MULTILINE))
    for m in audiourl_body_matches:
        line_num = content[:content.index(m.group(0), fm_match.end() if fm_match else 0)].count('\n') + 1
        issues.append({
            'type': 'banned_element',
            'element': 'audioUrl in body',
            'line': line_num,
            'severity': 'critical',
            'message': f"v2.1 VIOLATION: audioUrl leaked into body on line {line_num} — must only appear in frontmatter",
            'auto_fixable': True,
        })
        auto_fixes.append({
            'action': 'remove_line',
            'pattern': m.group(0),
            'line': line_num,
        })

    # 6. Check for audioUrl corrupting table separators
    table_sep_matches = list(re.finditer(r'^\|---\s*\naudioUrl:.*$', body, re.MULTILINE))
    for m in table_sep_matches:
        line_num = content[:content.index(m.group(0), fm_match.end() if fm_match else 0)].count('\n') + 1
        # Extract the corrupted line and rebuild clean separator
        issues.append({
            'type': 'banned_element',
            'element': 'audioUrl corrupting table separator',
            'line': line_num,
            'severity': 'critical',
            'message': f"v2.1 VIOLATION: audioUrl corrupted table separator on line {line_num}",
            'auto_fixable': True,
        })
        auto_fixes.append({
            'action': 'remove_pattern',
            'pattern': m.group(0),
            'line': line_num,
        })

    # 7. Check for inline SVG elements
    svg_matches = list(re.finditer(r'<svg[^>]*>.*?</svg>', content, re.DOTALL | re.IGNORECASE))
    for m in svg_matches:
        line_num = content[:m.start()].count('\n') + 1
        issues.append({
            'type': 'banned_element',
            'element': 'inline SVG',
            'line': line_num,
            'severity': 'critical',
            'message': f"v2.1 VIOLATION: Inline SVG on line {line_num} — use markdown tables instead",
            'auto_fixable': False,
        })

    return {'issues': issues, 'auto_fixes': auto_fixes}


def check_v21_frontmatter(content: str) -> dict:
    """Check frontmatter for v2.1 compliance."""
    fm = extract_frontmatter(content)
    issues = []
    auto_fixes = []

    # Required fields in v2.1
    v21_required = ['title', 'slug', 'description', 'date', 'author', 'silo', 'coverImage', 'tags', 'lastUpdated']
    for field in v21_required:
        if not fm.get(field):
            issues.append({
                'field': field,
                'severity': 'critical',
                'message': f"v2.1 VIOLATION: Missing required frontmatter field: {field}",
                'auto_fixable': field == 'lastUpdated',
            })
            if field == 'lastUpdated':
                auto_fixes.append({
                    'action': 'add_frontmatter',
                    'field': 'lastUpdated',
                    'value': datetime.now().strftime('%Y-%m-%d'),
                })

    # Check author is an ID, not a display name
    author = fm.get('author', '')
    if author and author not in VALID_AUTHOR_IDS:
        # Check if it looks like a display name (contains spaces or capitals)
        if ' ' in author or author[0].isupper():
            issues.append({
                'field': 'author',
                'severity': 'critical',
                'message': f"v2.1 VIOLATION: author must be an ID (e.g., max-eisenhardt), not display name: '{author}'",
                'auto_fixable': False,
            })

    # Check silo is valid
    silo = fm.get('silo', '')
    if silo and silo not in VALID_SILOS:
        issues.append({
            'field': 'silo',
            'severity': 'high',
            'message': f"v2.1 WARNING: Unknown silo '{silo}' — valid silos: {', '.join(VALID_SILOS)}",
            'auto_fixable': False,
        })

    # Check for banned frontmatter fields
    for banned in BANNED_FRONTMATTER_FIELDS:
        if fm.get(banned):
            issues.append({
                'field': banned,
                'severity': 'critical',
                'message': f"v2.1 VIOLATION: Banned frontmatter field: {banned} — this is auto-generated",
                'auto_fixable': False,
            })

    return {'issues': issues, 'auto_fixes': auto_fixes}


def check_v21_components(content: str) -> dict:
    """Check for required v2.1 components and correct usage."""
    issues = []

    # Strip frontmatter
    body = content
    fm_match = re.match(r'^---\s*\n.*?\n---\s*\n', content, re.DOTALL)
    if fm_match:
        body = content[fm_match.end():]

    # 1. Check for CitationCapsule usage
    citation_count = len(re.findall(r'<CitationCapsule[\s>]', body))
    if citation_count == 0:
        issues.append({
            'type': 'missing_component',
            'component': 'CitationCapsule',
            'severity': 'high',
            'message': "v2.1 VIOLATION: No <CitationCapsule> components found (target: 3-6)",
            'auto_fixable': False,
        })
    elif citation_count < 3:
        issues.append({
            'type': 'low_count',
            'component': 'CitationCapsule',
            'severity': 'medium',
            'message': f"v2.1 WARNING: Low CitationCapsule count: {citation_count} (target: 3-6)",
            'auto_fixable': False,
        })

    # 2. Check for FAQPage/FAQItem usage
    has_faq_page = '<FAQPage>' in body
    has_faq_item = '<FAQItem' in body
    faq_h3_count = len(re.findall(r'^### .+\?', body, re.MULTILINE))

    if faq_h3_count > 0 and not has_faq_item:
        issues.append({
            'type': 'wrong_faq_format',
            'severity': 'critical',
            'message': f"v2.1 VIOLATION: {faq_h3_count} FAQ-style H3 headings found — use <FAQPage>/<FAQItem> components instead",
            'auto_fixable': False,
        })

    if has_faq_item and not has_faq_page:
        issues.append({
            'type': 'missing_wrapper',
            'component': 'FAQPage',
            'severity': 'critical',
            'message': "v2.1 VIOLATION: <FAQItem> found without <FAQPage> wrapper",
            'auto_fixable': False,
        })

    # 3. Check for markdown in CitationCapsule (should be plain text)
    citation_blocks = re.findall(r'<CitationCapsule>(.*?)</CitationCapsule>', body, re.DOTALL)
    for i, block in enumerate(citation_blocks):
        if re.search(r'\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\)', block):
            issues.append({
                'type': 'invalid_content',
                'component': 'CitationCapsule',
                'severity': 'high',
                'message': f"v2.1 VIOLATION: Markdown formatting found in CitationCapsule #{i+1} — use plain text only",
                'auto_fixable': False,
            })

    # 4. Check for markdown in FAQItem (should be plain text)
    faq_answers = re.findall(r'<FAQItem[^>]*>(.*?)</FAQItem>', body, re.DOTALL)
    for i, answer in enumerate(faq_answers):
        if re.search(r'\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\)', answer):
            issues.append({
                'type': 'invalid_content',
                'component': 'FAQItem',
                'severity': 'high',
                'message': f"v2.1 VIOLATION: Markdown formatting found in FAQItem #{i+1} — use plain text only",
                'auto_fixable': False,
            })

    return {'issues': issues, 'auto_fixes': []}


def check_v21_editorial_markers(content: str) -> dict:
    """Check for editorial markers that must be stripped before delivery."""
    issues = []
    auto_fixes = []

    for pattern in EDITORIAL_MARKERS:
        matches = list(re.finditer(pattern, content, re.IGNORECASE))
        for m in matches:
            line_num = content[:m.start()].count('\n') + 1
            issues.append({
                'type': 'editorial_marker',
                'marker': m.group(0)[:50],
                'line': line_num,
                'severity': 'critical',
                'message': f"v2.1 VIOLATION: Editorial marker on line {line_num}: {m.group(0)[:50]}",
                'auto_fixable': True,
            })
            auto_fixes.append({
                'action': 'remove_pattern',
                'pattern': m.group(0),
                'line': line_num,
            })

    return {'issues': issues, 'auto_fixes': auto_fixes}


def check_v21_urls(content: str) -> dict:
    """Check that internal URLs use relative paths, not absolute."""
    issues = []
    auto_fixes = []

    # Find absolute URLs to acme.com
    absolute_links = re.findall(r'\[([^\]]*)\]\((https://acme\.com[^)]*)\)', content)
    for anchor, url in absolute_links:
        # Extract the path
        path = url.replace('https://acme.com', '')
        line_num = content[:content.index(url)].count('\n') + 1 if url in content else 0
        issues.append({
            'type': 'absolute_url',
            'url': url,
            'line': line_num,
            'severity': 'high',
            'message': f"v2.1 VIOLATION: Absolute URL should be relative: {url} → {path}",
            'auto_fixable': True,
            'fix_value': path,
        })
        auto_fixes.append({
            'action': 'replace_url',
            'old': url,
            'new': path,
            'line': line_num,
        })

    return {'issues': issues, 'auto_fixes': auto_fixes}


# =============================================================================
# ORIGINAL CHECKS (pre-v2.1)
# =============================================================================

def check_placeholders(content: str) -> dict:
    """Check for leftover placeholder markers (excluding [INTERNAL-LINK:] which is handled by resolver)."""
    issues = []
    patterns = [
        # NOTE: [INTERNAL-LINK:] is NOT here — handled by resolve_internal_links()
        (r'\[IMAGE:', 'Image placeholder'),
        (r'\[CHART:', 'Chart placeholder'),
        (r'\[TODO:', 'TODO marker'),
        (r'TODO:image', 'TODO:image marker'),
        (r'placeholder\.com', 'placeholder.com URL'),
        (r'example\.com/image', 'example.com image URL'),
    ]

    for pattern, name in patterns:
        matches = list(re.finditer(pattern, content, re.IGNORECASE))
        for m in matches:
            line_num = content[:m.start()].count('\n') + 1
            issues.append({
                'type': name,
                'line': line_num,
                'severity': 'critical',
                'message': f"{name} on line {line_num}",
                'auto_fixable': False,
            })

    return {'issues': issues, 'auto_fixes': []}


def check_links(content: str) -> dict:
    """Check internal and external link quality."""
    issues = []

    # Strip frontmatter
    body = content
    fm_match = re.match(r'^---\s*\n.*?\n---\s*\n', content, re.DOTALL)
    if fm_match:
        body = content[fm_match.end():]

    # Internal links
    internal = re.findall(r'\[([^\]]*)\]\((\/[^)]*)\)', body)
    external = re.findall(r'\[([^\]]*)\]\((https?://[^)]*)\)', body)

    if len(internal) == 0:
        issues.append({
            'severity': 'critical',
            'message': "No internal links found (target: 3-10)",
            'auto_fixable': False,
        })
    elif len(internal) < 3:
        issues.append({
            'severity': 'high',
            'message': f"Low internal link count: {len(internal)} (target: 3-10)",
            'auto_fixable': False,
        })

    if len(external) < 3:
        issues.append({
            'severity': 'high',
            'message': f"Low external citation count: {len(external)} (target: 3+)",
            'auto_fixable': False,
        })

    # Check for broken link patterns
    broken = re.findall(r'\[([^\]]*)\]\(\s*\)', body)
    for b in broken:
        issues.append({
            'severity': 'critical',
            'message': f"Empty link target for anchor: '{b}'",
            'auto_fixable': False,
        })

    return {
        'issues': issues,
        'auto_fixes': [],
        'counts': {
            'internal': len(internal),
            'external': len(external),
            'broken': len(broken),
        },
    }


def check_images(content: str) -> dict:
    """Check image presence and alt text."""
    issues = []

    body = content
    fm_match = re.match(r'^---\s*\n.*?\n---\s*\n', content, re.DOTALL)
    if fm_match:
        body = content[fm_match.end():]

    # Markdown images
    md_images = re.findall(r'!\[([^\]]*)\]\(([^)]*)\)', body)
    # HTML images
    html_images = re.findall(r'<img[^>]*src=["\']([^"\']*)["\'][^>]*>', body)

    total_images = len(md_images) + len(html_images)

    if total_images == 0:
        issues.append({
            'severity': 'high',
            'message': "No images found (target: 2+ for visual engagement)",
            'auto_fixable': False,
        })
    elif total_images < 2:
        issues.append({
            'severity': 'medium',
            'message': f"Low image count: {total_images} (target: 2+)",
            'auto_fixable': False,
        })

    # Check alt text
    for alt, url in md_images:
        if not alt.strip():
            line_num = content[:content.index(f'![]({url})')].count('\n') + 1 if f'![]({url})' in content else 0
            issues.append({
                'severity': 'high',
                'message': f"Image missing alt text: {url[:60]}",
                'auto_fixable': False,
                'line': line_num,
            })

    return {
        'issues': issues,
        'auto_fixes': [],
        'count': total_images,
    }


def check_schema(content: str) -> dict:
    """Check for JSON-LD schema markup."""
    issues = []

    schema_types = re.findall(r'"@type":\s*"(\w+)"', content)
    unique_types = list(set(schema_types))

    if not schema_types:
        issues.append({
            'severity': 'high',
            'message': "No JSON-LD schema markup found (need: BlogPosting + 1 more)",
            'auto_fixable': False,
        })
    elif 'BlogPosting' not in unique_types:
        issues.append({
            'severity': 'high',
            'message': f"Missing BlogPosting schema (found: {', '.join(unique_types)})",
            'auto_fixable': False,
        })
    elif len([t for t in unique_types if t not in ('Question', 'Answer', 'ListItem', 'ImageObject', 'Person', 'Organization', 'WebPage')]) < 2:
        pass  # BlogPosting + at least one more top-level type is fine

    return {
        'issues': issues,
        'auto_fixes': [],
        'schema_types': unique_types,
    }


def apply_fixes(content: str, all_fixes: list[dict]) -> tuple[str, list[str]]:
    """Apply auto-fixes to content and return (new_content, applied_fixes_log)."""
    applied = []

    # Apply pattern removals first (v2.1 banned elements, editorial markers)
    remove_fixes = [f for f in all_fixes if f['action'] == 'remove_pattern']
    for fix in remove_fixes:
        pattern = fix['pattern']
        if pattern in content:
            content = content.replace(pattern, '', 1)
            applied.append(f"Removed: {pattern[:60]}...")

    # Apply URL replacements (v2.1 absolute → relative)
    url_fixes = [f for f in all_fixes if f['action'] == 'replace_url']
    for fix in url_fixes:
        if fix['old'] in content:
            content = content.replace(fix['old'], fix['new'])
            applied.append(f"Fixed URL: {fix['old'][:40]} → {fix['new']}")

    # Apply frontmatter additions
    fm_fixes = [f for f in all_fixes if f['action'] == 'add_frontmatter']
    for fix in fm_fixes:
        content = add_frontmatter_field(content, fix['field'], fix['value'])
        applied.append(f"Added frontmatter: {fix['field']} = \"{fix['value']}\"")

    # Apply internal link resolutions
    link_fixes = [f for f in all_fixes if f['action'] == 'resolve_internal_link']
    for fix in link_fixes:
        if fix['old'] in content:
            content = content.replace(fix['old'], fix['new'], 1)
            applied.append(f"Resolved internal link: '{fix['old'][:60]}...' → '{fix['new']}'")

    # Apply phrase replacements (case-preserving)
    phrase_fixes = [f for f in all_fixes if f['action'] == 'replace_phrase']
    for fix in phrase_fixes:
        old = fix['old']
        new = fix['new']

        # Case-preserving replacement
        def replace_preserving_case(match):
            original = match.group(0)
            if original[0].isupper():
                return new[0].upper() + new[1:]
            return new

        pattern = re.compile(re.escape(old), re.IGNORECASE)
        new_content = pattern.sub(replace_preserving_case, content)
        if new_content != content:
            content = new_content
            applied.append(f"Replaced AI phrase: '{old}' → '{new}'")

    # Clean up multiple blank lines left by removals
    content = re.sub(r'\n{3,}', '\n\n', content)

    return content, applied


def run_check(draft_path: Path, project_path: Path | None = None, v21_mode: bool = True) -> dict:
    """Run all checks on a draft and return comprehensive report.
    
    Args:
        draft_path: Path to the draft file
        project_path: Optional project root for internal link resolution
        v21_mode: If True (default), run v2.1 compliance checks. Set False for legacy mode.
    """
    try:
        content = draft_path.read_text(encoding='utf-8')
    except Exception as e:
        return {'error': f"Cannot read file: {e}"}

    # Run v2.1 compliance checks (new)
    v21_banned_result = check_v21_banned_elements(content) if v21_mode else {'issues': [], 'auto_fixes': []}
    v21_fm_result = check_v21_frontmatter(content) if v21_mode else {'issues': [], 'auto_fixes': []}
    v21_components_result = check_v21_components(content) if v21_mode else {'issues': [], 'auto_fixes': []}
    v21_markers_result = check_v21_editorial_markers(content) if v21_mode else {'issues': [], 'auto_fixes': []}
    v21_urls_result = check_v21_urls(content) if v21_mode else {'issues': [], 'auto_fixes': []}

    # Run original checks
    fm_result = check_frontmatter(content)
    ai_result = check_ai_phrases(content)
    link_resolver_result = resolve_internal_links(content, project_path)
    placeholder_result = check_placeholders(content)
    link_result = check_links(content)
    image_result = check_images(content)
    
    # Skip schema check in v2.1 mode (schema is auto-generated)
    schema_result = {'issues': [], 'auto_fixes': [], 'schema_types': []} if v21_mode else check_schema(content)

    # Aggregate all issues
    all_issues = (
        v21_banned_result['issues'] +
        v21_fm_result['issues'] +
        v21_components_result['issues'] +
        v21_markers_result['issues'] +
        v21_urls_result['issues'] +
        fm_result['issues'] +
        ai_result['issues'] +
        link_resolver_result['issues'] +
        placeholder_result['issues'] +
        link_result['issues'] +
        image_result['issues'] +
        schema_result['issues']
    )

    # Aggregate all auto-fixes
    all_fixes = (
        v21_banned_result['auto_fixes'] +
        v21_fm_result['auto_fixes'] +
        v21_markers_result['auto_fixes'] +
        v21_urls_result['auto_fixes'] +
        fm_result['auto_fixes'] +
        ai_result['auto_fixes'] +
        link_resolver_result['auto_fixes']
    )

    # Categorize by severity
    critical = [i for i in all_issues if i.get('severity') == 'critical']
    high = [i for i in all_issues if i.get('severity') == 'high']
    medium = [i for i in all_issues if i.get('severity') == 'medium']
    low = [i for i in all_issues if i.get('severity') == 'low']

    auto_fixable = [i for i in all_issues if i.get('auto_fixable')]
    manual_required = [i for i in all_issues if not i.get('auto_fixable')]

    # Determine readiness
    if critical:
        readiness = 'BLOCKED'
    elif high:
        readiness = 'FIX_REQUIRED'
    elif medium:
        readiness = 'READY_WITH_WARNINGS'
    else:
        readiness = 'READY'

    return {
        'draft': str(draft_path),
        'readiness': readiness,
        'total_issues': len(all_issues),
        'auto_fixable_count': len(auto_fixable),
        'manual_required_count': len(manual_required),
        'by_severity': {
            'critical': len(critical),
            'high': len(high),
            'medium': len(medium),
            'low': len(low),
        },
        'issues': {
            'critical': [i['message'] for i in critical],
            'high': [i['message'] for i in high],
            'medium': [i['message'] for i in medium],
            'low': [i['message'] for i in low],
        },
        'auto_fixable': [
            {'message': i['message'], 'fix': i.get('replacement') or i.get('fix_value')}
            for i in auto_fixable
        ],
        'manual_required': [i['message'] for i in manual_required],
        'link_counts': link_result.get('counts', {}),
        'image_count': image_result.get('count', 0),
        'schema_types': schema_result.get('schema_types', []),
        '_all_fixes': all_fixes,
    }


def infer_project_path(draft_path: Path) -> Path | None:
    """Walk up from draft to find the project root (contains PROJECT.md or content/)."""
    current = draft_path.parent
    for _ in range(10):  # max 10 levels up
        if (current / 'PROJECT.md').exists():
            return current
        if (current / 'content').is_dir() and current.name != 'content':
            return current
        parent = current.parent
        if parent == current:
            break
        current = parent
    return None


def run_fix(draft_path: Path, write_back: bool = False, project_path: Path | None = None, v21_mode: bool = True) -> dict:
    """Run checks, apply auto-fixes, and optionally write back."""
    if not project_path:
        project_path = infer_project_path(draft_path)

    # First run check
    report = run_check(draft_path, project_path=project_path, v21_mode=v21_mode)
    if 'error' in report:
        return report

    all_fixes = report.pop('_all_fixes', [])

    if not all_fixes:
        report['fixes_applied'] = []
        report['message'] = "No auto-fixable issues found"
        return report

    # Apply fixes
    content = draft_path.read_text(encoding='utf-8')
    new_content, applied = apply_fixes(content, all_fixes)

    report['fixes_applied'] = applied
    report['fixes_count'] = len(applied)

    if write_back and applied:
        draft_path.write_text(new_content, encoding='utf-8')
        report['written'] = True
        report['message'] = f"Applied {len(applied)} fixes and saved to {draft_path}"
    else:
        report['written'] = False
        if applied:
            report['message'] = f"Found {len(applied)} auto-fixes. Use --write to apply them."
        else:
            report['message'] = "No fixes to apply."

    # Re-run check on fixed content to show remaining issues
    if applied:
        # Write temp content to check
        temp_report = run_check(draft_path, project_path=project_path, v21_mode=v21_mode) if write_back else report
        if write_back:
            report['post_fix_readiness'] = temp_report.get('readiness')
            report['post_fix_issues'] = temp_report.get('total_issues', 0)

    return report


def auto_submit_on_publish(draft_path: Path) -> dict:
    """Phase 1 (seo-strategy/v2 §1.3.5 + UC-1): auto-submit URL to Indexing API
    + capture drift baseline when a finalized post is published.

    Requires:
        - draft_path is under content/blog/published/
        - frontmatter contains slug + silo
        - service account JSON exists at ~/.config/acme-seo/service-account.json
        - venv at skills/seo/scripts/venv/ has google-api-python-client installed
    """
    import os
    import subprocess

    actions = {'submitted': False, 'baseline': False, 'errors': []}

    # Verify path is in published/
    if 'content/blog/published/' not in str(draft_path):
        actions['errors'].append(
            f'draft_path not in published/: {draft_path}'
        )
        return actions

    # Extract slug + silo from frontmatter
    content = draft_path.read_text(encoding='utf-8')
    fm = extract_frontmatter(content)
    slug = (fm.get('slug') or '').strip().strip('"\'')
    silo = (fm.get('silo') or '').strip().strip('"\'')

    if not slug or not silo:
        actions['errors'].append(
            f'frontmatter missing slug or silo (slug={slug!r}, silo={silo!r})'
        )
        return actions

    url = f'https://acme.com/blog/{silo}/{slug}'
    actions['url'] = url

    # Resolve venv + scripts
    seo_scripts = Path.home() / 'dev' / 'workspace' / 'skills' / 'seo' / 'scripts'
    venv_python = seo_scripts / 'venv' / 'bin' / 'python'
    indexing_script = seo_scripts / 'indexing_notify.py'
    drift_script = seo_scripts / 'drift_baseline.py'

    if not venv_python.exists():
        actions['errors'].append(
            f'venv not found at {venv_python}; run Phase 1.2.7'
        )
        return actions

    # Submit to Indexing API
    if indexing_script.exists():
        try:
            r = subprocess.run(
                [str(venv_python), str(indexing_script), url, '--type', 'URL_UPDATED'],
                capture_output=True, text=True, timeout=30
            )
            if r.returncode == 0:
                actions['submitted'] = True
                actions['indexing_output'] = r.stdout[-500:] if r.stdout else ''
            else:
                actions['errors'].append(
                    f'indexing_notify.py rc={r.returncode}: {r.stderr[-300:]}'
                )
        except Exception as e:
            actions['errors'].append(f'indexing_notify.py exception: {e}')
    else:
        actions['errors'].append(
            f'indexing_notify.py not yet vendored at {indexing_script}'
        )

    # Capture drift baseline (Phase 2A) — gracefully skip if not yet vendored
    if drift_script.exists():
        try:
            r = subprocess.run(
                [str(venv_python), str(drift_script), url, '--label', 'publish-day'],
                capture_output=True, text=True, timeout=60
            )
            if r.returncode == 0:
                actions['baseline'] = True
                actions['drift_output'] = r.stdout[-500:] if r.stdout else ''
            else:
                actions['errors'].append(
                    f'drift_baseline.py rc={r.returncode}: {r.stderr[-300:]}'
                )
        except Exception as e:
            actions['errors'].append(f'drift_baseline.py exception: {e}')
    # If drift_script doesn't exist yet (Phase 2A not done), silent skip

    return actions


def main():
    parser = argparse.ArgumentParser(
        description='Blog Finalize — Last-mile auto-fix for blog drafts (v2.1 compliant)'
    )
    parser.add_argument('draft_path', type=str, help='Path to the draft file')
    parser.add_argument('--check', action='store_true',
                        help='Check only, no modifications (default)')
    parser.add_argument('--fix', action='store_true',
                        help='Apply auto-fixes')
    parser.add_argument('--write', action='store_true',
                        help='Write fixes back to file (requires --fix)')
    parser.add_argument('--project', type=str, default=None,
                        help='Project root path (auto-detected from draft location if omitted)')
    parser.add_argument('--legacy', action='store_true',
                        help='Disable v2.1 compliance checks (use pre-v2.1 rules)')
    parser.add_argument('--publish', action='store_true',
                        help='After successful fix+write, auto-submit URL to Google Indexing API '
                             '+ capture drift baseline. Requires draft to be in published/ '
                             'directory and have silo + slug in frontmatter.')

    args = parser.parse_args()

    draft_path = Path(args.draft_path).resolve()
    if not draft_path.exists():
        print(f"Error: Draft not found: {draft_path}", file=sys.stderr)
        sys.exit(1)

    project_path = Path(args.project).resolve() if args.project else infer_project_path(draft_path)
    v21_mode = not args.legacy

    if args.fix:
        result = run_fix(draft_path, write_back=args.write, project_path=project_path, v21_mode=v21_mode)
    else:
        result = run_check(draft_path, project_path=project_path, v21_mode=v21_mode)
        result.pop('_all_fixes', None)

    # Add v2.1 mode indicator to output
    result['v21_mode'] = v21_mode

    # Phase 1 (seo-strategy/v2): auto-submit on publish
    # See ~/dev/openclaw/.system/features/seo-strategy/v2/IMPLEMENTATION.md §1.3.5 + UC-1
    if args.publish:
        readiness = result.get('readiness', result.get('post_fix_readiness', ''))
        if readiness in ('READY', 'OK'):
            publish_result = auto_submit_on_publish(draft_path)
            result['publish_actions'] = publish_result
        else:
            result['publish_actions'] = {
                'skipped': True,
                'reason': f'readiness={readiness}; resolve fixes before publishing'
            }

    print(json.dumps(result, indent=2))

    # Exit codes: 0=ready, 1=fix_required, 2=blocked
    readiness = result.get('readiness', result.get('post_fix_readiness', ''))
    if readiness == 'BLOCKED':
        sys.exit(2)
    elif readiness in ('FIX_REQUIRED',):
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
