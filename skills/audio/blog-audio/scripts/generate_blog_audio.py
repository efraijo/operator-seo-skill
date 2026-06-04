#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["podcastfy", "playwright", "audioop-lts", "replicate", "pydub", "httpx", "google-genai"]
# ///
"""Generate podcast-style audio for a Acme blog post.

Wraps the podcast-gen skill with blog-specific defaults and colocated output.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

# Ensure annotators/ and gemini_pipeline are importable when run via `uv run`.
sys.path.insert(0, str(Path(__file__).parent))


def resolve_blog_path(project: str, slug: str, stage: str = "published") -> Path:
    """Resolve the path to a blog post MDX file in the given stage dir."""
    workspace = Path(os.environ.get("AGENT_WORKSPACE", Path.home() / ".claude" / "workspace"))
    blog_dir = workspace / "projects" / project / "content" / "blog" / stage
    return blog_dir / f"{slug}.mdx"


def resolve_audio_output(mdx_path: Path) -> Path:
    """Resolve colocated audio output path (same dir, same slug, .mp3)."""
    return mdx_path.with_suffix(".mp3")


def get_podcast_gen_script() -> Path:
    """Get path to the podcast-gen script."""
    workspace = Path(os.environ.get("AGENT_WORKSPACE", Path.home() / ".claude" / "workspace"))
    return workspace / "skills" / "podcast-gen" / "scripts" / "generate_podcast.py"


def run_gemini(args, mdx_path: Path, audio_path: Path) -> None:
    """Run the Gemini-path pipeline (dialogue + tag-annotation + Gemini TTS)."""
    from gemini_pipeline import make_debug_dir, run_pipeline

    workspace = Path(os.environ.get("AGENT_WORKSPACE", Path.home() / ".claude" / "workspace"))
    project_root = workspace / "projects" / args.project
    debug_dir = make_debug_dir(project_root, args.post)

    if args.dry_run:
        print("=" * 60)
        print("DRY RUN — No audio will be generated")
        print("=" * 60)
        print(f"Provider:  gemini (3.1 Flash TTS)")
        print(f"Annotator: {args.annotator}")
        print(f"Input:     {mdx_path}")
        print(f"Output:    {audio_path}")
        print(f"Voices:    {args.voice1} / {args.voice2}")
        print(f"Debug dir: {debug_dir}")
        print("Estimated cost: ~$0.03")
        print("=" * 60)
        return

    # Archive existing audio if regenerating
    if audio_path.exists():
        archive_dir = project_root / "archive" / "audio-versions"
        archive_dir.mkdir(parents=True, exist_ok=True)
        from datetime import datetime
        ts = datetime.now().strftime("%Y-%m-%d-%H%M")
        archived = archive_dir / f"{args.post}-{ts}.mp3"
        audio_path.rename(archived)
        print(f"Archived prior audio → {archived}")

    print(f"Generating audio for: {args.post}")
    print(f"Input:     {mdx_path}")
    print(f"Output:    {audio_path}")
    print(f"Annotator: {args.annotator}")
    print(f"Voices:    {args.voice1} / {args.voice2}")
    print()

    run_pipeline(
        mdx_path=mdx_path,
        output_mp3=audio_path,
        annotator_name=args.annotator,
        voice_host_1=args.voice1,
        voice_host_2=args.voice2,
        debug_dir=debug_dir,
    )

    size_mb = audio_path.stat().st_size / (1024 * 1024)
    print()
    print("=" * 60)
    print(f"✅ Audio generated: {audio_path}")
    print(f"   Size: {size_mb:.1f} MB")
    print(f"   Debug intermediates: {debug_dir}")
    print("=" * 60)
    print(f"MEDIA: {audio_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate podcast-style audio for a Acme blog post."
    )
    parser.add_argument(
        "--post", "-p", required=True,
        help="Blog post slug (e.g., 'engagement-rate-calculator')"
    )
    parser.add_argument(
        "--project", required=True,
        help="Project name (e.g., 'acme')"
    )
    parser.add_argument(
        "--stage", default="published",
        choices=["published", "intermediate"],
        help="Source MDX stage directory (default: published)"
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Preview without generating audio"
    )
    parser.add_argument(
        "--provider", default="gemini",
        choices=["gemini", "minimax"],
        help="TTS provider (default: gemini = Gemini 3.1 Flash TTS)"
    )
    parser.add_argument(
        "--annotator", default="gemini-3.1-pro",
        choices=["gemini-3.1-pro", "deepseek-v4-pro"],
        help="Tag annotator (gemini provider only)"
    )
    parser.add_argument(
        "--voice1", default=None,
        help="Host 1 voice (default: Charon for gemini, English_ManWithDeepVoice for minimax)"
    )
    parser.add_argument(
        "--voice2", default=None,
        help="Host 2 voice (default: Kore for gemini, Wise_Woman for minimax)"
    )
    parser.add_argument(
        "--model", default="speech-2.8-turbo",
        choices=["speech-2.8-turbo", "speech-2.8-hd"],
        help="MiniMax model variant (minimax provider only)"
    )
    parser.add_argument(
        "--style", default="analytical,engaging,insightful,forward-thinking",
        help="Conversation style (comma-separated)"
    )
    parser.add_argument(
        "--longform", action="store_true",
        help="Generate longer podcast (10-30+ min) for pillar posts"
    )

    args = parser.parse_args()

    # Resolve paths
    mdx_path = resolve_blog_path(args.project, args.post, args.stage)
    audio_path = resolve_audio_output(mdx_path)

    # Default voices per provider
    if args.voice1 is None:
        args.voice1 = "Charon" if args.provider == "gemini" else "English_ManWithDeepVoice"
    if args.voice2 is None:
        args.voice2 = "Kore" if args.provider == "gemini" else "Wise_Woman"

    # Validate input
    if not mdx_path.exists():
        print(f"ERROR: Blog post not found: {mdx_path}", file=sys.stderr)
        print(f"Available posts in {mdx_path.parent}:", file=sys.stderr)
        if mdx_path.parent.exists():
            for f in mdx_path.parent.glob("*.mdx"):
                print(f"  - {f.stem}", file=sys.stderr)
        sys.exit(1)

    # Load API keys from ~/.config/seo-skill/.env if not in env already
    if not os.environ.get("GEMINI_API_KEY"):
        env_file = Path(os.environ.get("SEO_ENV_FILE", Path.home() / ".config" / "seo-skill" / ".env"))
        if env_file.exists():
            print(f"Loading API keys from {env_file}")
            with open(env_file) as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        key, value = line.split("=", 1)
                        os.environ[key] = value

    if not os.environ.get("GEMINI_API_KEY"):
        print("ERROR: GEMINI_API_KEY not set", file=sys.stderr)
        sys.exit(1)

    if args.provider == "minimax" and not os.environ.get("REPLICATE_API_TOKEN"):
        print("ERROR: REPLICATE_API_TOKEN not set (required for minimax provider)", file=sys.stderr)
        sys.exit(1)

    # Dispatch on provider
    if args.provider == "gemini":
        run_gemini(args, mdx_path, audio_path)
        return

    podcast_script = get_podcast_gen_script()
    if not podcast_script.exists():
        print(f"ERROR: podcast-gen script not found: {podcast_script}", file=sys.stderr)
        sys.exit(1)

    # Sanitize the topic string so the brand name "acme" never appears in
    # the prompt — MiniMax mispronounces it and the user has banned the token.
    raw_topic = args.post.replace("-", " ")
    safe_topic = " ".join(
        word for word in raw_topic.split() if word.lower() != "acme"
    ).strip() or "creator marketing"

    # Build command
    cmd = [
        "uv", "run", str(podcast_script),
        "-f", str(mdx_path),
        "--name", "Creator Intelligence Podcast",
        "--tagline", "Insights for modern marketing teams.",
        "--style", args.style,
        "--instructions", (
            "OPENING (REQUIRED, VERBATIM): Begin the very first line of the "
            "conversation with the exact phrase: \"Welcome to the Creator "
            "Intelligence Podcast.\" Do not paraphrase, abbreviate, or skip "
            "this opening. The first host says it, then the second host "
            "responds and the discussion begins.\n\n"
            "BANNED WORDS: Never say or write \"Acme\" (the model "
            "mispronounces it). If the source content references the "
            "platform, refer to it as \"the platform\" or \"our analytics "
            "platform\" instead. Never mention any other brand names either.\n\n"
            f"TOPIC: Discuss the key takeaways from this blog post about "
            f"{safe_topic}. Two industry analysts discussing creator "
            "marketing trends with a curious, data-driven perspective. "
            "Tone should be confident but conversational — like a smart "
            "podcast a CMO would listen to on their commute. Occasional "
            "light moments are welcome, but keep it focused on insights.\n\n"
            "FORMAT: Never refer to speakers as 'Person 1', 'Person 2', or "
            "any numbered labels — use natural conversational transitions."
        ),
        "--llm-model", "gemini-3-flash-preview",
        "--tts", "minimax",
        "--minimax-model", args.model,
        "--voice1", args.voice1,
        "--voice2", args.voice2,
        "--filename", str(audio_path),
    ]

    if args.longform:
        cmd.append("--longform")

    # Preview mode
    if args.dry_run:
        print("=" * 60)
        print("DRY RUN - No audio will be generated")
        print("=" * 60)
        print(f"Input:  {mdx_path}")
        print(f"Output: {audio_path}")
        print(f"Model:  {args.model}")
        print(f"Voices: {args.voice1} / {args.voice2}")
        print(f"Style:  {args.style}")
        print(f"Longform: {args.longform}")
        print()
        print("Command:")
        print(" \\\n  ".join(cmd))
        print()
        print("Estimated cost: ~$0.02")
        print("=" * 60)
        return

    # Execute
    print(f"Generating audio for: {args.post}")
    print(f"Input:  {mdx_path}")
    print(f"Output: {audio_path}")
    print()

    result = subprocess.run(cmd, env=os.environ)

    if result.returncode != 0:
        print(f"ERROR: Audio generation failed with exit code {result.returncode}", file=sys.stderr)
        sys.exit(result.returncode)

    # Success
    if audio_path.exists():
        size_mb = audio_path.stat().st_size / (1024 * 1024)
        print()
        print("=" * 60)
        print(f"✅ Audio generated: {audio_path}")
        print(f"   Size: {size_mb:.1f} MB")
        print()
        print("Next steps:")
        print(f"  1. Update PROJECT.md Content Audio table")
        print(f"  2. Add audioUrl to {mdx_path.name} frontmatter")
        print(f"  3. Deploy to production")
        print("=" * 60)
        print(f"MEDIA: {audio_path}")


if __name__ == "__main__":
    main()
