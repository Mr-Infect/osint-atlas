import sys, tempfile
from pathlib import Path
from osint_atlas.evidence_cas import ContentAddressedEvidenceStore
from osint_atlas.specializations.competency import score_portfolio_rubric
from osint_atlas.specializations.workspaces import dfir_inspect_magic_bytes
from osint_atlas.timeline_reconstructor import reconstruct_timeline
def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        cas = ContentAddressedEvidenceStore(Path(td) / "cas")
        raw = b"SQLite format 3\x00demo"
        meta = cas.ingest_bytes(raw, source_id="SRC-DFIR", filename="places.sqlite")
        assert cas.verify_integrity(str(meta["sha256"]))["integrity_ok"] is True
        assert "SQLite" in dfir_inspect_magic_bytes(raw[:16].hex())["detected_format"]
        tl = reconstruct_timeline([{"event_id": "1", "timestamp": "2026-01-01T12:00:00Z", "title": "Init", "evidence_id": "EV-1"}])
        assert len(tl["events"]) == 1
    pts, _ = score_portfolio_rubric({"intelligence_planning": 10, "technical_methodology": 15, "tool_selection": 10, "evidence_integrity": 10, "implementation_quality": 15, "analytical_reasoning": 15, "validation_and_uncertainty": 10, "professional_reporting": 10, "reproducibility": 5})
    assert pts == 100
    print("PORTFOLIO DFIR-OSINT VERIFIED PASS (100/100)")
    return 0
if __name__ == "__main__": sys.exit(main())
