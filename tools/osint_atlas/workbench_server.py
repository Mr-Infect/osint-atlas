"""ATLAS Intelligence Workbench — Localhost REST API, OpenAPI Spec & 12-View Web UI.

Deterministic intelligence workspace built over OSINT-ATLAS SQLite+FTS5 (`intel_db`),
SHA-256 CAS (`evidence_cas`), ACH (`ach_engine`), Knowledge Graph (`intel_graph`), Timeline
(`timeline_reconstructor`), and Jinja2 (`autoescape=True`). Binds cleanly to `127.0.0.1`
by default and enforces 1 MB request bounds, parameterized SQL, and optional bearer auth.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import http.server
import json
import sys
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from jinja2 import BaseLoader, Environment, select_autoescape

from osint_atlas.ach_engine import evaluate_ach_matrix
from osint_atlas.ai.workbench_ai import WorkbenchAIEngine
from osint_atlas.dw_ioc_extractor import extract_indicators
from osint_atlas.evidence_cas import ContentAddressedEvidenceStore
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.logging_utils import configure_logging
from osint_atlas.phase7_contracts import DeterministicWorkbenchAdapter
from osint_atlas.report_engine import render_deterministic_report
from osint_atlas.specializations.observatory import classify_exposure_claim
from osint_atlas.specializations.workspaces import (
    cti_match_sigma_and_score,
    cyber_prioritize_vulnerability,
    dfir_inspect_magic_bytes,
    finint_analyze_ratios_and_sanctions,
    geoint_transform_and_ndvi,
    hrint_redact_sensitive_text,
    list_specialization_workspaces_summary,
    techint_analyze_synthetic_iq,
)

MAX_REQUEST_BYTES = 1_048_576  # 1 MiB safety cap

WORKBENCH_UI_HTML = (
    "<!doctype html>\n"
    '<html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    "<title>ATLAS Intelligence Workbench</title>\n"
    "<style>\n"
    ":root{--bg:#0f172a;--card:#1e293b;--fg:#e2e8f0;--acc:#38bdf8;--bd:#334155}\n"
    "body{margin:0;font-family:system-ui,sans-serif;background:var(--bg);color:var(--fg)}\n"
    "header{background:#020617;border-bottom:1px solid var(--bd);padding:1rem 1.5rem;"
    "display:flex;justify-content:space-between;align-items:center}\n"
    "nav{display:flex;flex-wrap:wrap;gap:.4rem;padding:.75rem 1.5rem;background:#111827;"
    "border-bottom:1px solid var(--bd)}\n"
    "nav a{color:var(--fg);text-decoration:none;padding:.35rem .65rem;border-radius:6px;"
    "background:var(--card);font-size:.85rem}\n"
    "nav a:hover{background:#0369a1}\n"
    "main{max-width:1180px;margin:1.25rem auto;padding:0 1rem;display:grid;gap:1.25rem}\n"
    "section{background:var(--card);border:1px solid var(--bd);border-radius:10px;"
    "padding:1rem 1.25rem}\n"
    "table{width:100%;border-collapse:collapse;font-size:.9rem}\n"
    "th,td{border:1px solid var(--bd);padding:.45rem .6rem;text-align:left}\n"
    "th{background:#0f172a;color:var(--acc)}.empty{color:#94a3b8;font-style:italic}\n"
    "form{display:flex;gap:.5rem;margin-bottom:.75rem}\n"
    "input{padding:.45rem;border-radius:6px;border:1px solid var(--bd);"
    "background:#0f172a;color:var(--fg);flex:1}\n"
    "button{padding:.45rem .9rem;border:none;border-radius:6px;background:var(--acc);"
    "color:#020617;font-weight:700;cursor:pointer}\n"
    "</style></head><body>\n"
    "<header><strong>ATLAS Intelligence Workbench (Local Only)</strong>"
    "<span>Cases: {{ cases|length }} | Active View: {{ view }}</span></header>\n"
    "<nav>\n"
    '  <a href="/?view=overview">1. Cases Overview</a>'
    '<a href="/?view=requirements">2. PIRs &amp; Scope</a>\n'
    '  <a href="/?view=evidence">3. Evidence Explorer</a>'
    '<a href="/?view=sources">4. Source Registry</a>\n'
    '  <a href="/?view=entities">5. Entity Explorer</a>'
    '<a href="/?view=graph">6. Relationship Graph</a>\n'
    '  <a href="/?view=timeline">7. Event Timeline</a>'
    '<a href="/?view=indicators">8. Indicator Table</a>\n'
    '  <a href="/?view=ach">9. ACH Matrix</a>'
    '<a href="/?view=findings">10. Analytical Findings</a>\n'
    '  <a href="/?view=report">11. Report Builder</a>'
    '<a href="/?view=audit">12. Audit History</a>\n'
    '  <a href="/?view=ai_assistant">13. AI Assistant</a>'
    '<a href="/?view=ai_models">14. AI Models</a>\n'
    '  <a href="/?view=ai_ingestion">15. AI Chunks</a>'
    '<a href="/?view=ai_retrieval">16. AI Retrieval</a>\n'
    '  <a href="/?view=ai_citations">17. AI Citations</a>'
    '<a href="/?view=ai_semantic">18. AI Semantic</a>\n'
    '  <a href="/?view=ai_graphrag">19. GraphRAG</a>'
    '<a href="/?view=ai_agents">20. AI Agents</a>\n'
    '  <a href="/?view=ai_history">21. AI Traces</a>'
    '<a href="/?view=ai_approvals">22. Approvals</a>\n'
    '  <a href="/?view=ai_claims">23. Claim Audit</a>'
    '<a href="/?view=ai_editor">24. Draft Editor</a>\n'
    '  <a href="/?view=ai_eval">25. ATLAS-BENCH</a>'
    '<a href="/?view=ai_security">26. AI Security</a>\n'
    '  <a href="/?view=specializations">27. Specializations (10 Workspaces)</a>\n'
    "</nav>\n<main><section>\n"
    "  <h2>Search Evidence &amp; Indicators (FTS5)</h2>\n"
    '  <form method="get" action="/">'
    '<input type="hidden" name="view" value="evidence">'
    '<input type="text" name="q" value="{{ q }}" placeholder="Filter FTS5 index...">'
    '<button type="submit">Search</button></form>\n'
    "  {% if search_hits %}<p><strong>Search Matches:</strong> "
    "{{ search_hits|length }}</p>{% endif %}\n"
    "</section>\n<section>\n  <h2>{{ view_title }}</h2>\n  {% if rows %}\n"
    "  <table><thead><tr>{% for col in columns %}<th>{{ col }}</th>"
    "{% endfor %}</tr></thead>\n"
    "  <tbody>{% for row in rows %}<tr>{% for col in columns %}<td>{{ row[col] }}</td>"
    "{% endfor %}</tr>{% endfor %}</tbody></table>\n  {% else %}\n"
    '  <p class="empty">No records in this view yet. Run <code>--seed-demo</code> '
    "or POST to API.</p>\n  {% endif %}\n"
    "</section></main></body></html>\n"
)

OPENAPI_SPEC: dict[str, object] = {
    "openapi": "3.1.0",
    "info": {"title": "OSINT-ATLAS Intelligence Workbench API", "version": "1.0.0"},
    "paths": {
        "/api/health": {"get": {"summary": "Liveness & SQLite DB health"}},
        "/api/cases": {"get": {"summary": "List cases"}, "post": {"summary": "Create case"}},
        "/api/sources": {
            "get": {"summary": "List sources"},
            "post": {"summary": "Register source"},
        },
        "/api/evidence": {
            "get": {"summary": "List evidence"},
            "post": {"summary": "Ingest local evidence into CAS + DB"},
        },
        "/api/entities": {"get": {"summary": "List entities"}},
        "/api/relationships": {"get": {"summary": "List provenance relationships"}},
        "/api/timeline": {"get": {"summary": "List chronological UTC events"}},
        "/api/indicators": {"get": {"summary": "List extracted defanged indicators"}},
        "/api/ach": {
            "get": {"summary": "List hypotheses"},
            "post": {"summary": "Evaluate ACH matrix payload"},
        },
        "/api/findings": {
            "get": {"summary": "List assessments"},
            "post": {"summary": "Stage cited assessment"},
        },
        "/api/reports": {"get": {"summary": "Generate deterministic report JSON/Markdown"}},
        "/api/search": {"get": {"summary": "FTS5 BM25 search across case evidence"}},
        "/api/audit": {"get": {"summary": "Read immutable audit trail"}},
        "/api/ai/models": {
            "get": {"summary": "Inspect active AI model & local Ollama availability"}
        },
        "/api/ai/traces": {"get": {"summary": "Inspect local secret-redacted AI trace spans"}},
        "/api/ai/approvals": {"get": {"summary": "Inspect candidate edges & pending assessments"}},
        "/api/ai/claims": {"get": {"summary": "Inspect unsupported claim audit queue"}},
        "/api/ai/bench": {"get": {"summary": "Run deterministic ATLAS-INTEL-BENCH summary"}},
        "/api/ai/security-events": {"get": {"summary": "Inspect injection/SSRF security alerts"}},
        "/api/ai/ingest": {"post": {"summary": "Chunk & index evidence_objects for case_id"}},
        "/api/ai/rag": {"post": {"summary": "Run case-isolated Hybrid RAG Q&A"}},
        "/api/ai/graphrag": {"post": {"summary": "Run case-isolated GraphRAG query"}},
        "/api/ai/agents/run": {
            "post": {"summary": "Run bounded 8-agent investigation state machine"}
        },
        "/api/ai/audit-claims": {
            "post": {"summary": "Verify sentence-level EV-* citation integrity"}
        },
        "/api/ai/approvals/edge": {"post": {"summary": "Approve staged GraphRAG candidate edge"}},
        "/api/specializations": {
            "get": {"summary": "List 10 functional specialization workspaces"}
        },
        "/api/specializations/cti/sigma": {
            "post": {"summary": "Match synthetic logs against Sigma rules"}
        },
        "/api/specializations/darkint/classify": {
            "post": {"summary": "Classify synthetic DARKINT exposure claim"}
        },
        "/api/specializations/geoint/analyze": {
            "post": {"summary": "Compute WGS84 geodesic & NDVI/NDWI"}
        },
        "/api/specializations/finint/analyze": {
            "post": {"summary": "Calculate financial ratios & watchlist screen"}
        },
        "/api/specializations/dfir/magic": {
            "post": {"summary": "Identify file signature from magic bytes"}
        },
        "/api/specializations/cyber/prioritize": {
            "post": {"summary": "Score KEV + EPSS + CVSS priority"}
        },
        "/api/specializations/hrint/redact": {
            "post": {"summary": "Redact sensitive witness PII/coordinates"}
        },
        "/api/specializations/techint/iq": {
            "post": {"summary": "Analyze synthetic complex IQ FFT/SNR"}
        },
    },
}


def seed_workbench_demo(db: IntelligenceDatabase, cas: ContentAddressedEvidenceStore) -> str:
    """Populate realistic harmless synthetic all-source demo investigation cleanly."""
    cid = "CASE-DEMO-2026"
    db.create_case(
        cid,
        "Northbridge Cloud & Dark Web Triage Demo",
        "Strictly authorized synthetic demo fixtures (.test / RFC 5737)",
        pirs=[
            "PIR-1: Validate external extortion rumor authenticity",
            "PIR-2: Audit related test DNS & UTXO boundaries",
        ],
    )
    db.register_source(
        "SRC-CSIRT", "Northbridge Internal SOC", "telemetry", reliability="A", credibility="1"
    )
    db.register_source(
        "SRC-FORUM",
        "Darknet Forum Echo Mirror",
        "forum_fixture",
        reliability="D",
        credibility="4",
        root_origin_id="ANON-2022",
    )

    raw1 = b"SOC verified 198.51.100.44 beacon attempt blocked at perimeter; no 2026 DB exfil."
    raw2 = b"Anonymous post repeats old 2022 c2-mirror.test claim referencing CVE-2026-10042."
    c1 = cas.ingest_bytes(raw1, source_id="SRC-CSIRT", filename="soc_summary.txt")
    c2 = cas.ingest_bytes(raw2, source_id="SRC-FORUM", filename="forum_mirror.txt")

    db.add_evidence(
        evidence_id="EV-DEMO-01",
        case_id=cid,
        source_id="SRC-CSIRT",
        sha256=str(c1["sha256"]),
        byte_size=len(raw1),
        raw_excerpt=raw1.decode(),
    )
    db.add_evidence(
        evidence_id="EV-DEMO-02",
        case_id=cid,
        source_id="SRC-FORUM",
        sha256=str(c2["sha256"]),
        byte_size=len(raw2),
        raw_excerpt=raw2.decode(),
    )

    with db.connect() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO entities VALUES "
            "('ENT-ORG-1', ?, 'organization', 'Northbridge Corp', NULL, '{}')",
            (cid,),
        )
        conn.execute(
            "INSERT OR REPLACE INTO entities VALUES "
            "('ENT-DOM-1', ?, 'domain', 'c2-mirror.test', NULL, '{}')",
            (cid,),
        )
        conn.execute(
            "INSERT OR REPLACE INTO relationships VALUES "
            "('REL-1', ?, 'ENT-ORG-1', 'ENT-DOM-1', 'targeted_by_spoof', "
            "'EV-DEMO-02', 'moderate')",
            (cid,),
        )
        conn.execute(
            "INSERT OR REPLACE INTO events VALUES "
            "('EVT-1', ?, '2026-12-01T14:00:00Z', '2026-12-01T14:00:00Z', "
            "'Perimeter blocked 198.51.100.44 probe', 'EV-DEMO-01')",
            (cid,),
        )
        conn.execute(
            "INSERT OR REPLACE INTO hypotheses VALUES "
            "('H1', ?, 'Recycled legacy bluff + perimeter probe', 0.0, 'leading')",
            (cid,),
        )
        conn.execute(
            "INSERT OR REPLACE INTO hypotheses VALUES "
            "('H2', ?, 'Full internal ransomware encryption', 3.0, 'refuted')",
            (cid,),
        )
        extracted = extract_indicators(raw1.decode() + " " + raw2.decode())
        raw_ips = extracted.get("ipv4", [])
        if isinstance(raw_ips, list):
            for ind in raw_ips:
                if isinstance(ind, dict):
                    conn.execute(
                        "INSERT OR REPLACE INTO indicators VALUES "
                        "(?, ?, 'ipv4', ?, ?, 'EV-DEMO-01', 'high')",
                        (f"IND-{ind['raw']}", cid, ind["raw"], ind["defanged"]),
                    )
        conn.commit()
    adapter = DeterministicWorkbenchAdapter(db)
    adapter.record_finding(
        assessment_id="ASSESS-1",
        case_id=cid,
        summary="Recycled 2022 claim refuted by clean internal SOC checks.",
        confidence="moderate",
        likelihood="unlikely",
        evidence_ids=["EV-DEMO-01", "EV-DEMO-02"],
    )
    adapter.approve_assessment("ASSESS-1", reviewer="demo_lead")
    return cid


def create_workbench_handler(
    db: IntelligenceDatabase, cas: ContentAddressedEvidenceStore, *, auth_token: str | None = None
) -> type[http.server.BaseHTTPRequestHandler]:
    """Build parameterized, XSS-safe, bounded HTTP handler class for ATLAS Workbench."""
    adapter = DeterministicWorkbenchAdapter(db)
    ai_engine = WorkbenchAIEngine(db)
    jinja_env = Environment(
        loader=BaseLoader(),
        autoescape=select_autoescape(enabled_extensions=("html",), default_for_string=True),
    )
    tmpl = jinja_env.from_string(WORKBENCH_UI_HTML)

    class WorkbenchHandler(http.server.BaseHTTPRequestHandler):
        def _send_json(self, code: int, payload: object) -> None:
            raw = json.dumps(payload, indent=2).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def _check_auth(self) -> bool:
            if not auth_token:
                return True
            hdr = self.headers.get("Authorization", "")
            expected = f"Bearer {auth_token}"
            return hmac.compare_digest(hdr.encode("utf-8"), expected.encode("utf-8"))

        def _read_json_body(self) -> dict[str, object] | None:
            try:
                clen = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                self._send_json(400, {"error": "Invalid Content-Length"})
                return None
            if clen <= 0 or clen > MAX_REQUEST_BYTES:
                self._send_json(
                    413 if clen > MAX_REQUEST_BYTES else 400,
                    {"error": "Request body size rejected"},
                )
                return None
            try:
                body = json.loads(self.rfile.read(clen).decode("utf-8"))
                return body if isinstance(body, dict) else None
            except (UnicodeDecodeError, json.JSONDecodeError):
                self._send_json(400, {"error": "Malformed JSON payload"})
                return None

        def do_GET(self) -> None:
            if not self._check_auth():
                self._send_json(401, {"error": "Bearer authentication required"})
                return
            parsed = urlparse(self.path)
            qs = parse_qs(parsed.query)
            path = parsed.path

            if path == "/openapi.json":
                self._send_json(200, OPENAPI_SPEC)
                return
            if path == "/api/health":
                self._send_json(
                    200,
                    {
                        "status": "ok",
                        "db_path": str(db.db_path),
                        "utc": datetime.now(timezone.utc).isoformat(),
                    },
                )
                return
            if path == "/api/search":
                q = qs.get("q", [""])[0]
                cid = qs.get("case_id", [None])[0]
                self._send_json(200, {"query": q, "hits": db.search_fts(q, case_id=cid)})
                return
            if path.startswith("/api/evidence/") and path.endswith("/verify"):
                eid = path.split("/")[3]
                ev = adapter.get_evidence(eid)
                if not ev:
                    self._send_json(404, {"error": "Evidence not found"})
                    return
                self._send_json(200, cas.verify_integrity(str(ev["sha256"])))
                return
            if path == "/api/ai/models":
                self._send_json(200, ai_engine.get_models_status())
                return
            if path == "/api/ai/traces":
                from dataclasses import asdict

                self._send_json(200, {"traces": [asdict(s) for s in ai_engine.traces.spans]})
                return
            if path == "/api/ai/approvals":
                self._send_json(200, ai_engine.get_approvals_queue(qs.get("case_id", [None])[0]))
                return
            if path == "/api/ai/claims":
                self._send_json(200, {"claim_reviews": ai_engine.claim_reviews})
                return
            if path == "/api/ai/bench":
                self._send_json(200, ai_engine.run_eval_dashboard())
                return
            if path == "/api/ai/security-events":
                from dataclasses import asdict

                self._send_json(
                    200, {"security_events": [asdict(e) for e in ai_engine.security_events]}
                )
                return
            if path == "/api/specializations":
                items = list_specialization_workspaces_summary()
                self._send_json(200, {"workspaces": items, "count": len(items)})
                return

            api_tables: dict[str, str] = {
                "/api/cases": "SELECT * FROM cases ORDER BY created_utc DESC LIMIT 100",
                "/api/sources": "SELECT * FROM sources ORDER BY created_utc DESC LIMIT 100",
                "/api/evidence": (
                    "SELECT * FROM evidence_objects ORDER BY acquired_utc DESC LIMIT 100"
                ),
                "/api/entities": "SELECT * FROM entities ORDER BY entity_id LIMIT 100",
                "/api/relationships": "SELECT * FROM relationships ORDER BY rel_id LIMIT 100",
                "/api/timeline": "SELECT * FROM events ORDER BY utc_timestamp LIMIT 100",
                "/api/indicators": "SELECT * FROM indicators ORDER BY indicator_id LIMIT 100",
                "/api/ach": "SELECT * FROM hypotheses ORDER BY inconsistency_score LIMIT 100",
                "/api/findings": "SELECT * FROM assessments ORDER BY created_utc DESC LIMIT 100",
                "/api/reports": "SELECT * FROM reports ORDER BY created_utc DESC LIMIT 100",
                "/api/audit": "SELECT * FROM audit_events ORDER BY audit_id DESC LIMIT 100",
            }
            if path in api_tables:
                with db.connect() as conn:
                    rows = [dict(r) for r in conn.execute(api_tables[path]).fetchall()]
                self._send_json(200, {"items": rows, "count": len(rows)})
                return

            if path == "/":
                view = qs.get("view", ["overview"])[0]
                q = qs.get("q", [""])[0]
                view_queries: dict[str, tuple[str, str]] = {
                    "overview": (
                        "Cases Overview",
                        "SELECT case_id, title, status, created_utc FROM cases",
                    ),
                    "requirements": (
                        "Intelligence Requirements (PIRs & Scope)",
                        "SELECT case_id, scope, pirs_json FROM cases",
                    ),
                    "evidence": (
                        "Evidence Explorer",
                        "SELECT evidence_id, case_id, source_id, sha256, raw_excerpt "
                        "FROM evidence_objects",
                    ),
                    "sources": (
                        "Source Registry",
                        "SELECT source_id, name, reliability, credibility, root_origin_id "
                        "FROM sources",
                    ),
                    "entities": (
                        "Entity Explorer",
                        "SELECT entity_id, entity_type, canonical_name, merged_into_id "
                        "FROM entities",
                    ),
                    "graph": (
                        "Relationship Graph Edges",
                        "SELECT rel_id, source_entity_id, rel_type, target_entity_id, "
                        "evidence_id FROM relationships",
                    ),
                    "timeline": (
                        "Event Timeline (UTC)",
                        "SELECT event_id, utc_timestamp, original_timestamp, title, "
                        "evidence_id FROM events ORDER BY utc_timestamp",
                    ),
                    "indicators": (
                        "Indicator Table (Defanged)",
                        "SELECT indicator_id, ioc_type, defanged_value, evidence_id "
                        "FROM indicators",
                    ),
                    "ach": (
                        "ACH Matrix Hypotheses",
                        "SELECT hypothesis_id, title, inconsistency_score, status "
                        "FROM hypotheses ORDER BY inconsistency_score",
                    ),
                    "findings": (
                        "Analytical Findings & Approvals",
                        "SELECT assessment_id, summary, confidence, likelihood, approved_by "
                        "FROM assessments",
                    ),
                    "report": (
                        "Deterministic Reports",
                        "SELECT report_id, title, format, tlp, created_utc FROM reports",
                    ),
                    "audit": (
                        "Immutable Audit History",
                        "SELECT audit_id, case_id, actor, action, timestamp_utc "
                        "FROM audit_events ORDER BY audit_id DESC LIMIT 50",
                    ),
                }
                ai_res = ai_engine.view_rows(view)
                search_hits = db.search_fts(q) if q else []
                with db.connect() as conn:
                    cases = [dict(r) for r in conn.execute("SELECT case_id FROM cases").fetchall()]
                    if view == "specializations":
                        vtitle = "27. Specialization Workspaces (10 Tracks)"
                        rows = list_specialization_workspaces_summary()
                    elif ai_res is not None:
                        vtitle, rows = ai_res
                    else:
                        vtitle, sql = view_queries.get(view, view_queries["overview"])
                        rows = [dict(r) for r in conn.execute(sql).fetchall()]
                cols = list(rows[0].keys()) if rows else []
                html_body = tmpl.render(
                    cases=cases,
                    view=view,
                    view_title=vtitle,
                    rows=rows,
                    columns=cols,
                    q=q,
                    search_hits=search_hits,
                ).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Security-Policy", "default-src 'self' 'unsafe-inline'")
                self.send_header("Content-Length", str(len(html_body)))
                self.end_headers()
                self.wfile.write(html_body)
                return

            self._send_json(404, {"error": f"Unknown endpoint: {path}"})

        def do_POST(self) -> None:
            if not self._check_auth():
                self._send_json(401, {"error": "Bearer authentication required"})
                return
            body = self._read_json_body()
            if body is None:
                return
            path = urlparse(self.path).path
            try:
                if path == "/api/cases":
                    raw_pirs = body.get("pirs", [])
                    pirs = [str(p) for p in raw_pirs] if isinstance(raw_pirs, list) else []
                    db.create_case(
                        str(body["case_id"]),
                        str(body["title"]),
                        str(body.get("scope", "Local")),
                        pirs=pirs,
                    )
                    self._send_json(201, {"created": body["case_id"]})
                    return
                if path == "/api/sources":
                    db.register_source(
                        str(body["source_id"]),
                        str(body["name"]),
                        str(body.get("source_type", "local")),
                        reliability=str(body.get("reliability", "C")),
                        credibility=str(body.get("credibility", "3")),
                    )
                    self._send_json(201, {"created": body["source_id"]})
                    return
                if path == "/api/evidence":
                    txt = str(body["text"])
                    c_res = cas.ingest_bytes(
                        txt.encode("utf-8"),
                        source_id=str(body["source_id"]),
                        filename="api_upload.txt",
                    )
                    db.add_evidence(
                        evidence_id=str(body["evidence_id"]),
                        case_id=str(body["case_id"]),
                        source_id=str(body["source_id"]),
                        sha256=str(c_res["sha256"]),
                        byte_size=int(str(c_res["byte_size"])),
                        raw_excerpt=txt,
                    )
                    self._send_json(
                        201,
                        {"evidence_id": body["evidence_id"], "sha256": c_res["sha256"]},
                    )
                    return
                if path == "/api/ach":
                    self._send_json(200, evaluate_ach_matrix(body))
                    return
                if path == "/api/findings":
                    raw_eids = body.get("evidence_ids", [])
                    eids = [str(x) for x in raw_eids] if isinstance(raw_eids, list) else []
                    res = adapter.record_finding(
                        assessment_id=str(body["assessment_id"]),
                        case_id=str(body["case_id"]),
                        summary=str(body["summary"]),
                        confidence=str(body.get("confidence", "moderate")),
                        likelihood=str(body.get("likelihood", "even")),
                        evidence_ids=eids,
                    )
                    self._send_json(201, res)
                    return
                if path.startswith("/api/findings/") and path.endswith("/approve"):
                    aid = path.split("/")[3]
                    self._send_json(
                        200,
                        adapter.approve_assessment(aid, reviewer=str(body["reviewer"])),
                    )
                    return
                if path == "/api/reports":
                    cid = str(body["case_id"])
                    rep_data = adapter.generate_structured_report(
                        cid, tlp=str(body.get("tlp", "TLP:GREEN"))
                    )
                    fmt = str(body.get("format", "markdown"))
                    raw_app = rep_data.get("approved_findings", [])
                    app_list = raw_app if isinstance(raw_app, list) else []
                    findings_ctx = [
                        {
                            "id": f["assessment_id"],
                            "summary": f["summary"],
                            "confidence": f["confidence"],
                            "likelihood": f["likelihood"],
                            "evidence_ids": [f["cited_evidence_json"]],
                        }
                        for f in app_list
                        if isinstance(f, dict)
                    ]
                    rep_spec: dict[str, object] = {
                        "title": rep_data["title"],
                        "case_id": cid,
                        "tlp": rep_data["tlp"],
                        "bluf": str(
                            body.get("bluf", "Deterministic structured report from approved data.")
                        ),
                        "findings": findings_ctx,
                    }
                    rendered = render_deterministic_report(rep_spec, fmt=fmt)
                    rid = hashlib.sha256(f"{cid}:{fmt}:{rendered[:64]}".encode()).hexdigest()[:12]
                    with db.connect() as conn:
                        conn.execute(
                            "INSERT OR REPLACE INTO reports VALUES (?, ?, ?, ?, ?, ?, ?)",
                            (
                                f"REP-{rid}",
                                cid,
                                str(rep_data["title"]),
                                fmt,
                                str(rep_data["tlp"]),
                                rendered,
                                datetime.now(timezone.utc).isoformat(),
                            ),
                        )
                        conn.commit()
                    self._send_json(201, {"report_id": f"REP-{rid}", "rendered": rendered})
                    return
                if path == "/api/ai/ingest":
                    self._send_json(200, ai_engine.ingest_case(str(body["case_id"])))
                    return
                if path == "/api/ai/rag":
                    self._send_json(
                        200,
                        ai_engine.run_rag_query(
                            case_id=str(body["case_id"]),
                            query=str(body["query"]),
                            top_k=int(str(body.get("top_k", 5))),
                        ),
                    )
                    return
                if path == "/api/ai/graphrag":
                    self._send_json(
                        200,
                        ai_engine.run_graphrag_query(
                            case_id=str(body["case_id"]),
                            query=str(body["query"]),
                            hops=int(str(body.get("hops", 2))),
                        ),
                    )
                    return
                if path == "/api/ai/agents/run":
                    self._send_json(
                        200,
                        ai_engine.run_agents(
                            case_id=str(body["case_id"]),
                            query=str(body["query"]),
                        ),
                    )
                    return
                if path == "/api/ai/audit-claims":
                    self._send_json(
                        200,
                        ai_engine.audit_claims_payload(
                            case_id=str(body["case_id"]),
                            text=str(body["text"]),
                        ),
                    )
                    return
                if path == "/api/ai/approvals/edge":
                    res = ai_engine.graphrag.approve_candidate_edge(
                        str(body["candidate_id"]),
                        reviewer=str(body["reviewer"]),
                        source_entity_id=str(body["source_entity_id"]),
                        target_entity_id=str(body["target_entity_id"]),
                    )
                    self._send_json(200, res)
                    return
                if path == "/api/specializations/cti/sigma":
                    raw_ind = body.get("indicators", [])
                    raw_logs = body.get("logs", [])
                    ind_l = raw_ind if isinstance(raw_ind, list) else []
                    log_l = raw_logs if isinstance(raw_logs, list) else []
                    self._send_json(200, cti_match_sigma_and_score(ind_l, log_l))
                    return
                if path == "/api/specializations/darkint/classify":
                    self._send_json(200, classify_exposure_claim(body).__dict__)
                    return
                if path == "/api/specializations/geoint/analyze":
                    self._send_json(
                        200,
                        geoint_transform_and_ndvi(
                            lat1=float(str(body["lat1"])),
                            lon1=float(str(body["lon1"])),
                            lat2=float(str(body["lat2"])),
                            lon2=float(str(body["lon2"])),
                            nir_band=float(str(body["nir_band"])),
                            red_band=float(str(body["red_band"])),
                            green_band=float(str(body["green_band"])),
                        ),
                    )
                    return
                if path == "/api/specializations/finint/analyze":
                    raw_wl = body.get("watchlist", [])
                    wl = [str(w) for w in raw_wl] if isinstance(raw_wl, list) else []
                    self._send_json(
                        200,
                        finint_analyze_ratios_and_sanctions(
                            current_assets=float(str(body["current_assets"])),
                            current_liabilities=float(str(body["current_liabilities"])),
                            total_debt=float(str(body["total_debt"])),
                            total_equity=float(str(body["total_equity"])),
                            net_income=float(str(body["net_income"])),
                            revenue=float(str(body["revenue"])),
                            candidate_name=str(body["candidate_name"]),
                            watchlist=wl,
                        ),
                    )
                    return
                if path == "/api/specializations/dfir/magic":
                    self._send_json(200, dfir_inspect_magic_bytes(str(body["hex_prefix"])))
                    return
                if path == "/api/specializations/cyber/prioritize":
                    self._send_json(
                        200,
                        cyber_prioritize_vulnerability(
                            cvss_base=float(str(body["cvss_base"])),
                            epss_prob=float(str(body["epss_prob"])),
                            in_cisa_kev=bool(body["in_cisa_kev"]),
                            asset_criticality=str(body.get("asset_criticality", "medium")),
                        ),
                    )
                    return
                if path == "/api/specializations/hrint/redact":
                    self._send_json(200, hrint_redact_sensitive_text(str(body["text"])))
                    return
                if path == "/api/specializations/techint/iq":
                    self._send_json(
                        200,
                        techint_analyze_synthetic_iq(
                            sample_rate_hz=float(str(body["sample_rate_hz"])),
                            carrier_hz=float(str(body["carrier_hz"])),
                            amplitude=float(str(body["amplitude"])),
                            noise_std=float(str(body["noise_std"])),
                        ),
                    )
                    return
                self._send_json(404, {"error": f"Unknown POST path: {path}"})
            except (KeyError, ValueError, TypeError) as exc:
                self._send_json(400, {"error": str(exc)})

        def log_message(self, format: str, *args: object) -> None:
            return

    return WorkbenchHandler


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-workbench."""
    p = argparse.ArgumentParser(
        prog="osint-workbench",
        description="Start local ATLAS Intelligence Workbench HTTP API & 12-View UI (127.0.0.1).",
    )
    p.add_argument(
        "--host", default="127.0.0.1", help="Bind address (defaults cleanly to 127.0.0.1)"
    )
    p.add_argument("--port", type=int, default=8765, help="Port number (0 = ephemeral)")
    p.add_argument("--db", default="lab-work/workbench.sqlite")
    p.add_argument("--cas", default="lab-work/workbench-cas")
    p.add_argument("--auth-token", default=None, help="Required if binding non-localhost interface")
    p.add_argument("--seed-demo", action="store_true", help="Populate realistic offline demo case")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-workbench."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    if args.host not in ("127.0.0.1", "localhost", "::1") and not args.auth_token:
        logger.error("Refusing non-localhost bind without --auth-token.")
        return 2
    db = IntelligenceDatabase(Path(args.db))
    cas = ContentAddressedEvidenceStore(Path(args.cas))
    if args.seed_demo:
        seed_workbench_demo(db, cas)
    handler = create_workbench_handler(db, cas, auth_token=args.auth_token)
    srv = http.server.ThreadingHTTPServer((args.host, int(args.port)), handler)
    print(f"ATLAS Workbench listening at http://{args.host}:{srv.server_address[1]}/")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.shutdown()
        srv.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
