#!/usr/bin/env python3
"""Setup script for CAP-P6-01 Integrated All-Source Intelligence Capstone."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from osint_atlas.ach_engine import evaluate_ach_matrix
from osint_atlas.corp_dd_report import adjudicate_sanctions_hits
from osint_atlas.dw_blockchain_analyzer import analyze_blockchain_ledger
from osint_atlas.evidence_cas import ContentAddressedEvidenceStore
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.intel_graph import analyze_intelligence_graph
from osint_atlas.phase7_contracts import DeterministicWorkbenchAdapter
from osint_atlas.report_engine import render_deterministic_report, validate_report_citations
from osint_atlas.source_eval import evaluate_sources
from osint_atlas.timeline_reconstructor import reconstruct_timeline

CAP_ID = "CAP-P6-01"
REPO_ROOT = Path(__file__).resolve().parents[3]
WORK_DIR = REPO_ROOT / "lab-work" / "capstone-phase-06-all-source-intelligence"


def main() -> int:
    shutil.rmtree(WORK_DIR, ignore_errors=True)
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    ds_path = REPO_ROOT / "16-capstone-investigations" / "capstone-phase-06-all-source-intelligence" / "datasets" / "all_source_bundle.json"
    b = json.loads(ds_path.read_text(encoding="utf-8"))

    # 1. CAS + SQLite FTS5 Ingestion
    cas = ContentAddressedEvidenceStore(WORK_DIR / "cas")
    db = IntelligenceDatabase(WORK_DIR / "cap_p6.sqlite")
    db.create_case(b["case_id"], b["target_org"], "Authorized Offline Capstone", pirs=b["pirs"])
    db.register_source("CAP-SRC-MAIN", "Bundled All-Source Feed", "fixture")
    c_res = cas.ingest_bytes(ds_path.read_bytes(), source_id="CAP-SRC-MAIN", filename="all_source_bundle.json")
    db.add_evidence(
        evidence_id="EV-CAP-1", case_id=b["case_id"], source_id="CAP-SRC-MAIN",
        sha256=str(c_res["sha256"]), byte_size=int(str(c_res["byte_size"])),
        raw_excerpt="Vanguard Civic Systems phishing block & recycled legacy_2021_post hash.",
        classification="TLP:AMBER",
    )
    db.add_evidence(
        evidence_id="EV-CAP-2", case_id=b["case_id"], source_id="CAP-SRC-MAIN",
        sha256=str(c_res["sha256"]), byte_size=int(str(c_res["byte_size"])),
        raw_excerpt="SOC SIEM clean + shared cdn-edge.test phish-van.test infrastructure.",
        classification="TLP:AMBER",
    )

    # 2. Analytical Engines
    src_res = evaluate_sources(b["sources"])
    ach_res = evaluate_ach_matrix(b["ach_case"])
    sanc_res = adjudicate_sanctions_hits(b["entities"], b["sanctions"])
    tl_res = reconstruct_timeline(b["timeline_events"])
    chain_res = analyze_blockchain_ledger(b["blockchain"])
    kg_res = analyze_intelligence_graph(b["knowledge_graph"]["nodes"], b["knowledge_graph"]["edges"])

    # 3. Phase 7 Adapter Findings + Citation Audit + Multi-Format Reporting
    adapter = DeterministicWorkbenchAdapter(db)
    adapter.record_finding(
        assessment_id="CAP-F1", case_id=b["case_id"],
        summary="Recycled 2021 claim refuted (`H1`); perimeter blocked opportunistic phish-van.test probe.",
        confidence="moderate", likelihood="unlikely", evidence_ids=["EV-CAP-1", "EV-CAP-2"],
    )
    adapter.approve_assessment("CAP-F1", reviewer="capstone_qa_lead")

    ev_reg = {"EV-CAP-1": {"sha256": c_res["sha256"]}, "EV-CAP-2": {"sha256": c_res["sha256"]}}
    rep_spec = {
        "title": "Vanguard Civic Systems All-Source Assessment",
        "case_id": b["case_id"], "tlp": "TLP:AMBER",
        "bluf": "Uncorroborated breach hype traced to 2021 legacy copy (Moderate Confidence).",
        "primary_domain": "phish-van.test",
        "findings": [{"id": "CAP-F1", "summary": "H1 verified.", "confidence": "moderate", "likelihood": "unlikely", "evidence_ids": ["EV-CAP-1", "EV-CAP-2"], "approved_by": "capstone_qa_lead"}],
        "gaps": ["External darknet private DMs remain unobserved."],
    }
    cit_audit = validate_report_citations(rep_spec, ev_reg)
    (WORK_DIR / "report.md").write_text(render_deterministic_report(rep_spec, fmt="markdown"), encoding="utf-8")
    (WORK_DIR / "report.html").write_text(render_deterministic_report(rep_spec, fmt="html"), encoding="utf-8")
    (WORK_DIR / "report.stix.json").write_text(render_deterministic_report(rep_spec, fmt="stix"), encoding="utf-8")

    summary = {
        "cas": c_res, "fts_hits": db.search_fts("phish-van.test", case_id=b["case_id"]),
        "sources": src_res, "ach": ach_res, "sanctions": sanc_res,
        "timeline": tl_res, "blockchain": chain_res, "kg": kg_res, "citation_audit": cit_audit,
    }
    (WORK_DIR / "cap_p6_01_full.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"[{CAP_ID}] Completed Integrated All-Source Workbench analysis at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
