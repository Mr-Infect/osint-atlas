import sys, tempfile
from pathlib import Path
from osint_atlas.ai.workbench_ai import WorkbenchAIEngine
from osint_atlas.intel_db import IntelligenceDatabase
def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        db = IntelligenceDatabase(Path(td) / "ai.sqlite")
        db.create_case("CASE-AI8", "AI Research", "Spec")
        db.register_source("S1", "Reg", "gov", reliability="A", credibility="1")
        db.add_evidence(evidence_id="EV-801", case_id="CASE-AI8", source_id="S1", sha256="a"*64, byte_size=50, raw_excerpt="Meridian Ltd AS64512.")
        wb = WorkbenchAIEngine(db, repo_root=Path("."))
        res = wb.run_rag_query(case_id="CASE-AI8", query="AS64512")
        assert "EV-801" in res["cited_evidence_ids"]
        assert wb.audit_claims_payload(case_id="CASE-AI8", text="Meridian Ltd AS64512 [EV-801].")["passed"] is True
        assert wb.run_eval_dashboard()["total_tasks"] == 300
    print("AIINT-LAB-04 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
