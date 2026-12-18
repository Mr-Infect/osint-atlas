"""Embeddings, mathematical foundations, and tokenization utilities for Module A.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from osint_atlas.ai.embeddings.embedder import (
    DeterministicHashEmbedder,
    EmbeddingProvider,
    OllamaEmbedder,
    rank_by_similarity,
)
from osint_atlas.ai.embeddings.math_ops import (
    AttentionResult,
    BinaryLogisticClassifier,
    cosine_similarity,
    cross_entropy_loss,
    dot_product,
    euclidean_distance,
    l2_norm,
    l2_normalize,
    matmul,
    scaled_dot_product_attention,
    softmax,
)
from osint_atlas.ai.embeddings.tokenizer import (
    ContextBudget,
    SimpleBPETokenizer,
    estimate_context_budget,
)

__all__ = [
    "AttentionResult",
    "BinaryLogisticClassifier",
    "ContextBudget",
    "DeterministicHashEmbedder",
    "EmbeddingProvider",
    "OllamaEmbedder",
    "SimpleBPETokenizer",
    "cosine_similarity",
    "cross_entropy_loss",
    "dot_product",
    "estimate_context_budget",
    "euclidean_distance",
    "l2_norm",
    "l2_normalize",
    "matmul",
    "rank_by_similarity",
    "scaled_dot_product_attention",
    "softmax",
]
