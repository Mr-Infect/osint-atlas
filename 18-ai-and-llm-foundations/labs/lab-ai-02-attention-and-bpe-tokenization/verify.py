"""Offline verification script for LAB-AI-02."""
import sys
from osint_atlas.ai.embeddings import (
    SimpleBPETokenizer,
    estimate_context_budget,
    scaled_dot_product_attention,
)

def main() -> int:
    q = [[2.0, 0.0, 0.0, 0.0], [1.0, 1.0, 0.0, 0.0]]
    k = [[2.0, 0.0, 0.0, 0.0], [0.0, 2.0, 0.0, 0.0]]
    v = [[10.0, 0.0], [0.0, 10.0]]
    causal = scaled_dot_product_attention(q, k, v, causal_mask=True)
    assert causal.attention_weights[0] == [1.0, 0.0]
    assert abs(causal.attention_weights[1][0] - 0.5) < 1e-4
    assert causal.output[1] == [5.0, 5.0]

    bpe = SimpleBPETokenizer()
    bpe.train("domain registry domain evidence registry manifest", num_merges=20)
    ids = bpe.encode("domain evidence")
    assert bpe.decode(ids) == "domain evidence"

    bud = estimate_context_budget(
        context_window=256,
        system_text="Policy system prompt",
        instruction_text="Summarize evidence",
        evidence_texts=["word " * 300],
        reserved_output_tokens=128,
    )
    assert bud.exceeds_window is True
    print("LAB-AI-02 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
