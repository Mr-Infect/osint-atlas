"""Verify LAB-AI-06."""
import sys
from osint_atlas.ai.ingestion import EvidenceIngestionPipeline
from osint_atlas.ai.retrieval import LocalVectorStore
from osint_atlas.ai.embeddings import DeterministicHashEmbedder

def main() -> int:
    vs = LocalVectorStore(":memory:")
    emb = DeterministicHashEmbedder()
    pipe = EvidenceIngestionPipeline(vs, embedder=emb)
    pipe.ingest_documents([{"doc_id": "D1", "evidence_id": "EV-A", "content": "Pelagic Shipping AS64512"}], case_id="CASE-A")
    pipe.ingest_documents([{"doc_id": "D2", "evidence_id": "EV-B", "content": "Pelagic Shipping secret unrelated case"}], case_id="CASE-B")
    hits = vs.search(emb.embed("Pelagic Shipping"), case_id="CASE-A", top_k=5)
    assert len(hits) == 1 and hits[0].evidence_id == "EV-A"
    print("LAB-AI-06 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
