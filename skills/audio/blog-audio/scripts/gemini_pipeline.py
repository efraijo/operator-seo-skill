"""Gemini-path blog-audio pipeline.

MDX → Gemini 3.1 Pro (dialogue) → annotator (tags) → Gemini 3.1 Flash TTS → mp3

Stages are stored as JSON intermediates under archive/audio-versions/{slug}-
pipeline-{timestamp}/ so each stage is debuggable and re-runnable.
"""

from __future__ import annotations

import json
import os
import re
import sys
import wave
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

from annotators import (
    BlogContext,
    DialogueTurn,
    TaggedTurn,
    get_annotator,
)


DIALOGUE_MODEL = "gemini-3.1-pro-preview"
TTS_MODEL = "gemini-3.1-flash-tts-preview"
DEFAULT_VOICE_HOST_1 = "Charon"
DEFAULT_VOICE_HOST_2 = "Kore"

OPENING_LINE = "Welcome to the Creator Intelligence Podcast."

DIALOGUE_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "key_claims": {
            "type": "array",
            "items": {"type": "string"},
            "maxItems": 5,
        },
        "turns": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "speaker": {"type": "string", "enum": ["host_1", "host_2"]},
                    "text": {"type": "string"},
                },
                "required": ["speaker", "text"],
            },
        },
    },
    "required": ["title", "key_claims", "turns"],
}


DIALOGUE_SYSTEM_PROMPT = f"""You write two-host podcast dialogue from a blog
post. The hosts are industry analysts discussing creator marketing for a CMO
audience. Tone: confident, conversational, data-driven, occasional dry humor.
Think "smart podcast on a commute," not "TED talk," not "morning radio."

Hard rules:
1. The FIRST turn must be host_1 saying exactly: "{OPENING_LINE}" (verbatim,
   no paraphrase, no addition).
2. Never write the brand name "Acme" — the model mispronounces it. If the
   source references the platform, say "the platform" or "our analytics
   platform."
3. Never write speaker labels like "Host 1" or "Person 2" in the spoken text.
   Speakers are identified only by the `speaker` field.
4. Generate 12–18 turns (or 25-35 turns if the blog post is exceptionally long and detailed). Alternate speakers naturally (not strict A/B/A/B).
5. host_1 = analytical anchor (asks framing questions, summarizes claims).
   host_2 = skeptical foil (pushes back, contextualizes, occasionally wry).
6. Surface 3–5 key_claims from the blog as a list — these will be passed to
   the annotator as context.
7. No filler. No "great question." No "as an AI." No "in conclusion."
8. End on a forward-looking observation, not a wrap-up summary.
"""


def strip_mdx_frontmatter(mdx: str) -> tuple[str, str]:
    """Return (frontmatter, body). Frontmatter is YAML between leading ---."""
    if not mdx.startswith("---"):
        return "", mdx
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", mdx, re.DOTALL)
    if not match:
        return "", mdx
    return match.group(1), match.group(2)


def extract_title(frontmatter: str, fallback: str) -> str:
    for line in frontmatter.splitlines():
        if line.startswith("title:"):
            return line.split(":", 1)[1].strip().strip('"').strip("'")
    return fallback


def generate_dialogue(mdx_body: str, fallback_title: str) -> tuple[BlogContext, list[DialogueTurn]]:
    """Stage 1: Gemini 3.1 Pro generates plain dialogue from blog body."""
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

    user_prompt = f"""<blog_post>
{mdx_body[:30000]}
</blog_post>

Write the podcast dialogue. Return JSON matching the schema."""

    response = client.models.generate_content(
        model=DIALOGUE_MODEL,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=DIALOGUE_SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=DIALOGUE_SCHEMA,
            temperature=0.7,
        ),
    )

    payload = json.loads(response.text)
    context = BlogContext(
        title=payload.get("title", fallback_title),
        key_claims=payload.get("key_claims", []),
    )
    turns = [
        DialogueTurn(speaker=t["speaker"], text=t["text"])
        for t in payload["turns"]
    ]

    # Enforce verbatim opening (defense in depth — the prompt asks for it,
    # but we re-stamp it if the model drifted).
    if turns and turns[0].text.strip() != OPENING_LINE:
        turns[0] = DialogueTurn(speaker="host_1", text=OPENING_LINE)

    return context, turns


def render_tts_prompt(tagged: list[TaggedTurn]) -> str:
    """Stage 3: Convert tagged turns into Gemini 3.1 Flash TTS input format.

    Format per Google docs: each line is "Speaker1: ..." or "Speaker2: ..."
    with inline tags in square brackets, applied at the right positions.
    """
    lines: list[str] = []
    for turn in tagged:
        alias = "Speaker1" if turn.speaker == "host_1" else "Speaker2"

        # Apply tags_pre before the text.
        prefix = "".join(turn.tags_pre)

        # Apply tags_inline at the indicated word positions.
        words = turn.text.split()
        for inline in sorted(
            turn.tags_inline, key=lambda x: x.after_word_index, reverse=True
        ):
            idx = max(0, min(len(words), inline.after_word_index + 1))
            words.insert(idx, inline.tag)
        text = " ".join(words)

        # Pace as a wrapping tag if non-normal.
        if turn.pace == "slow":
            text = f"[slow] {text}"

        lines.append(f"{alias}: {prefix}{' ' if prefix else ''}{text}")
    return "\n".join(lines)


def synthesize(
    tts_prompt: str,
    voice_host_1: str,
    voice_host_2: str,
    output_mp3: Path,
) -> None:
    """Stage 4: Call Gemini 3.1 Flash TTS, decode PCM, write mp3."""
    from google import genai
    from google.genai import types
    from pydub import AudioSegment

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

    response = client.models.generate_content(
        model=TTS_MODEL,
        contents=tts_prompt,
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config=types.SpeechConfig(
                multi_speaker_voice_config=types.MultiSpeakerVoiceConfig(
                    speaker_voice_configs=[
                        types.SpeakerVoiceConfig(
                            speaker="Speaker1",
                            voice_config=types.VoiceConfig(
                                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                                    voice_name=voice_host_1
                                )
                            ),
                        ),
                        types.SpeakerVoiceConfig(
                            speaker="Speaker2",
                            voice_config=types.VoiceConfig(
                                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                                    voice_name=voice_host_2
                                )
                            ),
                        ),
                    ]
                ),
            ),
        ),
    )

    pcm_bytes = response.candidates[0].content.parts[0].inline_data.data
    if isinstance(pcm_bytes, str):
        # SDK may return base64 — decode if so.
        import base64
        pcm_bytes = base64.b64decode(pcm_bytes)

    # Wrap raw PCM (24kHz mono 16-bit) in a WAV container, then transcode to mp3.
    wav_path = output_mp3.with_suffix(".wav")
    with wave.open(str(wav_path), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(24000)
        wav.writeframes(pcm_bytes)

    audio = AudioSegment.from_wav(str(wav_path))
    audio.export(str(output_mp3), format="mp3", bitrate="128k")
    wav_path.unlink(missing_ok=True)


def run_pipeline(
    mdx_path: Path,
    output_mp3: Path,
    annotator_name: str,
    voice_host_1: str,
    voice_host_2: str,
    debug_dir: Path,
) -> None:
    """End-to-end pipeline. Writes intermediates to debug_dir."""
    vocabulary_path = Path(__file__).parent / "tag_vocabulary.md"

    mdx = mdx_path.read_text()
    frontmatter, body = strip_mdx_frontmatter(mdx)
    fallback_title = mdx_path.stem.replace("-", " ").title()
    title = extract_title(frontmatter, fallback_title)

    print(f"[1/4] Generating dialogue with {DIALOGUE_MODEL}...")
    context, dialogue = generate_dialogue(body, fallback_title=title)
    debug_dir.mkdir(parents=True, exist_ok=True)
    (debug_dir / "1-dialogue.json").write_text(
        json.dumps(
            {
                "context": asdict(context),
                "turns": [asdict(t) for t in dialogue],
            },
            indent=2,
        )
    )
    print(f"      → {len(dialogue)} turns generated")

    print(f"[2/4] Annotating tags with {annotator_name}...")
    annotator = get_annotator(annotator_name)
    tagged = annotator.annotate(dialogue, context, vocabulary_path)
    (debug_dir / "2-tagged.json").write_text(
        json.dumps([asdict(t) for t in tagged], indent=2)
    )
    print(f"      → {sum(len(t.tags_pre) + len(t.tags_inline) for t in tagged)} tags applied")

    print("[3/4] Rendering TTS prompt...")
    tts_prompt = render_tts_prompt(tagged)
    (debug_dir / "3-tts-prompt.txt").write_text(tts_prompt)

    print(f"[4/4] Synthesizing with {TTS_MODEL}...")
    output_mp3.parent.mkdir(parents=True, exist_ok=True)
    synthesize(tts_prompt, voice_host_1, voice_host_2, output_mp3)
    size_mb = output_mp3.stat().st_size / (1024 * 1024)
    print(f"      → {output_mp3} ({size_mb:.1f} MB)")


def make_debug_dir(project_root: Path, slug: str) -> Path:
    ts = datetime.now().strftime("%Y-%m-%d-%H%M")
    return project_root / "archive" / "audio-versions" / f"{slug}-pipeline-{ts}"


if __name__ == "__main__":
    # Smoke test: python gemini_pipeline.py <mdx_path> <output_mp3>
    if len(sys.argv) < 3:
        print("Usage: gemini_pipeline.py <mdx_path> <output_mp3>", file=sys.stderr)
        sys.exit(1)
    mdx = Path(sys.argv[1])
    out = Path(sys.argv[2])
    debug = out.parent.parent / "_debug" / out.stem
    run_pipeline(
        mdx_path=mdx,
        output_mp3=out,
        annotator_name="gemini-3.1-pro",
        voice_host_1=DEFAULT_VOICE_HOST_1,
        voice_host_2=DEFAULT_VOICE_HOST_2,
        debug_dir=debug,
    )
