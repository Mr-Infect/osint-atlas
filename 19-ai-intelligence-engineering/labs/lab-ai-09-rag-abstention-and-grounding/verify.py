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
    from osint_atlas.ai.ingestion import EvidenceIngestionPipeline
    from osint_atlas.ai.orchestration import EvidenceGroundedRAG
    from osint_atlas.ai.retrieval import HybridRetriever, LocalVectorStore
    with tempfile.TemporaryDirectory() as td:
        db = _seed_demo(Path(td))
        vs = LocalVectorStore(":memory:")
        EvidenceIngestionPipeline(vs).sync_from_intel_db(db, case_id="CASE-M19")
        rag = EvidenceGroundedRAG(HybridRetriever(vs, db=db))
        ans = rag.query(case_id="CASE-M19", question="pelagic-freight.example.org AS64512")
        assert "EV-101" in ans.cited_evidence_ids and ans.abstained is False
        empty = rag.query(case_id="CASE-EMPTY", question="Anything?")
        assert empty.abstained is True and empty.cited_evidence_ids == ()
        print("LAB-AI-09 VERIFIED PASS")
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
