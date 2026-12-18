"""Verify LAB-AI-08."""
import sys
from osint_atlas.ai.reranking import evaluate_retrieval, LexicalOverlapReranker
from osint_atlas.ai.retrieval import RetrievedEvidence

def main() -> int:
    cands = [
        RetrievedEvidence("C1", "EV-1", "D1", "CASE-1", "General shipping notice without indicator.", 0.6, 0.2, 0.03, {}),
        RetrievedEvidence("C2", "EV-2", "D2", "CASE-1", "Pelagic Shipping AS64512 exact phrase indicator match.", 0.58, 0.9, 0.03, {}),
    ]
    reranked = LexicalOverlapReranker().rerank("AS64512 exact phrase", cands, top_k=2)
    assert reranked[0].candidate.chunk_id == "C2"
    metrics = evaluate_retrieval([r.candidate.evidence_id for r in reranked], {"EV-2"}, k=2)
    assert metrics.mrr == 1.0 and metrics.recall_at_k == 1.0 and metrics.ndcg_at_k == 1.0
    print("LAB-AI-08 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
