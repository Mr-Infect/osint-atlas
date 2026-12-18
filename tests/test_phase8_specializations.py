"""Automated tests for Phase 8 Specializations, Skill Passport, DARKINT datasets, & Workbench."""

from __future__ import annotations

import json
import threading
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

from osint_atlas.evidence_cas import ContentAddressedEvidenceStore
from osint_atlas.exam_engine import load_question_banks, select_questions
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.specializations.competency import SPECIALIZATION_IDS, score_portfolio_rubric
from osint_atlas.specializations.darkint_gen import SCALE_PROFILES, generate_darkint_dataset
from osint_atlas.specializations.observatory import UndergroundObservatory, classify_exposure_claim
from osint_atlas.specializations.skill_passport import AtlasSkillPassport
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
from osint_atlas.workbench_server import create_workbench_handler, seed_workbench_demo


def test_ten_specializations_structure_and_gosi_separation() -> None:
    repo = Path(".")
    for sid in SPECIALIZATION_IDS:
        base = repo / "specializations" / sid
        assert (base / "README.md").is_file()
        assert (base / "COMPETENCY_MATRIX.md").is_file()
        assert (base / "CAREER_PATHWAY.md").is_file()
        assert (base / "TOOL_SELECTION_MATRIX.md").is_file()
        assert (base / "METHODOLOGY.md").is_file()
        assert (base / "ETHICS_AND_LEGAL.md").is_file()
        assert len(list((base / "lessons").glob("*.md"))) == 6
        assert len([d for d in (base / "labs").iterdir() if d.is_dir()]) == 4
        assert len(list((base / "case-studies").glob("*.md"))) == 2
        assert len(list((base / "sops").glob("sop-*.md"))) == 3
        assert (base / "portfolio-project" / "verify.py").is_file()

    all_qs = load_question_banks(repo)
    assert len(all_qs) == 1206
    gosi_only = select_questions(all_qs, gosi_only=True)
    assert len(gosi_only) == 756
    assert all(q.objective_id.startswith("GOSI-") for q in gosi_only)
    cti_qs = select_questions(all_qs, module_filter="SPEC-CTI")
    assert len(cti_qs) == 30


def test_skill_passport_and_portfolio_rubric(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        AtlasSkillPassport("user@example.com")  # Email PII blocked

    pp = AtlasSkillPassport("learner-08")
    pp.record_milestone(
        "CTI",
        lessons=[f"CTI-0{i}" for i in range(1, 7)],
        labs=[f"CTI-LAB-0{i}" for i in range(1, 5)],
        assessment_score_pct=92.0,
        portfolio_scores={
            "intelligence_planning": 10,
            "technical_methodology": 14,
            "tool_selection": 9,
            "evidence_integrity": 10,
            "implementation_quality": 14,
            "analytical_reasoning": 14,
            "validation_and_uncertainty": 9,
            "professional_reporting": 9,
            "reproducibility": 5,
        },
    )
    assert pp.tracks["CTI"].portfolio_total == 94
    assert pp.tracks["CTI"].competency_level == 5
    out_json = tmp_path / "passport.json"
    out_md = tmp_path / "passport.md"
    pp.export_json(out_json)
    md = pp.export_markdown(out_md)
    assert "NOT an accredited credential" in md
    assert json.loads(out_json.read_text())["specializations"]["CTI"]["competency_level"] == 5

    pts, band = score_portfolio_rubric(
        {
            "intelligence_planning": 5,
            "technical_methodology": 5,
            "tool_selection": 5,
            "evidence_integrity": 5,
            "implementation_quality": 5,
            "analytical_reasoning": 5,
            "validation_and_uncertainty": 5,
            "professional_reporting": 5,
            "reproducibility": 5,
        }
    )
    assert pts == 45 and "Insufficient" in band


def test_darkint_generator_and_observatory(tmp_path: Path) -> None:
    assert SCALE_PROFILES["large"]["posts"] == 100000
    summary = generate_darkint_dataset(tmp_path / "dw_s", scale="small", seed=123)
    assert summary.counts == {
        "accounts": 100,
        "posts": 1000,
        "ads": 100,
        "claims": 50,
        "transactions": 500,
    }
    obs = UndergroundObservatory(tmp_path / "dw_s")
    claims = obs.analyze_exposure_claims()
    assert claims["total_claims"] == 50
    assert claims["by_classification"]["recycled_historical"] == 10
    dups = obs.detect_duplicate_ads()
    assert dups["duplicate_clusters"] > 0
    hops = obs.trace_transaction_hops("bc1qsyn0001example", max_hops=2)
    assert "NOT wallet ownership" in hops["attribution_note"]
    assert (
        classify_exposure_claim(
            {"claim_id": "X", "fabricated_sample_contradiction": True}
        ).classification
        == "fabricated"
    )


def test_specialization_workspace_calculations_and_http(tmp_path: Path) -> None:
    assert len(list_specialization_workspaces_summary()) == 10
    assert (
        cti_match_sigma_and_score(
            [{"type": "domain", "value": "x.test"}], [{"query_name": "x.test"}]
        )["hit_count"]
        == 1
    )
    geo = geoint_transform_and_ndvi(
        lat1=0.0, lon1=0.0, lat2=0.0, lon2=1.0, nir_band=0.7, red_band=0.1, green_band=0.2
    )
    assert 110.0 <= geo["distance_km"] <= 112.0 and geo["ndvi"] == 0.75
    fin = finint_analyze_ratios_and_sanctions(
        current_assets=200,
        current_liabilities=100,
        total_debt=50,
        total_equity=100,
        net_income=20,
        revenue=200,
        candidate_name="Acme Co",
        watchlist=["Acme"],
    )
    assert fin["current_ratio"] == 2.0 and len(fin["potential_watchlist_hits"]) == 1
    assert "PDF" in dfir_inspect_magic_bytes("25504446")["detected_format"]
    assert (
        cyber_prioritize_vulnerability(
            cvss_base=9.0, epss_prob=0.9, in_cisa_kev=True, asset_criticality="critical"
        )["remediation_tier"]
        == "P1_IMMEDIATE"
    )
    assert (
        "witness@example.org"
        not in hrint_redact_sensitive_text("mail witness@example.org")["redacted_text"]
    )
    iq = techint_analyze_synthetic_iq(
        sample_rate_hz=1000.0, carrier_hz=250.0, amplitude=1.0, noise_std=0.05
    )
    assert iq["estimated_peak_hz"] == 250.0

    db = IntelligenceDatabase(tmp_path / "wb.sqlite")
    cas = ContentAddressedEvidenceStore(tmp_path / "cas")
    seed_workbench_demo(db, cas)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), create_workbench_handler(db, cas))
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        with urllib.request.urlopen(
            f"http://127.0.0.1:{port}/?view=specializations", timeout=5
        ) as r:
            assert r.status == 200 and b"Threat Intelligence Ops Center" in r.read()
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/specializations", timeout=5) as r:
            assert json.loads(r.read())["count"] == 10
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/specializations/techint/iq",
            data=json.dumps(
                {"sample_rate_hz": 1000.0, "carrier_hz": 250.0, "amplitude": 1.0, "noise_std": 0.05}
            ).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=5) as r:
            assert json.loads(r.read())["estimated_peak_hz"] == 250.0
    finally:
        srv.shutdown()
        srv.server_close()
