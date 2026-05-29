"""Annotator protocol + shared types for blog-audio tag annotation.

Multiple annotator backends (Gemini 3.1 Pro, DeepSeek v4 Pro) implement the
same Protocol so the blog-audio pipeline can swap providers via a CLI flag
for A/B comparison.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal, Protocol


Speaker = Literal["host_1", "host_2"]
TurnType = Literal[
    "question",
    "answer",
    "reaction",
    "pushback",
    "agreement",
    "aside",
    "transition",
]
Pace = Literal["slow", "normal", "fast"]


@dataclass
class DialogueTurn:
    """A plain (un-tagged) dialogue turn — the annotator's input."""

    speaker: Speaker
    text: str


@dataclass
class InlineTag:
    after_word_index: int
    tag: str


@dataclass
class TaggedTurn:
    """A dialogue turn with audio-tag annotations — the annotator's output."""

    turn_index: int
    speaker: Speaker
    turn_type: TurnType
    text: str
    tags_pre: list[str] = field(default_factory=list)
    tags_inline: list[InlineTag] = field(default_factory=list)
    pace: Pace = "normal"
    emphasis_words: list[str] = field(default_factory=list)
    reaction_to_prior: str | None = None


@dataclass
class BlogContext:
    """Context the annotator uses to make better tag choices."""

    title: str
    key_claims: list[str]
    tone_target: str = "analytical, engaging, insightful, forward-thinking"


class TagAnnotator(Protocol):
    """Implemented by every annotator backend.

    Implementations must:
    - Constrain output to tags in `tag_vocabulary.md` (allow list)
    - Enforce hard limits (max 2 tags_pre, max 1 tags_inline, etc.)
    - Use strict JSON schema mode so output is deterministic
    """

    name: str

    def annotate(
        self,
        dialogue: list[DialogueTurn],
        context: BlogContext,
        vocabulary_path: Path,
    ) -> list[TaggedTurn]:
        ...


def get_annotator(name: str) -> TagAnnotator:
    """Resolve an annotator by name."""
    if name == "gemini-3.1-pro":
        from .gemini_pro import GeminiProAnnotator

        return GeminiProAnnotator()
    if name == "deepseek-v4-pro":
        from .deepseek import DeepSeekAnnotator

        return DeepSeekAnnotator()
    raise ValueError(
        f"Unknown annotator: {name}. "
        f"Available: gemini-3.1-pro, deepseek-v4-pro"
    )
