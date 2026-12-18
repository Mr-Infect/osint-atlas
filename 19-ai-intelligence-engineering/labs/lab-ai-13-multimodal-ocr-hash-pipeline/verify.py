"""Verify LAB-AI-13."""
import sys
from osint_atlas.ai.chunking import chunk_evidence_document

def main() -> int:
    simulated_ocr = "[OCR_FRAME=12 uncertain_digits=True] Registration IP 198.51.100.42 observed on pier sign."
    chunks = chunk_evidence_document(
        doc_id="OCR-FRAME-12", evidence_id="EV-IMG-12", case_id="CASE-M19",
        text=simulated_ocr, metadata={"modality": "ocr_frame", "requires_visual_check": True},
    )
    assert len(chunks) == 1 and chunks[0].metadata["requires_visual_check"] is True
    print("LAB-AI-13 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
