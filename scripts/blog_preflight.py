#!/usr/bin/env python3
"""
Blog Preflight — Delivery Folder Structure Validation

Validates that a blog delivery folder matches the expected structure
before handoff to the dev team for publishing.

Usage:
    python blog_preflight.py <asset-folder>

Example:
    python blog_preflight.py fake-followers-assets/

Expected structure:
    {slug}-assets/
    ├── {slug}.mdx           <- Article content (exactly 1 file)
    ├── {slug}.mp3           <- Podcast audio (optional)
    └── visuals/             <- Images directory
        ├── 1-descriptive-name.png
        ├── 2-descriptive-name.png
        └── ...

Exit codes:
    0 = PASS (ready for handoff)
    1 = WARN (minor issues, can proceed)
    2 = FAIL (must fix before handoff)
"""

import argparse
import json
import re
import sys
from pathlib import Path


def validate_folder(folder_path: Path) -> dict:
    """Validate delivery folder structure."""
    issues = []
    warnings = []
    info = {}

    if not folder_path.is_dir():
        return {'error': f'Not a directory: {folder_path}', 'verdict': 'FAIL'}

    # 1. Find MDX files
    mdx_files = list(folder_path.glob('*.mdx'))
    info['mdx_count'] = len(mdx_files)

    if len(mdx_files) == 0:
        issues.append('No .mdx file found in folder')
    elif len(mdx_files) > 1:
        issues.append(f'Multiple .mdx files found: {[f.name for f in mdx_files]} — need exactly 1')
    else:
        mdx_file = mdx_files[0]
        info['mdx_file'] = mdx_file.name
        mdx_stem = mdx_file.stem

        # 2. Check slug matches filename
        content = mdx_file.read_text(encoding='utf-8')
        slug_match = re.search(r'^slug:\s*"?([^\s"]+)"?\s*$', content, re.MULTILINE)
        if slug_match:
            slug = slug_match.group(1)
            info['slug'] = slug
            if slug != mdx_stem:
                warnings.append(f'Slug "{slug}" does not match filename "{mdx_stem}.mdx"')
        else:
            issues.append('No slug field found in frontmatter')

        # 3. Check audioUrl is NOT in body
        fm_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
        if fm_match:
            body = content[fm_match.end():]
            audio_leaks = list(re.finditer(r'^audioUrl:.*$', body, re.MULTILINE))
            if audio_leaks:
                issues.append(f'audioUrl leaked into body text ({len(audio_leaks)} occurrence(s))')

        # 4. Check table separator integrity
        if fm_match:
            body = content[fm_match.end():]
            lines = body.split('\n')
            for i, line in enumerate(lines):
                if re.match(r'^\|---', line.strip()) and not re.match(r'^\|[-:\s|]+\|$', line.strip()):
                    issues.append(f'Corrupted table separator at body line {i + 1}: {line.strip()[:60]}')

        # 5. Check frontmatter basics
        fm_text = fm_match.group(1) if fm_match else ''
        required_fields = ['title', 'slug', 'description', 'date', 'author', 'silo',
                           'coverImage', 'coverImageAlt', 'tags', 'lastUpdated']
        for field in required_fields:
            if not re.search(rf'^{field}:', fm_text, re.MULTILINE):
                issues.append(f'Missing required frontmatter field: {field}')

        # 6. Check for banned frontmatter fields
        banned_fields = ['ogImage', 'twitterCard', 'canonicalUrl', 'category',
                         'authorRole', 'authorBio', 'authorImage']
        for field in banned_fields:
            if re.search(rf'^{field}:', fm_text, re.MULTILINE):
                issues.append(f'Banned frontmatter field present: {field}')

        # 7. Check valid author
        valid_authors = ['elioth-fraijo', 'moiz-punjwani', 'acme-team']
        author_match = re.search(r'^author:\s*"?([^\s"]+)"?\s*$', fm_text, re.MULTILINE)
        if author_match:
            author = author_match.group(1)
            info['author'] = author
            if author not in valid_authors:
                warnings.append(f'Author "{author}" not in valid list: {valid_authors}')

        # 8. Check valid silo
        valid_silos = ['creator-analytics', 'ai-workflows', 'network-intelligence', 'industry']
        silo_match = re.search(r'^silo:\s*"?([^\s"]+)"?\s*$', fm_text, re.MULTILINE)
        if silo_match:
            silo = silo_match.group(1)
            info['silo'] = silo
            if silo not in valid_silos:
                issues.append(f'Invalid silo "{silo}" — must be one of: {valid_silos}')

        # 9. Check no H1 in body
        if fm_match:
            body = content[fm_match.end():]
            if re.search(r'^# [^\n]+', body, re.MULTILINE):
                issues.append('H1 heading found in body — title comes from frontmatter')

        # 10. Check CitationCapsule/FAQItem are plain text only
        for comp_name in ['CitationCapsule', 'FAQItem']:
            for m in re.finditer(rf'<{comp_name}[^>]*>(.*?)</{comp_name}>', content, re.DOTALL):
                inner = m.group(1)
                if '**' in inner or '[' in inner or '<' in inner:
                    line_num = content[:m.start()].count('\n') + 1
                    warnings.append(f'{comp_name} contains markdown/HTML at line {line_num} — must be plain text only')

    # 3. Check visuals/ directory
    visuals_dir = folder_path / 'visuals'
    if visuals_dir.is_dir():
        image_files = [f for f in visuals_dir.iterdir()
                       if f.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp', '.gif', '.svg')]
        info['visual_count'] = len(image_files)
        info['visuals'] = [f.name for f in sorted(image_files)]

        if len(image_files) == 0:
            warnings.append('visuals/ directory exists but contains no images')

        # Check naming convention (numbered prefix)
        for img in image_files:
            if not re.match(r'^\d+-', img.name):
                warnings.append(f'Image "{img.name}" missing numbered prefix (e.g., 1-descriptive-name.png)')
    else:
        info['visual_count'] = 0
        warnings.append('No visuals/ directory found — article will have no images')

    # 4. Check audio file
    mp3_files = list(folder_path.glob('*.mp3'))
    info['audio_count'] = len(mp3_files)
    if mp3_files:
        info['audio_file'] = mp3_files[0].name

    # 5. Check for unexpected files
    expected_extensions = {'.mdx', '.mp3', '.md'}
    for f in folder_path.iterdir():
        if f.is_file() and f.suffix.lower() not in expected_extensions:
            warnings.append(f'Unexpected file in root: {f.name}')

    # Determine verdict
    if issues:
        verdict = 'FAIL'
    elif warnings:
        verdict = 'WARN'
    else:
        verdict = 'PASS'

    return {
        'folder': str(folder_path),
        'verdict': verdict,
        'issues': issues,
        'warnings': warnings,
        'info': info,
    }


def run_factcheck_gate(folder_path: Path, mdx_filename: str | None) -> dict | None:
    """Phase 2B.7: invoke blog-factcheck/scripts/fact_checker.py on the MDX.

    Returns the factcheck report dict (or None if skipped/unavailable).
    Promotes structural verdict to FAIL if factcheck FAILs.
    """
    if not mdx_filename:
        return None
    mdx_path = folder_path / mdx_filename
    if not mdx_path.exists():
        return None
    fc_script = (Path(__file__).resolve().parents[1]
                 / 'blog-factcheck' / 'scripts' / 'fact_checker.py')
    if not fc_script.exists():
        return None
    import subprocess
    try:
        proc = subprocess.run(
            [sys.executable, str(fc_script), str(mdx_path)],
            capture_output=True, text=True, timeout=300,
        )
        if proc.stdout:
            return json.loads(proc.stdout)
    except Exception as e:
        return {'verdict': 'WARN', 'error': f'factcheck invocation failed: {e}'}
    return None


def run_cannibalization_gate(folder_path: Path, mdx_filename: str | None) -> dict | None:
    """Phase 2C.6: invoke blog-cannibalization/scripts/cannibalization_detector.py
    in --check mode against the corpus. Universal: detector reads .seo-config.json
    via project_config helper.

    Returns the report dict (or None if skipped). HIGH severity → FAIL.
    """
    if not mdx_filename:
        return None
    mdx_path = folder_path / mdx_filename
    if not mdx_path.exists():
        return None
    cn_script = (Path(__file__).resolve().parents[1]
                 / 'blog-cannibalization' / 'scripts' / 'cannibalization_detector.py')
    if not cn_script.exists():
        return None
    import subprocess
    try:
        proc = subprocess.run(
            [sys.executable, str(cn_script), '--check', str(mdx_path)],
            capture_output=True, text=True, timeout=300,
        )
        if proc.stdout:
            report = json.loads(proc.stdout)
            report['_exit_code'] = proc.returncode
            return report
    except Exception as e:
        return {'verdict': 'WARN', 'error': f'cannibalization invocation failed: {e}'}
    return None


def main():
    parser = argparse.ArgumentParser(
        description='Blog Preflight — Validate delivery folder structure before handoff'
    )
    parser.add_argument('folder', type=str, help='Path to the asset folder')
    parser.add_argument('--format', choices=['json', 'markdown'], default='json',
                        help='Output format (default: json)')
    parser.add_argument('--skip-factcheck', action='store_true',
                        help='Skip the Phase 2B factcheck gate (debug/structural-only runs)')
    parser.add_argument('--skip-cannibalization', action='store_true',
                        help='Skip the Phase 2C cannibalization gate')

    args = parser.parse_args()
    folder_path = Path(args.folder).resolve()

    result = validate_folder(folder_path)

    # Phase 2B.7: factcheck gate runs after structural validation.
    # Promotes verdict to FAIL on factcheck FAIL; surfaces summary in result.
    if not args.skip_factcheck and result.get('verdict') != 'FAIL':
        info = result.get('info', {})
        fc = run_factcheck_gate(folder_path, info.get('mdx_file'))
        if fc:
            result['factcheck'] = {
                'verdict': fc.get('verdict'),
                'summary': fc.get('summary'),
                'hard_fails': fc.get('hard_fails', []),
                'banned_hits': fc.get('banned_hits', []),
            }
            if fc.get('verdict') == 'FAIL':
                result['verdict'] = 'FAIL'
                result.setdefault('issues', []).append(
                    f"factcheck FAIL: {len(fc.get('hard_fails', []))} hard-fail(s), "
                    f"{len(fc.get('banned_hits', []))} banned-language hit(s)"
                )
            elif fc.get('verdict') == 'WARN' and result.get('verdict') == 'PASS':
                result['verdict'] = 'WARN'

    # Phase 2C.6: cannibalization gate runs after factcheck.
    # HIGH severity (cosine ≥0.85 to any other corpus post) → FAIL.
    if not args.skip_cannibalization and result.get('verdict') != 'FAIL':
        info = result.get('info', {})
        cn = run_cannibalization_gate(folder_path, info.get('mdx_file'))
        if cn:
            high = sum(1 for f in cn.get('findings', []) if f.get('severity') == 'HIGH')
            medium = sum(1 for f in cn.get('findings', []) if f.get('severity') == 'MEDIUM')
            result['cannibalization'] = {
                'high': high,
                'medium': medium,
                'thresholds': cn.get('thresholds'),
                'top_findings': cn.get('findings', [])[:5],
            }
            if high > 0:
                result['verdict'] = 'FAIL'
                result.setdefault('issues', []).append(
                    f"cannibalization FAIL: {high} HIGH-severity overlap(s) (cosine ≥ "
                    f"{cn.get('thresholds', {}).get('high', 0.85)})"
                )
            elif medium > 0 and result.get('verdict') == 'PASS':
                result['verdict'] = 'WARN'

    if args.format == 'markdown':
        verdict = result['verdict']
        icon = {'PASS': '✅', 'WARN': '⚠️', 'FAIL': '❌'}.get(verdict, '?')
        print(f'## Blog Preflight: {icon} {verdict}\n')
        print(f'**Folder**: `{result["folder"]}`\n')

        if result.get('issues'):
            print('### Issues (must fix)')
            for issue in result['issues']:
                print(f'- ❌ {issue}')
            print()

        if result.get('warnings'):
            print('### Warnings')
            for warning in result['warnings']:
                print(f'- ⚠️ {warning}')
            print()

        info = result.get('info', {})
        if info:
            print('### Info')
            if info.get('mdx_file'):
                print(f'- MDX: `{info["mdx_file"]}`')
            if info.get('slug'):
                print(f'- Slug: `{info["slug"]}`')
            if info.get('author'):
                print(f'- Author: `{info["author"]}`')
            if info.get('silo'):
                print(f'- Silo: `{info["silo"]}`')
            print(f'- Visuals: {info.get("visual_count", 0)} images')
            if info.get('audio_file'):
                print(f'- Audio: `{info["audio_file"]}`')
    else:
        print(json.dumps(result, indent=2))

    # Exit codes: 0=PASS, 1=WARN, 2=FAIL
    if result['verdict'] == 'FAIL':
        sys.exit(2)
    elif result['verdict'] == 'WARN':
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
