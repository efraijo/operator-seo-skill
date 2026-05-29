#!/usr/bin/env python3
"""
Blog Pipeline Runner — Single-command gate chain for blog drafts.

Runs all deterministic gate checks in sequence:
  Step 3b: blog_finalize.py --check  (v2.1 compliance + auto-fix detection)
  Step 3c: blog_validate.py          (structural template linting)
  Step 3d: blog_source_verify.py     (source cross-reference)
  Step 3e: seo_check.py              (SEO strategy: title/desc/links/slug)
  Step 3f: ai_detect.py              (AI writing detection)

Produces a combined report showing per-gate verdicts and an overall pass/fail.
Agents MUST run this script after writing a draft and BEFORE sending to critic.

Usage:
    python blog_pipeline.py <draft_path> --packets <packet1> [<packet2> ...]
    python blog_pipeline.py <draft_path> --packets <packet1> --format markdown
    python blog_pipeline.py <draft_path> --packets <packet1> --save report.md

Exit codes:
    0 = ALL GATES PASS — ready for critic
    1 = WARNINGS — proceed with caution, review flagged items
    2 = BLOCKED — critical failures, must fix before critic

Example:
    python blog_pipeline.py \\
      projects/acme/content/blog/drafts/three-circles-method-v4-master.mdx \\
      --packets projects/acme/content/blog/research/research-packet-three-circles-0304.md
"""

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path


# =============================================================================
# Constants
# =============================================================================

SCRIPTS_DIR = Path(__file__).parent
CONFIGS_DIR = SCRIPTS_DIR.parent / 'configs'


def detect_project_config(draft_path: str) -> str:
    """Auto-detect which configs/<project>.json applies to the draft path.

    Looks for a `projects/<name>/` segment and matches it to configs/<name>.json.
    Falls back to acme.json if no match.
    """
    parts = Path(draft_path).resolve().parts
    if 'projects' in parts:
        idx = parts.index('projects')
        if idx + 1 < len(parts):
            candidate = CONFIGS_DIR / f'{parts[idx + 1]}.json'
            if candidate.exists():
                return str(candidate)
    return str(CONFIGS_DIR / 'acme.json')


GATES = [
    {
        'id': '3a',
        'name': 'Delivery Preflight',
        'script': 'blog_preflight.py',
        'description': 'Folder structure, slug/filename match, audioUrl leaks, table integrity',
        'needs_packets': False,
        'args_template': '{draft}',
        'optional': True,  # Only runs when --preflight flag is passed with a folder path
    },
    {
        'id': '3b',
        'name': 'Finalize Check',
        'script': 'blog_finalize.py',
        'description': 'v2.1 compliance, banned fields, AI phrases, URL fixes',
        'needs_packets': False,
        'args_template': '{draft} --check',
    },
    {
        'id': '3c',
        'name': 'Structural Validation',
        'script': 'blog_validate.py',
        'description': 'Template linting: frontmatter, headings, components, tables',
        'needs_packets': False,
        'args_template': '{draft} --format json',
    },
    {
        'id': '3d',
        'name': 'Source Verification',
        'script': 'blog_source_verify.py',
        'description': 'Cross-reference claims against research packet(s)',
        'needs_packets': True,
        'args_template': '{draft} {packets} --format json',
    },
    {
        'id': '3e',
        'name': 'SEO Strategy Check',
        'script': 'seo_check.py',
        'description': 'Title, meta description, link audit, slug hygiene (project-configured)',
        'needs_packets': False,
        'args_template': '{draft} --config {config} --format json',
    },
    {
        'id': '3f',
        'name': 'AI Writing Detection',
        'script': 'ai_detect.py',
        'description': 'Burstiness, TTR, similarity, syllable variance, readability',
        'needs_packets': False,
        'args_template': '{draft} --format json',
    },
]

VERDICT_LABELS = {0: 'PASS', 1: 'WARN', 2: 'FAIL'}
VERDICT_EMOJI = {0: '✅', 1: '⚠️', 2: '❌'}


# =============================================================================
# Gate Runner
# =============================================================================

def run_gate(gate: dict, draft_path: str, packet_paths: list[str], config_path: str = '') -> dict:
    """Run a single gate script and capture results."""
    script_path = SCRIPTS_DIR / gate['script']

    if not script_path.exists():
        return {
            'gate_id': gate['id'],
            'gate_name': gate['name'],
            'exit_code': 2,
            'verdict': 'FAIL',
            'error': f"Script not found: {script_path}",
            'output': '',
            'duration_ms': 0,
        }

    # Build command
    cmd = [sys.executable, str(script_path)]

    args_str = gate['args_template']
    if '{draft}' in args_str:
        args_str = args_str.replace('{draft}', draft_path)
    if '{packets}' in args_str:
        args_str = args_str.replace('{packets}', ' '.join(packet_paths))
    if '{config}' in args_str:
        args_str = args_str.replace('{config}', config_path)

    # Split args carefully (respecting the pre-built string)
    extra_args = args_str.split()
    cmd.extend(extra_args)

    start = time.monotonic()
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120,
        )
        duration_ms = int((time.monotonic() - start) * 1000)

        exit_code = min(result.returncode, 2)  # cap at 2

        # Try to parse JSON output for structured data
        parsed_json = None
        output_text = result.stdout.strip()
        if output_text:
            try:
                parsed_json = json.loads(output_text)
            except json.JSONDecodeError:
                pass

        return {
            'gate_id': gate['id'],
            'gate_name': gate['name'],
            'exit_code': exit_code,
            'verdict': VERDICT_LABELS.get(exit_code, 'UNKNOWN'),
            'output': output_text,
            'parsed': parsed_json,
            'stderr': result.stderr.strip() if result.stderr else '',
            'duration_ms': duration_ms,
            'error': None,
        }

    except subprocess.TimeoutExpired:
        duration_ms = int((time.monotonic() - start) * 1000)
        return {
            'gate_id': gate['id'],
            'gate_name': gate['name'],
            'exit_code': 2,
            'verdict': 'FAIL',
            'error': f"Timeout after {duration_ms}ms",
            'output': '',
            'duration_ms': duration_ms,
        }
    except Exception as e:
        return {
            'gate_id': gate['id'],
            'gate_name': gate['name'],
            'exit_code': 2,
            'verdict': 'FAIL',
            'error': str(e),
            'output': '',
            'duration_ms': 0,
        }


# =============================================================================
# Report Formatters
# =============================================================================

def extract_summary(gate_result: dict) -> dict:
    """Extract a human-readable summary from gate output."""
    parsed = gate_result.get('parsed')
    gate_id = gate_result['gate_id']
    summary = {}

    if gate_id == '3b' and parsed:
        summary['total_issues'] = parsed.get('total_issues', 0)
        summary['critical'] = parsed.get('by_severity', {}).get('critical', 0)
        summary['high'] = parsed.get('by_severity', {}).get('high', 0)
        summary['auto_fixable'] = parsed.get('auto_fixable_count', 0)
        summary['readiness'] = parsed.get('readiness', 'UNKNOWN')
    elif gate_id == '3c' and parsed:
        summary['total_issues'] = parsed.get('total_issues', 0)
        summary['critical'] = parsed.get('by_severity', {}).get('critical', 0)
        summary['high'] = parsed.get('by_severity', {}).get('high', 0)
        stats = parsed.get('stats', {})
        summary['word_count'] = stats.get('word_count', 0)
        summary['h2_count'] = stats.get('h2_count', 0)
        summary['citation_capsules'] = stats.get('citation_capsule_count', 0)
        summary['faq_items'] = stats.get('faq_item_count', 0)
        summary['tables'] = stats.get('table_count', 0)
        summary['h2_question_ratio'] = f"{stats.get('h2_question_ratio', 0):.0f}%"
    elif gate_id == '3d' and parsed:
        summary['total_findings'] = parsed.get('total_findings', 0)
        summary['critical'] = parsed.get('by_severity', {}).get('critical', 0)
        summary['high'] = parsed.get('by_severity', {}).get('high', 0)
    elif gate_id == '3e' and parsed:
        summary['verdict'] = parsed.get('verdict', 'UNKNOWN')
        summary['score_pct'] = f"{parsed.get('pct', 0)}%"
        summary['checks_passed'] = f"{parsed.get('total_passed', 0)}/{parsed.get('total_checks', 0)}"
        summary['issues'] = len(parsed.get('issues', []))
        stats = parsed.get('stats', {})
        if stats:
            if 'title_length' in stats:
                summary['title_length'] = stats['title_length']
            if 'description_length' in stats:
                summary['description_length'] = stats['description_length']
            if 'internal_link_count' in stats:
                summary['internal_links'] = stats['internal_link_count']
            if 'external_link_count' in stats:
                summary['external_links'] = stats['external_link_count']
    elif gate_id == '3f' and parsed:
        summary['metrics_passing'] = parsed.get('total_pass', 0)
        summary['metrics_total'] = parsed.get('total_active', 5)
        summary['risk_level'] = parsed.get('risk', 'UNKNOWN')
        # Show per-metric verdicts
        metrics = parsed.get('metrics', {})
        for name, data in metrics.items():
            if isinstance(data, dict):
                score = data.get('score', 0)
                passed = data.get('pass', False)
                threshold = data.get('threshold', 0)
                icon = '✅' if passed else '❌'
                summary[f'  {icon} {name}'] = f"{score:.3f} (threshold: {threshold})"

    return summary


def format_text_report(draft_path: str, packet_paths: list[str],
                       results: list[dict], overall_code: int) -> str:
    """Generate a human-readable text report."""
    lines = []
    lines.append('=' * 70)
    lines.append('BLOG PIPELINE GATE REPORT')
    lines.append('=' * 70)
    lines.append(f'Draft:   {draft_path}')
    if packet_paths:
        for i, p in enumerate(packet_paths):
            label = 'Packet:' if i == 0 else '        '
            lines.append(f'{label}  {p}')
    lines.append(f'Overall: {VERDICT_EMOJI[overall_code]} {VERDICT_LABELS[overall_code]}')
    lines.append('')

    total_ms = sum(r.get('duration_ms', 0) for r in results)
    lines.append(f'Total duration: {total_ms}ms')
    lines.append('-' * 70)

    for r in results:
        emoji = VERDICT_EMOJI.get(r['exit_code'], '❓')
        lines.append('')
        lines.append(f"Step {r['gate_id']}: {r['gate_name']} — {emoji} {r['verdict']} ({r.get('duration_ms', 0)}ms)")

        if r.get('error'):
            lines.append(f"  ERROR: {r['error']}")
            continue

        summary = extract_summary(r)
        if summary:
            for k, v in summary.items():
                lines.append(f"  {k}: {v}")

        # Show key issues from output (first 10 lines max)
        output = r.get('output', '')
        if output and not r.get('parsed'):
            # Non-JSON output — show truncated
            out_lines = output.split('\n')
            for ol in out_lines[:15]:
                lines.append(f"  | {ol}")
            if len(out_lines) > 15:
                lines.append(f"  | ... ({len(out_lines) - 15} more lines)")

    lines.append('')
    lines.append('-' * 70)

    # Action summary
    if overall_code == 0:
        lines.append('ACTION: All gates passed. Draft is ready for critic review.')
    elif overall_code == 1:
        lines.append('ACTION: Warnings detected. Review flagged items, then proceed to critic.')
        lines.append('        Critic should receive this report as context.')
    else:
        lines.append('ACTION: BLOCKED. Fix critical issues before sending to critic.')
        lines.append('        Do NOT proceed until this script exits 0 or 1.')

    # List failing gates
    failing = [r for r in results if r['exit_code'] == 2]
    warning = [r for r in results if r['exit_code'] == 1]
    if failing:
        lines.append('')
        lines.append('BLOCKING GATES:')
        for r in failing:
            lines.append(f"  ❌ Step {r['gate_id']}: {r['gate_name']}")
    if warning:
        lines.append('')
        lines.append('WARNING GATES:')
        for r in warning:
            lines.append(f"  ⚠️  Step {r['gate_id']}: {r['gate_name']}")

    lines.append('')
    lines.append('=' * 70)
    return '\n'.join(lines)


def format_markdown_report(draft_path: str, packet_paths: list[str],
                           results: list[dict], overall_code: int) -> str:
    """Generate a markdown report suitable for saving as a file."""
    lines = []
    lines.append('## Blog Pipeline Gate Report')
    lines.append(f'> Draft: `{draft_path}`')
    if packet_paths:
        lines.append(f'> Packets: {", ".join(f"`{p}`" for p in packet_paths)}')
    lines.append(f'> Overall: **{VERDICT_EMOJI[overall_code]} {VERDICT_LABELS[overall_code]}**')
    lines.append('')

    # Summary table
    lines.append('| Step | Gate | Verdict | Issues | Duration |')
    lines.append('|------|------|---------|--------|----------|')
    for r in results:
        emoji = VERDICT_EMOJI.get(r['exit_code'], '❓')
        summary = extract_summary(r)
        issue_count = summary.get('total_issues', summary.get('total_findings', '—'))
        if r['gate_id'] == '3f':
            passing = summary.get('metrics_passing', '?')
            total = summary.get('metrics_total', 5)
            issue_count = f"{passing}/{total} pass"
        lines.append(f"| {r['gate_id']} | {r['gate_name']} | {emoji} {r['verdict']} | {issue_count} | {r.get('duration_ms', 0)}ms |")
    lines.append('')

    # Per-gate details
    for r in results:
        emoji = VERDICT_EMOJI.get(r['exit_code'], '❓')
        lines.append(f"### Step {r['gate_id']}: {r['gate_name']} — {emoji} {r['verdict']}")
        lines.append('')

        if r.get('error'):
            lines.append(f"**ERROR:** {r['error']}")
            lines.append('')
            continue

        summary = extract_summary(r)
        if summary:
            for k, v in summary.items():
                lines.append(f"- **{k}**: {v}")
            lines.append('')

        # For non-JSON output, include it directly
        output = r.get('output', '')
        if output and not r.get('parsed'):
            out_lines = output.split('\n')
            for ol in out_lines[:20]:
                lines.append(f"  {ol}")
            if len(out_lines) > 20:
                lines.append(f"  *... {len(out_lines) - 20} more lines*")
            lines.append('')

        # For JSON output with issues, list them
        parsed = r.get('parsed')
        if parsed and r['gate_id'] in ('3b', '3c'):
            issues = parsed.get('issues', {})
            # Handle both dict-keyed (blog_finalize) and flat-list (blog_validate) formats
            if isinstance(issues, dict):
                for sev in ('critical', 'high'):
                    items = issues.get(sev, [])
                    for item in items[:10]:
                        icon = '🔴' if sev == 'critical' else '🟠'
                        msg = item if isinstance(item, str) else item.get('message', item.get('issue', str(item)))
                        lines.append(f"- {icon} {msg}")
            elif isinstance(issues, list):
                for item in issues[:10]:
                    sev = item.get('severity', 'medium') if isinstance(item, dict) else 'medium'
                    icon = '🔴' if sev == 'critical' else '🟠' if sev == 'high' else '�'
                    msg = item.get('message', str(item)) if isinstance(item, dict) else str(item)
                    lines.append(f"- {icon} {msg}")
            lines.append('')

        if parsed and r['gate_id'] == '3d':
            findings = parsed.get('findings', [])
            for f in findings[:10]:
                sev = f.get('severity', 'high')
                sev_icon = '🔴' if sev in ('CRITICAL', 'critical') else '🟠'
                msg = f.get('message', f.get('issue', ''))
                check = f.get('check', '')
                line_num = f.get('line', '?')
                fix = f.get('fix', '')
                lines.append(f"- {sev_icon} **{check}** (L{line_num}): {msg}")
                if fix:
                    lines.append(f"  - *Fix:* {fix}")
            lines.append('')

    # Action block
    lines.append('---')
    if overall_code == 0:
        lines.append('**ACTION:** All gates passed. Draft is ready for critic review.')
    elif overall_code == 1:
        lines.append('**ACTION:** Warnings detected. Review flagged items, then proceed to critic with this report as context.')
    else:
        lines.append('**ACTION:** ❌ BLOCKED. Fix critical issues before sending to critic.')
    lines.append('')
    lines.append('---')
    lines.append('*Generated by blog_pipeline.py — deterministic gate chain*')

    return '\n'.join(lines)


def format_json_report(draft_path: str, packet_paths: list[str],
                       results: list[dict], overall_code: int) -> str:
    """Generate a JSON report."""
    report = {
        'draft': draft_path,
        'packets': packet_paths,
        'overall_verdict': VERDICT_LABELS[overall_code],
        'overall_exit_code': overall_code,
        'gates': [],
    }
    for r in results:
        gate_entry = {
            'step': r['gate_id'],
            'name': r['gate_name'],
            'verdict': r['verdict'],
            'exit_code': r['exit_code'],
            'duration_ms': r.get('duration_ms', 0),
            'summary': extract_summary(r),
        }
        if r.get('error'):
            gate_entry['error'] = r['error']
        report['gates'].append(gate_entry)

    return json.dumps(report, indent=2)


# =============================================================================
# Main
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description='Blog Pipeline Runner — runs all gate checks on a draft',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument('draft', help='Path to the blog draft (.mdx)')
    parser.add_argument(
        '--packets', nargs='+', default=[],
        help='Path(s) to research packet(s) for source verification',
    )
    parser.add_argument(
        '--format', choices=['text', 'markdown', 'json'], default='text',
        help='Output format (default: text)',
    )
    parser.add_argument(
        '--save', type=str, default=None,
        help='Save report to file path',
    )
    parser.add_argument(
        '--skip', nargs='+', default=[],
        choices=['3b', '3c', '3d', '3e', '3f'],
        help='Skip specific gate(s)',
    )
    parser.add_argument(
        '--config', type=str, default=None,
        help='Project config for SEO check (default: auto-detect from draft path)',
    )
    parser.add_argument(
        '--stop-on-fail', action='store_true',
        help='Stop running gates after the first FAIL (exit code 2)',
    )

    args = parser.parse_args()

    # Validate inputs
    draft_path = str(Path(args.draft).resolve())
    if not Path(draft_path).exists():
        print(f"ERROR: Draft not found: {draft_path}", file=sys.stderr)
        sys.exit(2)

    packet_paths = []
    for p in args.packets:
        resolved = str(Path(p).resolve())
        if not Path(resolved).exists():
            print(f"ERROR: Research packet not found: {resolved}", file=sys.stderr)
            sys.exit(2)
        packet_paths.append(resolved)

    # Resolve project config (used by 3e)
    config_path = args.config or detect_project_config(draft_path)
    if not Path(config_path).exists():
        print(f"WARNING: SEO config not found: {config_path}. Skipping Step 3e.",
              file=sys.stderr)
        args.skip = list(args.skip) + ['3e']

    # Check if source verify is possible
    skip_set = set(args.skip)
    if '3d' not in skip_set and not packet_paths:
        print("WARNING: No research packets provided. Skipping Step 3d (Source Verification).",
              file=sys.stderr)
        print("         Use --packets <path> to enable source verification.\n",
              file=sys.stderr)
        skip_set.add('3d')

    # Run gates
    results = []
    for gate in GATES:
        if gate['id'] in skip_set:
            results.append({
                'gate_id': gate['id'],
                'gate_name': gate['name'],
                'exit_code': -1,
                'verdict': 'SKIPPED',
                'output': '',
                'duration_ms': 0,
                'error': None,
            })
            continue

        result = run_gate(gate, draft_path, packet_paths, config_path=config_path)
        results.append(result)

        if args.stop_on_fail and result['exit_code'] == 2:
            # Mark remaining gates as not run
            remaining_ids = [g['id'] for g in GATES if g['id'] not in skip_set]
            started_ids = [r['gate_id'] for r in results]
            for g in GATES:
                if g['id'] not in started_ids and g['id'] not in skip_set:
                    results.append({
                        'gate_id': g['id'],
                        'gate_name': g['name'],
                        'exit_code': -1,
                        'verdict': 'NOT_RUN',
                        'output': '',
                        'duration_ms': 0,
                        'error': f"Skipped due to --stop-on-fail (Step {result['gate_id']} failed)",
                    })
            break

    # Compute overall verdict (worst non-skipped exit code)
    active_codes = [r['exit_code'] for r in results if r['exit_code'] >= 0]
    overall_code = max(active_codes) if active_codes else 0

    # Format report
    if args.format == 'markdown':
        report = format_markdown_report(draft_path, packet_paths, results, overall_code)
    elif args.format == 'json':
        report = format_json_report(draft_path, packet_paths, results, overall_code)
    else:
        report = format_text_report(draft_path, packet_paths, results, overall_code)

    print(report)

    # Save if requested
    if args.save:
        save_path = Path(args.save)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        save_path.write_text(report + '\n')
        print(f"\nReport saved to: {save_path}", file=sys.stderr)

    sys.exit(overall_code)


if __name__ == '__main__':
    main()
