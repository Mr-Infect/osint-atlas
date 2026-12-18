"""Verify LAB-AI-05."""
import sys
from osint_atlas.ai.chunking import chunk_evidence_document

def main() -> int:
    text = (
        "Pelagic Shipping Ltd filed annual ownership statement at 198.51.100.42. "
        "Registry records identify AS64512. " * 6
    )
    chunks = chunk_evidence_document(
        doc_id="DOC-05", evidence_id="EV-05", case_id="CASE-05",
        text=text, max_chars=160, overlap_chars=30, deduplicate_exact=True,
    )
    assert len(chunks) >= 2
    assert all(c.evidence_id == "EV-05" and c.case_id == "CASE-05" and len(c.content_hash) == 64 for c in chunks)
    assert len({c.content_hash for c in chunks}) == len(chunks)
    print("LAB-AI-05 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
