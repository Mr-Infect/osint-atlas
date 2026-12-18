"""Integration & security regression tests for Report Engine and ATLAS Workbench UI/API."""

from __future__ import annotations

import http.server
import json
import threading
import urllib.error
import urllib.request
from pathlib import Path

from osint_atlas.evidence_cas import ContentAddressedEvidenceStore
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.report_engine import render_deterministic_report, validate_report_citations
from osint_atlas.workbench_server import create_workbench_handler, seed_workbench_demo


def test_report_citation_validator_and_xss_escaping() -> None:
    reg: dict[str, dict[str, object]] = {"EV-1": {"sha256": "a" * 64}}
    spec: dict[str, object] = {
        "title": "Demo Brief",
        "case_id": "C-1",
        "tlp": "TLP:GREEN",
        "bluf": "Baseline check.",
        "findings": [
            {
                "id": "F-1",
                "summary": "<script>alert('xss')</script>",
                "confidence": "high",
                "likelihood": "likely",
                "evidence_ids": ["EV-1"],
                "approved_by": "lead",
            }
        ],
    }
    audit = validate_report_citations(spec, reg)
    assert audit["valid"] is True

    html_out = render_deterministic_report(spec, fmt="html")
    assert "<script>" not in html_out
    assert "&lt;script&gt;" in html_out

    bad_audit = validate_report_citations(
        {"findings": [{"id": "F-2", "evidence_ids": ["EV-MISSING"]}]}, reg
    )
    assert bad_audit["valid"] is False
    assert "F-2->EV-MISSING" in bad_audit["missing_evidence_refs"]  # type: ignore[operator]


def test_workbench_server_api_12_views_xss_and_auth(tmp_path: Path) -> None:
    db = IntelligenceDatabase(tmp_path / "wb.sqlite")
    cas = ContentAddressedEvidenceStore(tmp_path / "cas")
    cid = seed_workbench_demo(db, cas)

    handler = create_workbench_handler(db, cas, auth_token="secret-tok-2026")
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        base = f"http://127.0.0.1:{port}"
        # Unauthorized request must return 401
        try:
            urllib.request.urlopen(f"{base}/api/health", timeout=3)
            raise AssertionError("Expected 401 Unauthorized")
        except urllib.error.HTTPError as exc:
            assert exc.code == 401

        hdrs = {"Authorization": "Bearer secret-tok-2026"}
        req = urllib.request.Request(f"{base}/openapi.json", headers=hdrs)
        spec = json.loads(urllib.request.urlopen(req, timeout=3).read().decode())
        assert "/api/findings" in spec["paths"]

        # Test POST /api/evidence XSS escaping & UI render across view
        post_req = urllib.request.Request(
            f"{base}/api/evidence",
            data=json.dumps(
                {
                    "evidence_id": "EV-XSS",
                    "case_id": cid,
                    "source_id": "SRC-CSIRT",
                    "text": "<script>alert(9)</script> evil-xss-check.test",
                }
            ).encode("utf-8"),
            headers={**hdrs, "Content-Type": "application/json"},
            method="POST",
        )
        post_res = json.loads(urllib.request.urlopen(post_req, timeout=3).read().decode())
        assert len(post_res["sha256"]) == 64

        ui_req = urllib.request.Request(f"{base}/?view=evidence&q=evil-xss-check", headers=hdrs)
        ui_html = urllib.request.urlopen(ui_req, timeout=3).read().decode("utf-8")
        assert "<script>alert(9)</script>" not in ui_html
        assert "&lt;script&gt;alert(9)&lt;/script&gt;" in ui_html

        # Test FTS5 API search + POST /api/reports deterministic generation
        rep_req = urllib.request.Request(
            f"{base}/api/reports",
            data=json.dumps({"case_id": cid, "format": "markdown"}).encode("utf-8"),
            headers={**hdrs, "Content-Type": "application/json"},
            method="POST",
        )
        rep_res = json.loads(urllib.request.urlopen(rep_req, timeout=3).read().decode())
        assert "Recycled 2022 claim refuted" in rep_res["rendered"]
    finally:
        srv.shutdown()
        srv.server_close()
