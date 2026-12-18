"""Prompt template exports.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from osint_atlas.ai.prompts.library import (
    DEFAULT_PROMPTS,
    PromptTemplate,
    render_evidence_prompt,
    sanitize_evidence_text,
)

__all__ = [
    "DEFAULT_PROMPTS",
    "PromptTemplate",
    "render_evidence_prompt",
    "sanitize_evidence_text",
]
