"""Gemini 3.1 Pro annotator — annotates plain dialogue with Gemini 3.1 Flash
TTS audio tags via structured JSON output.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from .base import BlogContext, DialogueTurn, InlineTag, TaggedTurn


MODEL_NAME = "gemini-3.1-pro-preview"

# JSON schema sent to Gemini for response_schema. Mirrors TaggedTurn dataclass.
RESPONSE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "turns": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "turn_index": {"type": "integer"},
                    "speaker": {"type": "string", "enum": ["host_1", "host_2"]},
                    "turn_type": {
                        "type": "string",
                        "enum": [
                            "question",
                            "answer",
                            "reaction",
                            "pushback",
                            "agreement",
                            "aside",
                            "transition",
                        ],
                    },
                    "text": {"type": "string"},
                    "tags_pre": {
                        "type": "array",
                        "items": {"type": "string"},
                        "maxItems": 2,
                    },
                    "tags_inline": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "after_word_index": {"type": "integer"},
                                "tag": {"type": "string"},
                            },
                            "required": ["after_word_index", "tag"],
                        },
                        "maxItems": 1,
                    },
                    "pace": {"type": "string", "enum": ["slow", "normal", "fast"]},
                    "emphasis_words": {
                        "type": "array",
                        "items": {"type": "string"},
                        "maxItems": 2,
                    },
                    "reaction_to_prior": {"type": "string", "nullable": True},
                },
                "required": [
                    "turn_index",
                    "speaker",
                    "turn_type",
                    "text",
                    "tags_pre",
                    "tags_inline",
                    "pace",
                    "emphasis_words",
                ],
            },
        }
    },
    "required": ["turns"],
}


SYSTEM_PROMPT = """You annotate two-host podcast dialogue with audio delivery
tags for Gemini 3.1 Flash TTS. You receive plain dialogue plus blog context and
return JSON conforming to the provided schema.

Rules:
1. Use ONLY tags listed in the vocabulary file content provided. Tags not in
   the allow list will be rejected.
2. Max 2 entries in tags_pre per turn. Max 1 in tags_inline. Max 2
   emphasis_words. Do not exceed.
3. tags_inline only at natural beats (mid-sentence shifts, commas, em dashes).
   The after_word_index is 0-based and counts words in the turn's text.
4. Reaction tags ([sigh], [sarcasm]) require justification — set
   reaction_to_prior to the prior turn's claim that warrants the reaction.
   Never emit a reaction tag on turn_index 0.
5. Brand register: Acme "Smart Casual" — analytical, confident, occasionally
   wry. Never theatrical. If a tag feels expressive or peppy, do not emit it.
6. host_1 is the analytical anchor: prefers [curious], [calm], [serious].
   Rarely uses [sigh] or [sarcasm].
7. host_2 is the skeptical foil: drives pushback. May use [sigh] or [sarcasm]
   sparingly on industry tropes worth deflating.
8. Most turns should have 0–1 tags_pre and 0 tags_inline. Tags are sparing,
   not constant — overuse makes audio feel artificial.
9. Preserve the input text verbatim. Do not rewrite, shorten, or "improve" it.
"""


class GeminiProAnnotator:
    name = "gemini-3.1-pro"

    def annotate(
        self,
        dialogue: list[DialogueTurn],
        context: BlogContext,
        vocabulary_path: Path,
    ) -> list[TaggedTurn]:
        from google import genai
        from google.genai import types

        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY not set")

        client = genai.Client(api_key=api_key)
        vocabulary = vocabulary_path.read_text()

        user_prompt = self._build_user_prompt(dialogue, context, vocabulary)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
                response_schema=RESPONSE_SCHEMA,
                temperature=0.3,
            ),
        )

        raw = response.text
        if not raw:
            raise RuntimeError("Gemini Pro returned empty response")

        payload = json.loads(raw)
        return [self._parse_turn(t) for t in payload["turns"]]

    @staticmethod
    def _build_user_prompt(
        dialogue: list[DialogueTurn], context: BlogContext, vocabulary: str
    ) -> str:
        dialogue_lines = "\n".join(
            f"[turn {i}] {t.speaker}: {t.text}"
            for i, t in enumerate(dialogue)
        )
        claims = "\n".join(f"  - {c}" for c in context.key_claims)
        return f"""<blog_context>
Title: {context.title}
Tone target: {context.tone_target}
Key claims:
{claims}
</blog_context>

<vocabulary>
{vocabulary}
</vocabulary>

<dialogue>
{dialogue_lines}
</dialogue>

Annotate every turn. Return JSON matching the schema."""

    @staticmethod
    def _parse_turn(raw: dict[str, Any]) -> TaggedTurn:
        return TaggedTurn(
            turn_index=raw["turn_index"],
            speaker=raw["speaker"],
            turn_type=raw["turn_type"],
            text=raw["text"],
            tags_pre=raw.get("tags_pre", []),
            tags_inline=[
                InlineTag(after_word_index=t["after_word_index"], tag=t["tag"])
                for t in raw.get("tags_inline", [])
            ],
            pace=raw.get("pace", "normal"),
            emphasis_words=raw.get("emphasis_words", []),
            reaction_to_prior=raw.get("reaction_to_prior"),
        )
