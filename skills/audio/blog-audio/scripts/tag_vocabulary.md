# Gemini 3.1 Flash TTS Tag Vocabulary (Acme Smart Casual)

Curated subset of Gemini 3.1 Flash TTS inline tags, filtered for the Acme
"Smart Casual" register: confident, analytical, occasionally wry, never
theatrical.

This file is the **single source of truth** for which tags the annotator
(`annotators/gemini_pro.py`, future `annotators/deepseek.py`) is allowed to
emit. Both annotators read this file to constrain their output.

## Allowed Tags

### Tone
| Tag | Use when |
|---|---|
| `[curious]` | Setting up a question; host_1 opening a thread |
| `[serious]` | Citing a stat that matters; landing a key claim |
| `[calm]` | Analytical observation, low-stakes statement |
| `[sarcasm]` | host_2 only; max 1 per episode; only on industry tropes worth deflating |

### Style
| Tag | Use when |
|---|---|
| `[conversational]` | Default — generally don't emit (it's the baseline) |
| `[documentary]` | First line of episode or section transitions |

### Non-verbal
| Tag | Use when |
|---|---|
| `[sigh]` | host_2 only, before pushback on weak industry claims; max 2 per episode |
| `[uhm]` | Once per episode max — adds realism, overused destroys it |

### Pacing
| Tag | Use when |
|---|---|
| `[slow]` | On a sentence containing a critical number or definition |

### Pauses
| Tag | Use when |
|---|---|
| `[short pause]` | Mid-turn beats (most common — comma-equivalent emphasis) |
| `[medium pause]` | Between speakers on weighty turns; after a punchline |
| `[pause=0.3]` | Custom micro-pause when 250ms is too much. Use sparingly. |

### Emphasis
| Tag | Use when |
|---|---|
| `[emphasis]` | Wrap around 1–2 key words per turn max. Never an entire sentence. |

## Banned Tags (do NOT emit)

These tags exist in Gemini 3.1 but violate Acme brand register:

| Tag | Why banned |
|---|---|
| `[cheerful]` | Peppy — wrong for analytical B2B |
| `[sad]`, `[scared]`, `[urgent]` | Melodramatic |
| `[shouting]` | Never |
| `[whispering]` | Theatrical, breaks register |
| `[robotic]`, `[newscast]`, `[formal]` | Wrong vibe — smart casual ≠ stiff |
| `[bored]` | Self-explanatory |
| `[extremely fast]`, `[fast]` | Hurts comprehension on data-dense content |
| `[laughing]` | Too overt — `[sigh]` covers human texture more subtly |
| `[long pause]` | Over 1s — breaks listener flow on a podcast |

## Speaker Personas

| Persona | Voice (Gemini prebuilt) | Tag preferences |
|---|---|---|
| `host_1` — Analytical anchor | `Charon` (male) | Leans `[curious]`, `[calm]`, `[serious]`. Rarely `[sigh]` or `[sarcasm]`. |
| `host_2` — Skeptical foil | `Kore` (female) | Leans `[serious]`, `[sarcasm]` (rare), `[sigh]` (rare). Drives pushback turns. |

## Hard Limits (annotator must enforce)

- **Max 2 `tags_pre`** per turn
- **Max 1 `tags_inline`** per turn for v1 (expand later if quality holds)
- **Max 2 `emphasis_words`** per turn
- **Reaction tags require justification**: a `[sigh]` or `[sarcasm]` turn must be a reaction to a prior claim worth reacting to — set `reaction_to_prior` field
- **Never stack** `tags_pre` like `[serious][slow]` — pick one or use `[slow]` as `tags_inline`
