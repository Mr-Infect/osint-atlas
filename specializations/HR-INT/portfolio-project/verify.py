import sys, tempfile
from pathlib import Path
from osint_atlas.evidence_cas import ContentAddressedEvidenceStore
from osint_atlas.specializations.competency import score_portfolio_rubric
from osint_atlas.specializations.workspaces import hrint_redact_sensitive_text
def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        cas = ContentAddressedEvidenceStore(Path(td) / "obs")
        meta = cas.ingest_bytes(b"Incident bridge log EV-H1", source_id="SRC-HR", filename="bridge.txt")
        assert cas.verify_integrity(str(meta["sha256"]))["integrity_ok"] is True
    red = hrint_redact_sensitive_text("Contact aid@example.org at 48.12345, 11.54321.")
    assert "aid@example.org" not in red["redacted_text"] and "48.12345" not in red["redacted_text"]
    pts, _ = score_portfolio_rubric({"intelligence_planning": 10, "technical_methodology": 15, "tool_selection": 10, "evidence_integrity": 10, "implementation_quality": 15, "analytical_reasoning": 15, "validation_and_uncertainty": 10, "professional_reporting": 10, "reproducibility": 5})
    assert pts == 100
    print("PORTFOLIO HR-INT VERIFIED PASS (100/100)")
    return 0
if __name__ == "__main__": sys.exit(main())
