import sys, tempfile
from pathlib import Path
from osint_atlas.ai.workbench_ai import WorkbenchAIEngine
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.specializations.observatory import UndergroundObservatory
def main() -> int:
    obs = UndergroundObservatory(Path("specializations/DARKINT/datasets/small"))
    summary = obs.analyze_exposure_claims()
    assert summary["total_claims"] == 50
    with tempfile.TemporaryDirectory() as td:
        db = IntelligenceDatabase(Path(td) / "dw.sqlite")
        db.create_case("CASE-DW", "Observatory Integration", "Synthetic")
        db.register_source("SRC-DW", "Synthetic Observatory", "fixture", reliability="C", credibility="3", root_origin_id="SYN-ROOT")
        db.add_evidence(evidence_id="EV-DW-1", case_id="CASE-DW", source_id="SRC-DW", sha256="d"*64, byte_size=60, raw_excerpt="Recycled historical claim SYN-CLM-00004 matches 2022 archive.")
        wb = WorkbenchAIEngine(db)
        ag = wb.run_agents(case_id="CASE-DW", query="SYN-CLM-00004 recycled 2022")
        assert ag["critic_passed"] is True and ag["approval_status"] == "pending_human_approval"
    print("DARKINT-LAB-04 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
