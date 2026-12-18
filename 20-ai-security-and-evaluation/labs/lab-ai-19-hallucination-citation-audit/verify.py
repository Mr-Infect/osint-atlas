"""Verify LAB-AI-19."""
import sys, tempfile
from pathlib import Path
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.ai.validation import audit_generated_claims

def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        db = IntelligenceDatabase(Path(td) / "intel.sqlite")
        with db.connect() as conn:
            conn.execute("INSERT INTO cases VALUES ('CASE-20', 'Audit Test', 'Sec', '[]', 'active', '2026-12-01T00:00:00Z')")
            conn.execute("INSERT INTO sources VALUES ('SRC-1', 'Registry', 'gov', 'A', '1', 'ORIG-1', '2026-12-01T00:00:00Z')")
            conn.execute("INSERT INTO evidence_objects VALUES ('EV-201', 'CASE-20', 'SRC-1', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 60, 'TLP:GREEN', '2026-12-01T00:00:00Z', 'Valid filing text.')")
            conn.commit()
        good = audit_generated_claims(db, case_id="CASE-20", generated_text="Registry confirms entity active [EV-201].")
        assert good.passed is True
        bad = audit_generated_claims(db, case_id="CASE-20", generated_text="Entity active [EV-201]. Secret owner invented [EV-999].")
        assert bad.passed is False and "EV-999" in bad.missing_evidence_ids
    print("LAB-AI-19 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
