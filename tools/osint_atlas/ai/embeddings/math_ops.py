"""Pure-Python linear algebra, probability, and Transformer attention math.

Implemented in standard library Python so CPU-only students on 4-8 GB RAM
machines can inspect every intermediate scalar, vector, softmax distribution,
and attention weight matrix without requiring PyTorch or CUDA.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass

Matrix = list[list[float]]
Vector = list[float]


@dataclass(frozen=True)
class AttentionResult:
    """Intermediate and output matrices for scaled dot-product attention."""

    raw_scores: Matrix
    scaled_scores: Matrix
    attention_weights: Matrix
    output: Matrix


def dot_product(a: Sequence[float], b: Sequence[float]) -> float:
    """Compute scalar inner product of two equal-length vectors."""
    if len(a) != len(b):
        raise ValueError(f"Vector dimension mismatch: {len(a)} vs {len(b)}")
    return sum(x * y for x, y in zip(a, b, strict=True))


def l2_norm(v: Sequence[float]) -> float:
    """Compute Euclidean (L2) norm of a vector."""
    return math.sqrt(sum(x * x for x in v))


def l2_normalize(v: Sequence[float]) -> Vector:
    """Return unit-length L2-normalized copy of vector (zero vector unchanged)."""
    norm = l2_norm(v)
    if norm == 0.0:
        return [0.0 for _ in v]
    return [x / norm for x in v]


def cosine_similarity(a: Sequence[float], b: Sequence[float]) -> float:
    """Compute cosine similarity in [-1.0, 1.0]; returns 0.0 if either norm is 0."""
    if len(a) != len(b):
        raise ValueError(f"Vector dimension mismatch: {len(a)} vs {len(b)}")
    na = l2_norm(a)
    nb = l2_norm(b)
    if na == 0.0 or nb == 0.0:
        return 0.0
    val = dot_product(a, b) / (na * nb)
    return max(-1.0, min(1.0, val))


def euclidean_distance(a: Sequence[float], b: Sequence[float]) -> float:
    """Compute Euclidean distance between two vectors."""
    if len(a) != len(b):
        raise ValueError(f"Vector dimension mismatch: {len(a)} vs {len(b)}")
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b, strict=True)))


def softmax(logits: Sequence[float], *, temperature: float = 1.0) -> Vector:
    """Numerically stable softmax with temperature scaling."""
    if not logits:
        raise ValueError("softmax requires at least one logit")
    if temperature <= 0.0:
        raise ValueError("temperature must be > 0.0")
    scaled = [x / temperature for x in logits]
    max_val = max(scaled)
    exps = [math.exp(x - max_val) for x in scaled]
    denom = sum(exps)
    return [e / denom for e in exps]


def cross_entropy_loss(probs: Sequence[float], target_index: int) -> float:
    """Compute negative log-likelihood cross-entropy for a target class index."""
    if not 0 <= target_index < len(probs):
        raise IndexError(f"target_index {target_index} out of range for length {len(probs)}")
    p = max(probs[target_index], 1e-12)
    return -math.log(p)


def transpose(m: Sequence[Sequence[float]]) -> Matrix:
    """Transpose a non-empty rectangular matrix."""
    if not m or not m[0]:
        raise ValueError("Cannot transpose an empty matrix")
    cols = len(m[0])
    for row in m:
        if len(row) != cols:
            raise ValueError("Matrix must be rectangular")
    return [[float(m[r][c]) for r in range(len(m))] for c in range(cols)]


def matmul(a: Sequence[Sequence[float]], b: Sequence[Sequence[float]]) -> Matrix:
    """Multiply two matrices A (m x k) and B (k x n)."""
    if not a or not b or not a[0] or not b[0]:
        raise ValueError("Cannot multiply empty matrices")
    k_a = len(a[0])
    if len(b) != k_a:
        raise ValueError(f"Incompatible shapes: ({len(a)}x{k_a}) vs ({len(b)}x{len(b[0])})")
    cols_b = len(b[0])
    return [
        [sum(float(row[k]) * float(b[k][c]) for k in range(k_a)) for c in range(cols_b)]
        for row in a
    ]


def scaled_dot_product_attention(
    queries: Sequence[Sequence[float]],
    keys: Sequence[Sequence[float]],
    values: Sequence[Sequence[float]],
    *,
    causal_mask: bool = False,
) -> AttentionResult:
    """Compute Attention(Q, K, V) = softmax(Q K^T / sqrt(d_k)) V."""
    if not queries or not keys or not values:
        raise ValueError("Q, K, and V must be non-empty matrices")
    d_k = len(keys[0])
    if len(queries[0]) != d_k:
        raise ValueError("Q and K must share hidden dimension d_k")
    if len(keys) != len(values):
        raise ValueError("K and V must have the same sequence length")

    kt = transpose(keys)
    raw = matmul(queries, kt)
    scale = math.sqrt(float(d_k))

    scaled: Matrix = []
    weights: Matrix = []
    for row_idx, row in enumerate(raw):
        scaled_row: Vector = []
        for col_idx, val in enumerate(row):
            s = val / scale
            if causal_mask and col_idx > row_idx:
                s = -1e9
            scaled_row.append(round(s, 6))
        scaled.append(scaled_row)
        weights.append([round(w, 6) for w in softmax(scaled_row)])

    out = matmul(weights, values)
    rounded_out = [[round(v, 6) for v in row] for row in out]
    return AttentionResult(
        raw_scores=[[round(v, 6) for v in row] for row in raw],
        scaled_scores=scaled,
        attention_weights=weights,
        output=rounded_out,
    )


class BinaryLogisticClassifier:
    """Educational gradient-descent binary classifier for synthetic text/document triage."""

    def __init__(self, n_features: int, *, learning_rate: float = 0.25, l2_reg: float = 0.01):
        if n_features <= 0:
            raise ValueError("n_features must be positive")
        self.weights: Vector = [0.0] * n_features
        self.bias: float = 0.0
        self.learning_rate = learning_rate
        self.l2_reg = l2_reg
        self.loss_history: list[float] = []

    @staticmethod
    def _sigmoid(z: float) -> float:
        z = max(-30.0, min(30.0, z))
        return 1.0 / (1.0 + math.exp(-z))

    def predict_proba(self, features: Sequence[float]) -> float:
        """Predict positive-class probability in (0, 1)."""
        return self._sigmoid(dot_product(self.weights, features) + self.bias)

    def fit(self, samples: Sequence[Sequence[float]], labels: Sequence[int], *, epochs: int = 80) -> None:
        """Train classifier with batch gradient descent and record binary cross-entropy loss."""
        if not samples or len(samples) != len(labels):
            raise ValueError("samples and labels must be non-empty and equal length")
        n = float(len(samples))
        for _ in range(epochs):
            grad_w = [0.0] * len(self.weights)
            grad_b = 0.0
            total_loss = 0.0
            for x, y in zip(samples, labels, strict=True):
                p = self.predict_proba(x)
                err = p - float(y)
                for j, xj in enumerate(x):
                    grad_w[j] += err * float(xj)
                grad_b += err
                p_clamped = max(1e-12, min(1.0 - 1e-12, p))
                total_loss += -(
                    float(y) * math.log(p_clamped)
                    + (1.0 - float(y)) * math.log(1.0 - p_clamped)
                )
            for j in range(len(self.weights)):
                reg = self.l2_reg * self.weights[j]
                self.weights[j] -= self.learning_rate * ((grad_w[j] / n) + reg)
            self.bias -= self.learning_rate * (grad_b / n)
            self.loss_history.append(round(total_loss / n, 6))
