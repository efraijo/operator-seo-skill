"""DeepSeek v4 Pro annotator — stub for future comparison.

Will be implemented once DeepSeek v4 Pro API access is configured. Schema and
vocabulary constraints will mirror GeminiProAnnotator so output is directly
comparable.
"""

from __future__ import annotations

from pathlib import Path

from .base import BlogContext, DialogueTurn, TaggedTurn


class DeepSeekAnnotator:
    name = "deepseek-v4-pro"

    def annotate(
        self,
        dialogue: list[DialogueTurn],
        context: BlogContext,
        vocabulary_path: Path,
    ) -> list[TaggedTurn]:
        raise NotImplementedError(
            "DeepSeek v4 Pro annotator not yet implemented. "
            "Use --annotator gemini-3.1-pro for now."
        )
