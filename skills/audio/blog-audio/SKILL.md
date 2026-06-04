---
name: blog-audio
description: Generate podcast-style audio versions of published blog posts using Gemini Flash TTS or MiniMax via Replicate (both production providers, ~$0.50 per audio typical).
user-invocable: true
metadata:
  {
    "openclaw":
      {
        "emoji": "🎧",
        "requires": { "bins": ["uv"], "env": ["GEMINI_API_KEY"] },
        "primaryEnv": "GEMINI_API_KEY",
      },
  }
---

# blog-audio

Generate podcast-style audio versions of your blog posts. Creates a two-host conversational discussion using either **Gemini Flash TTS** (with audio-tag annotation for expressive delivery) or **MiniMax Speech 2.8 TTS via Replicate** (for voice-cloning workflows). Both are production providers — pick the one that fits the post; cost runs ~$0.50 per audio typical (varies by length).

## Provider Architecture

Both providers are production. Choose based on the workflow you want.

| Provider | Pipeline | Use when |
|---|---|---|
| `gemini` | MDX → Gemini 3.1 Pro (dialogue) → annotator (tags) → Gemini Flash TTS → mp3 | Standard 2-host conversational podcast with expressive audio tags |
| `minimax` | podcastfy (dialogue + TTS via Replicate) → mp3 | Voice cloning, custom voices, or A/B comparison |

The Gemini path uses a pluggable annotator. Today: `gemini-3.1-pro`. Future: `deepseek-v4-pro` for comparison. Tag vocabulary is curated in `scripts/tag_vocabulary.md`.

## ⚠️ MANUAL TRIGGER ONLY

Audio generation is **NOT automated**. It requires explicit user approval before execution.

**Trigger phrases:**
- "generate audio for [blog-post]"
- "create podcast for [blog-post]"
- "make audio version of [blog-post]"

## Quick Start

```bash
# Gemini Flash TTS with Gemini 3.1 Pro tag annotation
uv run {baseDir}/scripts/generate_blog_audio.py \
  --post engagement-rate-calculator \
  --project acme

# Dry run (preview only, no generation)
uv run {baseDir}/scripts/generate_blog_audio.py \
  --post engagement-rate-calculator \
  --project acme \
  --dry-run

# MiniMax via Replicate (voice cloning / alternate provider)
uv run {baseDir}/scripts/generate_blog_audio.py \
  --post engagement-rate-calculator \
  --project acme \
  --provider minimax \
  --model speech-2.8-hd

# Future: DeepSeek annotator for A/B comparison (not yet implemented)
uv run {baseDir}/scripts/generate_blog_audio.py \
  --post engagement-rate-calculator \
  --project acme \
  --annotator deepseek-v4-pro
```

## Parameters

| Parameter | Required | Default | Description |
|-----------|----------|---------|-------------|
| `--post` | Yes | — | Blog post slug (without .mdx extension) |
| `--project` | Yes | — | Project name (e.g., `acme`) |
| `--provider` | No | `gemini` | TTS provider: `gemini` or `minimax` |
| `--annotator` | No | `gemini-3.1-pro` | Tag annotator (gemini provider only): `gemini-3.1-pro` or `deepseek-v4-pro` |
| `--dry-run` | No | false | Preview without generating audio |
| `--voice1` | No | `Charon` (gemini) / `English_ManWithDeepVoice` (minimax) | Host 1 voice |
| `--voice2` | No | `Kore` (gemini) / `Wise_Woman` (minimax) | Host 2 voice |
| `--model` | No | `speech-2.8-turbo` | MiniMax model variant (minimax provider only) |
| `--style` | No | `analytical,engaging,insightful,forward-thinking` | Conversation style (minimax path only) |

## File Layout (Canonical — Single Source of Truth)

```
projects/{project}/content/blog/
├── published/
│   ├── {slug}.mdx                  ← published post
│   └── {slug}.mp3                  ← canonical audio (ONLY location)
├── visuals/{slug}/                 ← per-article images ONLY (no audio, no transcripts)
└── plans/podcast-proposals/        ← podcast proposal docs (planning artifacts)

projects/{project}/archive/
├── audio-versions/                 ← non-canonical / superseded audio + transcripts
└── legacy/                         ← legacy bundles (zip archives, etc.)
```

### Hard Rules

1. **One mp3 per slug.** `published/{slug}.mp3` is the single canonical audio location. No `-v2`, `-v3`, no `-podcast-MMDD` suffix, no audio in `visuals/`.
2. **Audio in `visuals/` is a bug.** `visuals/` is for images only. If audio appears there, it must be either promoted to `published/{slug}.mp3` or moved to `archive/audio-versions/`.
3. **Regenerate = archive prior.** When regenerating audio for a slug that already has `published/{slug}.mp3`, move the existing file to `archive/audio-versions/{slug}-{YYYY-MM-DD-HHMM}.mp3` BEFORE writing the new one. Never silently overwrite without an archive copy.
4. **Transcripts live in archive.** If the script writes transcripts, place them under `archive/audio-versions/` alongside the historical audio. Do not commingle with `published/`.
5. **No proposals in `visuals/`.** Podcast proposal docs (`*-proposal-*.md`) belong in `plans/podcast-proposals/`.

## Pipeline Integration

This skill is invoked **after** a blog post passes the critic review and is published. The orchestrator should prompt:

```
Blog post "{slug}" is ready for audio generation.
Generate podcast version? (requires ~$0.50 API cost, varies by length)
[Y/N]
```

Only proceed if user confirms.

## API Keys

| Variable | Required for | Source |
|----------|----------|--------|
| `GEMINI_API_KEY` | All providers | Dialogue gen, tag annotation, Gemini TTS |
| `REPLICATE_API_TOKEN` | `--provider minimax` only | MiniMax TTS |

Keys are loaded from `~/.openclaw/.env` or environment.

## Cost Estimate

Both providers run **~$0.50 per audio typical** (varies by post length). Standard 3–5 min episode lands around $0.50; longform/pillar episodes (10–15 min) scale up roughly linearly. The dialogue-generation step is negligible on either path — TTS dominates the bill.

### Gemini path
| Component | Cost |
|-----------|------|
| Dialogue generation (Gemini 3.1 Pro) | ~$0.005 |
| Tag annotation (Gemini 3.1 Pro) | ~$0.005 |
| TTS (Gemini Flash TTS, ~3 min) | ~$0.50 typical |
| **Total per post** | **~$0.50** |

### MiniMax path (via Replicate)
| Component | Cost |
|-----------|------|
| Dialogue generation (Gemini Flash via podcastfy) | ~$0.001 |
| TTS (MiniMax Speech 2.8 via Replicate, ~3 min) | ~$0.50 typical |
| **Total per post** | **~$0.50** |

## Brand Vibe: "Smart Casual" (example — Acme)

The audio follows the project's brand positioning. Example using Acme (the modular-workshop-tools brand in `examples/`):

| Attribute | Implementation |
|-----------|----------------|
| **Tone** | Confident but conversational |
| **Target** | Working makers and shop owners |
| **Feel** | Like a smart podcast you'd listen to on your commute |
| **Style** | Data-driven with occasional light moments |
| **Focus** | Insights over hype |

The Gemini prompt is configured (per project) to:
- **Always open with an exact, fixed cold-open phrase** (e.g. `"Welcome to the Acme Workshop Podcast."`) — verbatim, no paraphrasing
- **Avoid saying the brand name in narration** if the TTS mispronounces it. Source-content references to the platform can be rewritten as "the platform" or generic equivalents.
- Avoid speaker labels ("Person 1", "Person 2")
- Avoid overly formal academic tone
- Avoid generic AI filler phrases
- No other brand-name mentions

## Notes

- Audio files use the same slug as the MDX file (no `-podcast` suffix)
- Duration is typically 2-5 minutes for standard blog posts
- 10-15 minutes for pillar/longform posts (use `--longform` flag)
- After generation, update `PROJECT.md` Content Audio table
