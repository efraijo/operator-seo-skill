#!/usr/bin/env python3
"""
Strategy Progress Tracker

Compares published blog content against SEO strategy plan.
Reports: articles published vs planned, keyword coverage, silo completion,
cannibalization detection, and prioritized next actions.

Usage:
    # Progress report (all articles)
    python strategy_progress.py <project_path>
    
    # Validate a specific draft against strategy
    python strategy_progress.py <project_path> --validate <draft_path>
    
    # Add an off-plan article to opportunistic tracking
    python strategy_progress.py <project_path> --add-opportunistic <draft_path> --reason "user requested"
    
Example:
    python strategy_progress.py ${AGENT_WORKSPACE:-$HOME/.claude/workspace}/projects/acme
    python strategy_progress.py /path/to/project --validate content/blog/drafts/article.mdx
    python strategy_progress.py /path/to/project --add-opportunistic content/blog/drafts/article.mdx

Output:
    - JSON report to stdout (for programmatic use)
    - Markdown report saved to research/seo/strategy-progress-YYYY-MM-DD.md
    
Validation mode checks:
    - H1 matches strategy content_briefs[].h1
    - URL matches strategy content_briefs[].url_slug  
    - Author exists in project's authors.json
    - Date fields present (date, lastUpdated)
    - No placeholder markers ([INTERNAL-LINK:, [IMAGE:, etc.)
    
Opportunistic mode:
    - Adds off-plan articles to strategy-state.json for tracking
    - Checks for keyword cannibalization with existing briefs
    - Reports opportunistic articles separately in progress reports
"""

import argparse

import json
import sys
import re
from pathlib import Path
from datetime import datetime
from difflib import SequenceMatcher
from collections import defaultdict


def find_strategy_file(project_path: Path) -> Path | None:
    """Find the most recent strategy-state*.json file."""
    seo_dir = project_path / "research" / "seo"
    if not seo_dir.exists():
        return None
    
    strategy_files = list(seo_dir.glob("strategy-state*.json"))
    if not strategy_files:
        return None
    
    # Sort by version (v2 > v1) and date
    def sort_key(f):
        name = f.stem
        # Extract version number if present
        v_match = re.search(r'-v(\d+)', name)
        version = int(v_match.group(1)) if v_match else 1
        # Extract date if present
        date_match = re.search(r'(\d{4}-\d{2}-\d{2})', name)
        date_str = date_match.group(1) if date_match else "0000-00-00"
        return (version, date_str)
    
    strategy_files.sort(key=sort_key, reverse=True)
    return strategy_files[0]


def find_blog_directory(project_path: Path) -> Path | None:
    """Find the blog content directory."""
    common_paths = [
        "content/blog",
        "src/content/blog",
        "posts",
        "_posts",
        "blog",
        "articles",
        "src/pages/blog",
    ]
    
    for rel_path in common_paths:
        blog_dir = project_path / rel_path
        if blog_dir.exists() and blog_dir.is_dir():
            return blog_dir
    
    return None


def extract_frontmatter(content: str) -> dict:
    """Extract YAML frontmatter from markdown content."""
    frontmatter = {}
    
    # Match YAML frontmatter between --- delimiters
    match = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return frontmatter
    
    yaml_content = match.group(1)
    
    # Simple YAML parsing (key: value)
    for line in yaml_content.split('\n'):
        if ':' in line:
            key, _, value = line.partition(':')
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and value:
                frontmatter[key] = value
    
    return frontmatter


def extract_h1(content: str) -> str | None:
    """Extract H1 heading from markdown content."""
    # Skip frontmatter
    content_body = re.sub(r'^---\s*\n.*?\n---\s*\n', '', content, flags=re.DOTALL)
    
    # Find first H1
    match = re.search(r'^#\s+(.+)$', content_body, re.MULTILINE)
    if match:
        return match.group(1).strip()
    
    return None


def scan_published_posts(blog_dir: Path) -> list[dict]:
    """Scan all published blog posts and extract metadata."""
    posts = []
    
    for ext in ['*.md', '*.mdx']:
        for file_path in blog_dir.rglob(ext):
            # Skip drafts, README, etc.
            if any(skip in str(file_path).lower() for skip in ['draft', 'readme', 'template']):
                continue
            
            try:
                content = file_path.read_text(encoding='utf-8')
            except Exception:
                continue
            
            frontmatter = extract_frontmatter(content)
            h1 = extract_h1(content)
            
            # Derive URL from file path
            relative_path = file_path.relative_to(blog_dir)
            url_slug = '/' + str(relative_path.with_suffix('')).replace('\\', '/')
            
            post = {
                'file': str(file_path),
                'filename': file_path.name,
                'title': frontmatter.get('title', h1 or file_path.stem),
                'h1': h1,
                'url': frontmatter.get('slug', url_slug),
                'date': frontmatter.get('date', frontmatter.get('publishedAt', '')),
                'lastUpdated': frontmatter.get('lastUpdated', frontmatter.get('dateModified', '')),
                'description': frontmatter.get('description', ''),
            }
            posts.append(post)
    
    return posts


def similarity(a: str, b: str) -> float:
    """Calculate string similarity ratio."""
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def match_published_to_planned(published: list[dict], planned: list[dict]) -> dict:
    """Match published posts to planned content briefs."""
    results = {
        'published': [],
        'in_progress': [],
        'not_started': [],
    }
    
    matched_published = set()
    
    for brief in planned:
        brief_h1 = brief.get('h1', '')
        brief_url = brief.get('url_slug', '')
        brief_keyword = brief.get('target_keyword', '')
        
        best_match = None
        best_score = 0
        
        for i, post in enumerate(published):
            if i in matched_published:
                continue
            
            # URL match (strongest signal)
            if brief_url and post['url']:
                url_sim = similarity(brief_url.rstrip('/'), post['url'].rstrip('/'))
                if url_sim > 0.8:
                    best_match = post
                    best_score = url_sim
                    matched_published.add(i)
                    break
            
            # Title/H1 match
            title_sim = max(
                similarity(brief_h1, post['title']),
                similarity(brief_h1, post['h1'] or '')
            )
            if title_sim > best_score and title_sim > 0.7:
                best_match = post
                best_score = title_sim
        
        if best_match:
            results['published'].append({
                'brief': brief,
                'post': best_match,
                'match_score': best_score,
            })
        else:
            results['not_started'].append(brief)
    
    return results


def detect_cannibalization(published: list[dict]) -> list[dict]:
    """Detect potential keyword cannibalization across published posts."""
    conflicts = []
    
    # Extract keywords from titles
    keywords = defaultdict(list)
    for post in published:
        title_words = re.findall(r'\b\w+\b', (post['title'] or '').lower())
        # Focus on significant words (3+ chars)
        sig_words = [w for w in title_words if len(w) >= 3]
        
        for word in sig_words:
            keywords[word].append(post)
    
    # Find words appearing in multiple posts
    for word, posts in keywords.items():
        if len(posts) > 1 and word not in ['the', 'and', 'for', 'how', 'what', 'why', 'best', 'guide', 'your']:
            # Check if these posts have similar titles
            for i, post1 in enumerate(posts):
                for post2 in posts[i+1:]:
                    if similarity(post1['title'], post2['title']) > 0.5:
                        conflicts.append({
                            'keyword': word,
                            'posts': [post1['filename'], post2['filename']],
                            'titles': [post1['title'], post2['title']],
                        })
    
    # Dedupe conflicts
    seen = set()
    unique_conflicts = []
    for c in conflicts:
        key = tuple(sorted(c['posts']))
        if key not in seen:
            seen.add(key)
            unique_conflicts.append(c)
    
    return unique_conflicts


def calculate_silo_progress(planned: list[dict], matched: dict) -> dict:
    """Calculate progress by content silo."""
    silos = defaultdict(lambda: {'planned': 0, 'published': 0, 'briefs': []})
    
    # Count planned by silo (derive from URL structure)
    for brief in planned:
        url = brief.get('url_slug', '')
        # Extract silo from URL: /blog/[silo]/...
        match = re.search(r'/blog/([^/]+)/', url)
        silo = match.group(1) if match else 'other'
        silos[silo]['planned'] += 1
        silos[silo]['briefs'].append(brief)
    
    # Count published
    for item in matched['published']:
        url = item['brief'].get('url_slug', '')
        match = re.search(r'/blog/([^/]+)/', url)
        silo = match.group(1) if match else 'other'
        silos[silo]['published'] += 1
    
    # Calculate coverage
    result = {}
    for silo, data in silos.items():
        result[silo] = {
            'planned': data['planned'],
            'published': data['published'],
            'coverage': round(data['published'] / data['planned'] * 100, 1) if data['planned'] > 0 else 0,
        }
    
    return result


def generate_next_actions(not_started: list[dict], silos: dict, max_items: int = 10) -> list[dict]:
    """Generate prioritized list of next articles to write."""
    # Score each not-started brief
    scored = []
    for brief in not_started:
        volume = brief.get('volume', 0)
        rank = brief.get('rank', 999)
        
        # Get silo for this brief
        url = brief.get('url_slug', '')
        match = re.search(r'/blog/([^/]+)/', url)
        silo = match.group(1) if match else 'other'
        
        # Prioritize silos with some coverage (complete existing clusters)
        silo_data = silos.get(silo, {'coverage': 0})
        silo_bonus = 100 if 0 < silo_data['coverage'] < 100 else 0
        
        # Combined score: volume + silo bonus - rank penalty
        score = volume + silo_bonus - (rank * 10)
        
        scored.append({
            'brief': brief,
            'silo': silo,
            'score': score,
            'volume': volume,
            'rank': rank,
        })
    
    # Sort by score descending
    scored.sort(key=lambda x: x['score'], reverse=True)
    
    return scored[:max_items]


def generate_report(
    strategy_file: Path,
    published_count: int,
    planned_count: int,
    matched: dict,
    silos: dict,
    conflicts: list,
    next_actions: list,
    project_name: str,
) -> str:
    """Generate markdown progress report."""
    today = datetime.now().strftime('%Y-%m-%d')
    
    report = f"""# Strategy Progress Report

**Project**: {project_name}
**Strategy**: {strategy_file.name}
**Generated**: {today}

---

## Executive Summary

| Metric | Value |
|--------|-------|
| **Articles Planned** | {planned_count} |
| **Articles Published** | {published_count} |
| **Progress** | {round(published_count / planned_count * 100, 1)}% |
| **Remaining** | {planned_count - published_count} |

---

## Silo Coverage

| Silo | Planned | Published | Coverage |
|------|---------|-----------|----------|
"""
    
    for silo, data in sorted(silos.items(), key=lambda x: x[1]['coverage'], reverse=True):
        report += f"| {silo} | {data['planned']} | {data['published']} | {data['coverage']}% |\n"
    
    report += f"""
---

## Cannibalization Check

"""
    if conflicts:
        report += f"**⚠️ {len(conflicts)} potential conflicts found:**\n\n"
        for c in conflicts:
            report += f"- **{c['keyword']}**: `{c['posts'][0]}` ↔ `{c['posts'][1]}`\n"
    else:
        report += "✅ No cannibalization conflicts detected.\n"
    
    report += f"""
---

## Next Actions (Priority Order)

| Priority | Article | Silo | Keyword | Volume |
|----------|---------|------|---------|--------|
"""
    
    for i, item in enumerate(next_actions, 1):
        brief = item['brief']
        report += f"| {i} | {brief.get('h1', 'N/A')[:60]}... | {item['silo']} | {brief.get('target_keyword', 'N/A')} | {item['volume']:,} |\n"
    
    report += f"""
---

## Published Articles

| Article | URL | Match Score |
|---------|-----|-------------|
"""
    
    for item in matched['published']:
        brief = item['brief']
        report += f"| {brief.get('h1', 'N/A')[:50]}... | `{brief.get('url_slug', 'N/A')}` | {round(item['match_score'] * 100)}% |\n"
    
    report += f"""
---

*Generated by strategy_progress.py*
"""
    
    return report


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


def detect_ai_phrases(content: str) -> list[dict]:
    """Detect known AI-generated phrases in content with line numbers."""
    results = []
    lines = content.split('\n')
    
    # Skip frontmatter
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
        # Skip code blocks, SVG, JSON-LD, HTML comments
        stripped = line.strip().lower()
        if stripped.startswith(('```', '<svg', '<script', '<!--', '<rect', '<text', '<line', '<path', '<defs')):
            continue
        
        line_lower = line.lower()
        for phrase in AI_PHRASES:
            if phrase in line_lower:
                # Skip "leverage" in financial context
                if phrase == "leverage" and any(w in line_lower for w in ['financial', 'debt', 'ratio', 'buyout']):
                    continue
                results.append({
                    'phrase': phrase,
                    'line': line_num,
                    'context': line.strip()[:120],
                })
    
    return results


def check_content_quality_signals(content: str) -> dict:
    """Check content quality signals: links, images, word count, burstiness."""
    # Strip frontmatter for body analysis
    body = content
    fm_match = re.match(r'^---\s*\n.*?\n---\s*\n', content, re.DOTALL)
    if fm_match:
        body = content[fm_match.end():]
    
    # Internal links: relative paths like (/path/) or [text](/path/)
    internal_links = re.findall(r'\[.*?\]\(/(.*?)\)', body)
    
    # External links: full URLs
    external_links = re.findall(r'\[.*?\]\(https?://(?!images\.unsplash|pixabay|pexels)(.*?)\)', body)
    
    # Images: markdown images + img tags
    md_images = re.findall(r'!\[.*?\]\(.*?\)', body)
    html_images = re.findall(r'<img\s', body, re.IGNORECASE)
    svg_charts = re.findall(r'<svg\s', body, re.IGNORECASE)
    
    # Word count (strip HTML/SVG/JSON-LD)
    clean_body = re.sub(r'<svg.*?</svg>', '', body, flags=re.DOTALL)
    clean_body = re.sub(r'<script.*?</script>', '', clean_body, flags=re.DOTALL)
    clean_body = re.sub(r'<!--.*?-->', '', clean_body, flags=re.DOTALL)
    clean_body = re.sub(r'<[^>]+>', '', clean_body)
    words = clean_body.split()
    word_count = len(words)
    
    # Burstiness: std_dev(sentence_lengths) / mean(sentence_lengths)
    sentences = re.split(r'[.!?]+\s+', clean_body)
    sentences = [s for s in sentences if len(s.split()) > 3]  # Filter trivial fragments
    burstiness = None
    if len(sentences) >= 5:
        lengths = [len(s.split()) for s in sentences]
        mean_len = sum(lengths) / len(lengths)
        if mean_len > 0:
            variance = sum((l - mean_len) ** 2 for l in lengths) / len(lengths)
            std_dev = variance ** 0.5
            burstiness = round(std_dev / mean_len, 3)
    
    # H2 count
    h2_count = len(re.findall(r'^##\s+', body, re.MULTILINE))
    
    # CitationCapsule count
    capsule_count = len(re.findall(r'<CitationCapsule>', body))
    
    # TL;DR present
    has_tldr = bool(re.search(r'TL;DR|TLDR|tl;dr', body))
    
    # Schema types
    schema_types = re.findall(r'"@type":\s*"(\w+)"', body)
    
    return {
        'internal_links': len(internal_links),
        'external_links': len(external_links),
        'images': len(md_images) + len(html_images),
        'svg_charts': len(svg_charts),
        'word_count': word_count,
        'burstiness': burstiness,
        'h2_count': h2_count,
        'citation_capsules': capsule_count,
        'has_tldr': has_tldr,
        'schema_types': list(set(schema_types)),
    }


def find_authors_file(project_path: Path) -> Path | None:
    """Find the authors.json file in the project."""
    common_paths = [
        "content/blog/authors.json",
        "src/content/blog/authors.json",
        "data/authors.json",
        "config/authors.json",
    ]
    
    for rel_path in common_paths:
        authors_file = project_path / rel_path
        if authors_file.exists():
            return authors_file
    
    return None


def load_authors(project_path: Path) -> list[str]:
    """Load valid author names from authors.json."""
    authors_file = find_authors_file(project_path)
    if not authors_file:
        return []
    
    try:
        with open(authors_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Handle both list and dict formats
        if isinstance(data, list):
            return [a.get('name', '') for a in data if isinstance(a, dict)]
        elif isinstance(data, dict):
            return list(data.keys())
        return []
    except Exception:
        return []


def validate_draft(draft_path: Path, project_path: Path, planned: list[dict]) -> dict:
    """Validate a draft against strategy and quality requirements."""
    issues = []
    warnings = []
    passed = []
    
    # Read draft content
    try:
        content = draft_path.read_text(encoding='utf-8')
    except Exception as e:
        return {'error': f"Cannot read draft: {e}", 'issues': [], 'warnings': [], 'passed': []}
    
    # Extract frontmatter and H1
    frontmatter = extract_frontmatter(content)
    h1 = extract_h1(content)
    draft_title = frontmatter.get('title', h1 or '')
    draft_slug = frontmatter.get('slug', '')
    draft_author = frontmatter.get('author', '')
    
    # === Check 1: H1 matches strategy ===
    best_match_brief = None
    best_match_score = 0
    
    for brief in planned:
        brief_h1 = brief.get('h1', '')
        brief_url = brief.get('url_slug', '')
        
        # Try URL match first
        if draft_slug and brief_url:
            if draft_slug in brief_url or brief_url.endswith(f"/{draft_slug}/"):
                best_match_brief = brief
                best_match_score = 1.0
                break
        
        # Try title match
        title_sim = similarity(draft_title, brief_h1)
        if title_sim > best_match_score:
            best_match_score = title_sim
            best_match_brief = brief
    
    if best_match_brief and best_match_score > 0.7:
        strategy_h1 = best_match_brief.get('h1', '')
        strategy_url = best_match_brief.get('url_slug', '')
        
        # Check H1 alignment
        h1_sim = similarity(draft_title, strategy_h1)
        if h1_sim >= 0.9:
            passed.append(f"H1 matches strategy ({round(h1_sim * 100)}% match)")
        elif h1_sim >= 0.7:
            warnings.append(f"H1 partially matches strategy ({round(h1_sim * 100)}%): expected '{strategy_h1}'")
        else:
            issues.append(f"H1 mismatch: expected '{strategy_h1}', got '{draft_title}'")
        
        # Check URL alignment
        if draft_slug:
            url_sim = similarity(f"/{draft_slug}/", strategy_url)
            if url_sim >= 0.8:
                passed.append(f"URL matches strategy")
            else:
                warnings.append(f"URL may not match strategy: expected '{strategy_url}', got slug '{draft_slug}'")
    else:
        warnings.append(f"Draft not found in strategy content_briefs (best match: {round(best_match_score * 100)}%)")
    
    # === Check 2: Author validation ===
    valid_authors = load_authors(project_path)
    if not draft_author:
        issues.append("Missing author field in frontmatter")
    elif valid_authors:
        author_valid = any(similarity(draft_author, va) > 0.8 for va in valid_authors)
        if author_valid:
            passed.append(f"Author '{draft_author}' found in authors.json")
        else:
            issues.append(f"Author '{draft_author}' not in authors.json. Valid: {valid_authors}")
    else:
        warnings.append(f"No authors.json found to validate '{draft_author}'")
    
    # === Check 3: Date fields ===
    has_date = any(frontmatter.get(f) for f in ['date', 'publishedAt', 'datePublished'])
    has_updated = any(frontmatter.get(f) for f in ['lastUpdated', 'dateModified', 'updatedAt'])
    
    if has_date:
        passed.append("Date field present")
    else:
        issues.append("Missing date field (date, publishedAt, or datePublished)")
    
    if has_updated:
        passed.append("lastUpdated field present")
    else:
        issues.append("Missing lastUpdated field (required — reviewer caps score at 89)")
    
    # === Check 4: Placeholder markers ===
    placeholder_patterns = [
        (r'\[INTERNAL-LINK:', 'Internal link placeholder'),
        (r'\[IMAGE:', 'Image placeholder'),
        (r'\[CHART:', 'Chart placeholder'),
        (r'\[TODO:', 'TODO marker'),
        (r'TODO:image', 'TODO:image marker'),
        (r'placeholder\.com', 'placeholder.com URL'),
        (r'example\.com/image', 'example.com image URL'),
    ]
    
    placeholders_found = []
    for pattern, name in placeholder_patterns:
        matches = re.findall(pattern, content, re.IGNORECASE)
        if matches:
            placeholders_found.append(f"{name} ({len(matches)}x)")
    
    if placeholders_found:
        issues.append(f"Placeholder markers found: {', '.join(placeholders_found)}")
    else:
        passed.append("No placeholder markers detected")
    
    # === Check 5: Required frontmatter fields ===
    required_fields = ['title', 'description', 'slug']
    missing_fields = [f for f in required_fields if not frontmatter.get(f)]
    
    if missing_fields:
        issues.append(f"Missing required frontmatter: {', '.join(missing_fields)}")
    else:
        passed.append("All required frontmatter fields present")
    
    # === Check 6: AI phrase detection ===
    ai_phrases = detect_ai_phrases(content)
    if ai_phrases:
        phrase_summary = [f"'{p['phrase']}' (line {p['line']})" for p in ai_phrases[:5]]
        if len(ai_phrases) > 3:
            issues.append(f"AI phrases detected ({len(ai_phrases)}): {', '.join(phrase_summary)}")
        else:
            warnings.append(f"AI phrases detected ({len(ai_phrases)}): {', '.join(phrase_summary)}")
    else:
        passed.append("No AI-flagged phrases detected")
    
    # === Check 7: Content quality signals ===
    quality_signals = check_content_quality_signals(content)
    
    # Internal links
    if quality_signals['internal_links'] >= 3:
        passed.append(f"Internal links: {quality_signals['internal_links']} (target: 3-10)")
    elif quality_signals['internal_links'] > 0:
        warnings.append(f"Low internal link count: {quality_signals['internal_links']} (target: 3-10)")
    else:
        issues.append("No internal links found (target: 3-10)")
    
    # External citations
    if quality_signals['external_links'] >= 3:
        passed.append(f"External citations: {quality_signals['external_links']}")
    elif quality_signals['external_links'] > 0:
        warnings.append(f"Low external citation count: {quality_signals['external_links']} (target: 3+)")
    else:
        issues.append("No external citations found")
    
    # Image count
    if quality_signals['images'] >= 2:
        passed.append(f"Images: {quality_signals['images']}")
    elif quality_signals['images'] > 0:
        warnings.append(f"Low image count: {quality_signals['images']} (target: 2+)")
    else:
        issues.append("No images found")
    
    # Word count
    if quality_signals['word_count'] >= 800:
        passed.append(f"Word count: {quality_signals['word_count']}")
    else:
        warnings.append(f"Short article: {quality_signals['word_count']} words (target: 800+)")
    
    # Burstiness (sentence length variance)
    if quality_signals['burstiness'] is not None:
        if quality_signals['burstiness'] > 0.5:
            passed.append(f"Burstiness: {quality_signals['burstiness']:.2f} (natural)")
        elif quality_signals['burstiness'] > 0.3:
            warnings.append(f"Burstiness: {quality_signals['burstiness']:.2f} (borderline — may read as AI)")
        else:
            issues.append(f"Burstiness: {quality_signals['burstiness']:.2f} (likely AI — needs sentence variance)")
    
    # JSON-LD schema
    schema_types = quality_signals.get('schema_types', [])
    if not schema_types:
        issues.append("No JSON-LD schema markup found (need: BlogPosting + FAQPage)")
    elif 'BlogPosting' not in schema_types:
        issues.append(f"Missing BlogPosting schema (found: {', '.join(schema_types)})")
    else:
        passed.append(f"Schema types: {', '.join(schema_types)}")
    
    # === Summary ===
    status = 'PASS' if not issues else ('WARN' if len(issues) <= 2 else 'FAIL')
    
    return {
        'draft': str(draft_path),
        'status': status,
        'matched_brief': best_match_brief,
        'match_score': round(best_match_score * 100, 1),
        'issues': issues,
        'warnings': warnings,
        'passed': passed,
        'issue_count': len(issues),
        'warning_count': len(warnings),
        'passed_count': len(passed),
        'ai_phrases': ai_phrases,
        'quality_signals': quality_signals,
    }


def run_validation(project_path: Path, draft_path: Path):
    """Run validation mode on a specific draft."""
    # Find strategy file
    strategy_file = find_strategy_file(project_path)
    if not strategy_file:
        print(json.dumps({'error': "No strategy-state*.json found in research/seo/"}, indent=2))
        sys.exit(1)
    
    # Load strategy
    with open(strategy_file, 'r', encoding='utf-8') as f:
        strategy = json.load(f)
    
    # Extract planned content briefs
    planned = strategy.get('phases', {}).get('plan', {}).get('content_briefs', [])
    
    # Validate draft
    result = validate_draft(draft_path, project_path, planned)
    result['strategy_file'] = str(strategy_file)
    
    print(json.dumps(result, indent=2))
    
    # Exit with non-zero if issues found
    if result.get('status') == 'FAIL':
        sys.exit(1)


def add_opportunistic_article(
    strategy_file: Path, 
    draft_path: Path, 
    reason: str,
    planned: list[dict]
) -> dict:
    """Add an off-plan article to opportunistic tracking in strategy-state.json."""
    # Read draft to extract metadata
    content = draft_path.read_text(encoding='utf-8')
    frontmatter = extract_frontmatter(content)
    h1 = extract_h1(content)
    
    title = frontmatter.get('title', h1 or draft_path.stem)
    slug = frontmatter.get('slug', draft_path.stem)
    silo = frontmatter.get('silo', 'uncategorized')
    
    # Check for cannibalization with planned articles
    cannibalization_warnings = []
    for brief in planned:
        brief_h1 = brief.get('h1', '')
        brief_keyword = brief.get('target_keyword', '')
        
        title_sim = similarity(title, brief_h1)
        if title_sim > 0.6:
            cannibalization_warnings.append({
                'type': 'title_overlap',
                'similarity': round(title_sim * 100, 1),
                'planned_h1': brief_h1,
                'planned_keyword': brief_keyword,
            })
    
    # Create the opportunistic entry
    entry = {
        'title': title,
        'slug': slug,
        'silo': silo,
        'reason': reason,
        'added_at': datetime.now().isoformat(),
        'draft_path': str(draft_path),
        'cannibalization_warnings': cannibalization_warnings,
    }
    
    # Load and update strategy file
    with open(strategy_file, 'r', encoding='utf-8') as f:
        strategy = json.load(f)
    
    # Initialize opportunistic_articles if not present
    if 'opportunistic_articles' not in strategy:
        strategy['opportunistic_articles'] = []
    
    # Check if already tracked
    existing_slugs = [a.get('slug') for a in strategy['opportunistic_articles']]
    if slug in existing_slugs:
        return {
            'status': 'already_tracked',
            'entry': entry,
            'message': f"Article '{title}' already in opportunistic tracking",
        }
    
    # Add entry
    strategy['opportunistic_articles'].append(entry)
    
    # Write back to strategy file
    with open(strategy_file, 'w', encoding='utf-8') as f:
        json.dump(strategy, f, indent=2, ensure_ascii=False)
    
    return {
        'status': 'added',
        'entry': entry,
        'cannibalization_warnings': cannibalization_warnings,
        'message': f"Added '{title}' to opportunistic tracking ({len(strategy['opportunistic_articles'])} total)",
    }


def run_add_opportunistic(project_path: Path, draft_path: Path, reason: str):
    """Run the add-opportunistic command."""
    # Find strategy file
    strategy_file = find_strategy_file(project_path)
    if not strategy_file:
        print(json.dumps({'error': "No strategy-state*.json found in research/seo/"}, indent=2))
        sys.exit(1)
    
    # Load strategy to get planned briefs
    with open(strategy_file, 'r', encoding='utf-8') as f:
        strategy = json.load(f)
    
    planned = strategy.get('phases', {}).get('plan', {}).get('content_briefs', [])
    
    # Add the article
    result = add_opportunistic_article(strategy_file, draft_path, reason, planned)
    result['strategy_file'] = str(strategy_file)
    
    print(json.dumps(result, indent=2))
    
    # Warn if cannibalization detected
    if result.get('cannibalization_warnings'):
        sys.exit(2)  # Exit code 2 = warnings


def main():
    parser = argparse.ArgumentParser(
        description='Strategy Progress Tracker - Compare published content against SEO strategy'
    )
    parser.add_argument('project_path', type=str, help='Path to the project directory')
    parser.add_argument('--validate', type=str, help='Validate a specific draft against strategy')
    parser.add_argument('--add-opportunistic', type=str, dest='add_opportunistic', 
                        help='Add an off-plan article to opportunistic tracking')
    parser.add_argument('--reason', type=str, default='user_requested',
                        help='Reason for opportunistic article (default: user_requested)')
    
    args = parser.parse_args()
    
    project_path = Path(args.project_path).resolve()
    
    if not project_path.exists():
        print(f"Error: Project path not found: {project_path}", file=sys.stderr)
        sys.exit(1)
    
    # Add opportunistic mode
    if args.add_opportunistic:
        draft_path = Path(args.add_opportunistic)
        if not draft_path.is_absolute():
            draft_path = project_path / draft_path
        draft_path = draft_path.resolve()
        
        if not draft_path.exists():
            print(f"Error: Draft not found: {draft_path}", file=sys.stderr)
            sys.exit(1)
        
        run_add_opportunistic(project_path, draft_path, args.reason)
        return
    
    # Validation mode
    if args.validate:
        draft_path = Path(args.validate)
        if not draft_path.is_absolute():
            draft_path = project_path / draft_path
        draft_path = draft_path.resolve()
        
        if not draft_path.exists():
            print(f"Error: Draft not found: {draft_path}", file=sys.stderr)
            sys.exit(1)
        
        run_validation(project_path, draft_path)
        return
    
    # Progress mode (original functionality)
    run_progress_report(project_path)


def run_progress_report(project_path: Path):
    """Run the original progress report functionality."""
    # Find strategy file
    strategy_file = find_strategy_file(project_path)
    if not strategy_file:
        print("Error: No strategy-state*.json found in research/seo/", file=sys.stderr)
        sys.exit(1)
    
    # Load strategy
    with open(strategy_file, 'r', encoding='utf-8') as f:
        strategy = json.load(f)
    
    # Extract planned content briefs
    planned = strategy.get('phases', {}).get('plan', {}).get('content_briefs', [])
    if not planned:
        print("Error: No content_briefs found in strategy file", file=sys.stderr)
        sys.exit(1)
    
    # Find blog directory
    blog_dir = find_blog_directory(project_path)
    published = []
    if blog_dir:
        published = scan_published_posts(blog_dir)
    
    # Match published to planned
    matched = match_published_to_planned(published, planned)
    
    # Calculate metrics
    silos = calculate_silo_progress(planned, matched)
    conflicts = detect_cannibalization(published)
    next_actions = generate_next_actions(matched['not_started'], silos)
    
    # Generate report
    project_name = strategy.get('project', project_path.name)
    report = generate_report(
        strategy_file=strategy_file,
        published_count=len(matched['published']),
        planned_count=len(planned),
        matched=matched,
        silos=silos,
        conflicts=conflicts,
        next_actions=next_actions,
        project_name=project_name,
    )
    
    # Save report
    today = datetime.now().strftime('%Y-%m-%d')
    report_path = project_path / "research" / "seo" / f"strategy-progress-{today}.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report, encoding='utf-8')
    
    # Get opportunistic articles
    opportunistic = strategy.get('opportunistic_articles', [])
    
    # Output JSON summary to stdout
    summary = {
        'strategy_file': str(strategy_file),
        'project': project_name,
        'planned': len(planned),
        'published': len(matched['published']),
        'in_progress': len(matched['in_progress']),
        'not_started': len(matched['not_started']),
        'progress_percent': round(len(matched['published']) / len(planned) * 100, 1),
        'opportunistic': len(opportunistic),
        'opportunistic_articles': [
            {
                'title': a.get('title'),
                'silo': a.get('silo'),
                'reason': a.get('reason'),
            }
            for a in opportunistic
        ],
        'total_articles': len(matched['published']) + len(opportunistic),
        'silos': silos,
        'conflicts': len(conflicts),
        'report_path': str(report_path),
        'next_actions': [
            {
                'h1': item['brief'].get('h1'),
                'keyword': item['brief'].get('target_keyword'),
                'volume': item['volume'],
                'silo': item['silo'],
            }
            for item in next_actions[:5]
        ],
    }
    
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
