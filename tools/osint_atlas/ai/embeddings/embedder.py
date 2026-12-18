"""Deterministic CPU and optional Ollama embedding providers.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import hashlib
import re
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol, runtime_checkable

from osint_atlas.ai.embeddings.math_ops import cosine_similarity, l2_normalize
from osint_atlas.ai.providers.ollama_provider import OllamaProvider

TOKEN_RE = re.compile(r"[a-z0-9_.:/-]{2,}")


@runtime_checkable
class EmbeddingProvider(Protocol):
    """Protocol implemented by deterministic and neural embedding backends."""

    @property
    def dimensions(self) -> int: ...

    @property
    def model_id(self) -> str: ...

    def embed(self, text: str) -> list[float]: ...

    def embed_batch(self, texts: Sequence[str]) -> list[list[float]]: ...


class DeterministicHashEmbedder:
    """Pure-Python deterministic dense embedder using signed feature hashing.

    Projects word unigrams, word bigrams, and character 3-grams into a fixed
    dense normalized vector space. Runs offline on any CPU in microseconds.
    """

    def __init__(self, dimensions: int = 128, *, model_id: str = "atlas-hash-embed-128") -> None:
        if dimensions < 16 or dimensions > 2048:
            raise ValueError("dimensions must be between 16 and 2048")
        self._dimensions = dimensions
        self._model_id = model_id

    @property
    def dimensions(self) -> int:
        return self._dimensions

    @property
    def model_id(self) -> str:
        return self._model_id

    def embed(self, text: str) -> list[float]:
        """Compute L2-normalized dense vector representation for text."""
        vec = [0.0] * self._dimensions
        tokens = TOKEN_RE.findall(text.lower())
        if not tokens:
            return vec

        # Word unigrams (highest weight)
        for tok in tokens:
            self._add_feature(vec, f"u:{tok}", 2.0)

        # Word bigrams (phrase structure)
        for i in range(len(tokens) - 1):
            self._add_feature(vec, f"b:{tokens[i]}_{tokens[i + 1]}", 1.5)

        # Character 3-grams (morphological / identifier resilience)
        for tok in tokens:
            if len(tok) >= 3:
                for i in range(len(tok) - 2):
                    self._add_feature(vec, f"c:{tok[i : i + 3]}", 0.5)

        return l2_normalize(vec)

    def embed_batch(self, texts: Sequence[str]) -> list[list[float]]:
        """Embed a sequence of strings deterministically."""
        return [self.embed(t) for t in texts]

    def _add_feature(self, vec: list[float], feature: str, weight: float) -> None:
        digest = hashlib.blake2b(feature.encode("utf-8"), digest_size=8).digest()
        val = int.from_bytes(digest, "big")
        bucket = val % self._dimensions
        sign = 1.0 if ((val >> 63) & 1) == 0 else -1.0
        vec[bucket] += sign * weight


class OllamaEmbedder:
    """Optional embedding wrapper backed by a local Ollama daemon."""

    def __init__(self, provider: OllamaProvider, *, dimensions: int = 768) -> None:
        self._provider = provider
        self._dimensions = dimensions

    @property
    def dimensions(self) -> int:
        return self._dimensions

    @property
    def model_id(self) -> str:
        return self._provider.capabilities.model_id

    def embed(self, text: str) -> list[float]:
        vec = l2_normalize(self._provider.embed(text))
        self._dimensions = len(vec) or self._dimensions
        return vec

    def embed_batch(self, texts: Sequence[str]) -> list[list[float]]:
        return [self.embed(t) for t in texts]


@dataclass(frozen=True)
class RankedText:
    """Similarity ranking output for educational comparison."""

    item_id: str
    score: float
    text: str


def rank_by_similarity(
    query: str,
    documents: Sequence[tuple[str, str]],
    embedder: EmbeddingProvider,
) -> list[RankedText]:
    """Rank (id, text) documents against query using cosine similarity."""
    q_vec = embedder.embed(query)
    scored: list[RankedText] = []
    for doc_id, doc_text in documents:
        d_vec = embedder.embed(doc_text)
        sim = cosine_similarity(q_vec, d_vec)
        scored.append(RankedText(item_id=doc_id, score=round(sim, 6), text=doc_text))
    scored.sort(key=lambda r: (-r.score, r.item_id))
    return scored
