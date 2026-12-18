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
    from osint_atlas.ai.mcp import AtlasMCPServer
    from osint_atlas.ai.tools import IntelligenceToolRegistry
    with tempfile.TemporaryDirectory() as td:
        db = _seed_demo(Path(td))
        reg = IntelligenceToolRegistry(db)
        srv = AtlasMCPServer(reg, active_case_id="CASE-M19", read_only_mode=True)
        init = srv.handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        assert init["result"]["activeCaseScope"] == "CASE-M19"
        tools = srv.handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        assert len(tools["result"]["tools"]) == 12
        cross = srv.handle_request({"jsonrpc": "2.0", "id": 3, "method": "resources/read", "params": {"uri": "atlas://case/CASE-OTHER/evidence/EV-999"}})
        assert "error" in cross
        assert len(srv.audit_events) == 3
        print("LAB-AI-15 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
