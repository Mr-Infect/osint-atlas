"""Offline verification script for LAB-AI-01."""
import sys
from osint_atlas.ai.embeddings.math_ops import (
    BinaryLogisticClassifier,
    cosine_similarity,
    softmax,
)

def main() -> int:
    sim = cosine_similarity([3.0, 2.0, 0.0], [0.0, 1.0, 4.0])
    assert 0.12 <= sim <= 0.15, f"Unexpected similarity: {sim}"
    probs = softmax([1000.0, 999.0, 997.0])
    assert abs(sum(probs) - 1.0) < 1e-6 and probs[0] > probs[1] > probs[2]

    samples = [[3.0, 2.0, 0.0], [2.0, 3.0, 0.0], [0.0, 0.0, 3.0], [0.0, 1.0, 4.0]]
    labels = [1, 1, 0, 0]
    clf = BinaryLogisticClassifier(3, learning_rate=0.3)
    clf.fit(samples, labels, epochs=60)
    assert clf.loss_history[-1] < clf.loss_history[0]
    assert clf.predict_proba([3.0, 2.0, 0.0]) > 0.85
    assert clf.predict_proba([0.0, 0.0, 4.0]) < 0.15
    print("LAB-AI-01 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
