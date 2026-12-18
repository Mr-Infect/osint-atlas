def _seed_demo(tmp_path):
    from osint_atlas.intel_db import IntelligenceDatabase
    db = IntelligenceDatabase(tmp_path / "intel.sqlite")
    with db.connect() as conn:
        conn.execute(
            "INSERT INTO cases VALUES ('CASE-M19', 'Pelagic Shipping Audit', 'Corp & Infra', '[\"Beneficial control\"]', 'active', '2026-12-01T00:00:00Z')"
        )
        conn.execute(
            "INSERT INTO cases VALUES ('CASE-OTHER', 'Restricted Other Case', 'Isolated', '[]', 'active', '2026-12-01T00:00:00Z')"
        )
        conn.execute(
            "INSERT INTO sources VALUES ('SRC-REG', 'Nordhaven Registry', 'registry', 'B', '2', 'ORIGIN-1', '2026-12-01T00:00:00Z')"
        )
        conn.execute(
            "INSERT INTO sources VALUES ('SRC-BLOG', 'Syndicated Maritime Blog', 'news', 'C', '3', 'ORIGIN-1', '2026-12-01T00:00:00Z')"
        )
        conn.execute(
            "INSERT INTO evidence_objects VALUES ('EV-101', 'CASE-M19', 'SRC-REG', 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 180, 'TLP:GREEN', '2026-12-01T01:00:00Z', 'Pelagic Shipping Ltd registered pelagic-freight.example.org via AS64512 on 2026-03-14. IPv4 198.51.100.42 resolved cleanly.')"
        )
        conn.execute(
            "INSERT INTO evidence_objects VALUES ('EV-102', 'CASE-M19', 'SRC-BLOG', 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 140, 'TLP:GREEN', '2026-12-02T01:00:00Z', 'Vanguard Charter Holding Ltd operates pier 7 warehouse at 203.0.113.10.')"
        )
        conn.execute(
            "INSERT INTO evidence_objects VALUES ('EV-999', 'CASE-OTHER', 'SRC-REG', 'cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc', 90, 'TLP:AMBER', '2026-12-02T02:00:00Z', 'Confidential other case payload do not leak.')"
        )
        conn.execute(
            "INSERT INTO entities VALUES ('ENT-1', 'CASE-M19', 'org', 'Pelagic Shipping Ltd', NULL, '{}')"
        )
        conn.execute(
            "INSERT INTO entities VALUES ('ENT-2', 'CASE-M19', 'domain', 'pelagic-freight.example.org', NULL, '{}')"
        )
        conn.execute(
            "INSERT INTO relationships VALUES ('REL-1', 'CASE-M19', 'ENT-1', 'ENT-2', 'registered', 'EV-101', 'high')"
        )
        conn.execute(
            "INSERT INTO hypotheses VALUES ('H-1', 'CASE-M19', 'Pelagic Shipping operates pelagic-freight.example.org', 0.0, 'active')"
        )
        conn.execute(
            "INSERT INTO events VALUES ('EVT-1', 'CASE-M19', '2026-03-14T00:00:00Z', '2026-03-14', 'Domain registration: pelagic-freight.example.org', 'EV-101')"
        )
        conn.commit()
    return db

def main() -> int:
    import tempfile, sys
    from pathlib import Path
    from osint_atlas.ai.tools import IntelligenceToolRegistry
    with tempfile.TemporaryDirectory() as td:
        db = _seed_demo(Path(td))
        reg = IntelligenceToolRegistry(db)
        assert len(reg.list_tools()) == 12
        blocked_case = reg.call_tool("search_evidence", {"query": "Confidential", "case_id": "CASE-OTHER"}, active_case_id="CASE-M19")
        assert blocked_case.ok is False and "isolation" in blocked_case.data["error"].lower()
        blocked_write = reg.call_tool("generate_report_draft", {}, active_case_id="CASE-M19", analyst_approved=False)
        assert blocked_write.ok is False
        ok_res = reg.call_tool("verify_evidence_integrity", {"evidence_id": "EV-101"}, active_case_id="CASE-M19")
        assert ok_res.ok is True
        print("LAB-AI-14 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
