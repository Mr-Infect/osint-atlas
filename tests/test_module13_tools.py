"""Unit, security regression, and Phase 7 contract tests for Module 13 platform tools."""

from __future__ import annotations

import json
import tarfile
from pathlib import Path

import pytest

from osint_atlas.corpus_search import rank_documents_tfidf
from osint_atlas.evidence_cas import (
    ContentAddressedEvidenceStore,
    safe_extract_tar,
    safe_resolve_child,
)
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.intel_pipeline import run_deterministic_pipeline
from osint_atlas.intel_schema import normalize_to_unified_record, validate_intelligence_record
from osint_atlas.phase7_contracts import (
    AnalystApprovalGate,
    CitationValidator,
    DeterministicWorkbenchAdapter,
    DocumentRetriever,
)


def test_schema_validation_and_canonicalization() -> None:
    rec = normalize_to_unified_record(
        {
            "record_id": "R1",
            "record_type": "domain",
            "source_id": "src",
            "acquired_utc": "2026-12-01 10:00:00",
            "original_value": "  Sub.Example.TEST. ",
            "evidence_ref": "EV-1",
        }
    )
    assert rec["normalized_value"] == "sub.example.test"
    assert rec["original_value"] == "  Sub.Example.TEST. "

    bad = dict(rec)
    bad["evidence_ref"] = ""
    assert len(validate_intelligence_record(bad)) >= 1


def test_cas_storage_and_traversal_tar_security(tmp_path: Path) -> None:
    cas = ContentAddressedEvidenceStore(tmp_path / "cas")
    r1 = cas.ingest_bytes(b"hello evidence", source_id="s1", filename="../../evil.txt")
    r2 = cas.ingest_bytes(b"hello evidence", source_id="s2", filename="clean.txt")
    assert r1["deduplicated"] is False
    assert r2["deduplicated"] is True
    assert cas.verify_integrity(str(r1["sha256"]))["integrity_ok"] is True

    with pytest.raises(ValueError, match="Blocked path traversal"):
        safe_resolve_child(tmp_path, "../escape")

    evil_tar = tmp_path / "evil.tar"
    with tarfile.open(evil_tar, "w") as tf:
        info = tarfile.TarInfo("../pwned.txt")
        info.size = 4
        tf.addfile(info, fileobj=__import__("io").BytesIO(b"nope"))
    with pytest.raises(ValueError, match="Blocked path traversal"):
        safe_extract_tar(evil_tar, tmp_path / "extract")


def test_intel_db_fts5_merge_reversibility_and_phase7_contracts(tmp_path: Path) -> None:
    db = IntelligenceDatabase(tmp_path / "intel.sqlite")
    assert db.migrate() == []  # idempotent migration check
    db.create_case("C-1", "Test Case", "Localhost")
    db.register_source("S-1", "Feed One", "fixture")
    db.add_evidence(
        evidence_id="EV-1",
        case_id="C-1",
        source_id="S-1",
        sha256="b" * 64,
        byte_size=25,
        raw_excerpt="Observed malicious domain alpha-c2.test",
    )
    assert db.search_fts("alpha-c2.test", case_id="C-1")[0]["evidence_id"] == "EV-1"

    adapter = DeterministicWorkbenchAdapter(db)
    assert isinstance(adapter, DocumentRetriever)
    assert isinstance(adapter, CitationValidator)
    assert isinstance(adapter, AnalystApprovalGate)

    with pytest.raises(ValueError, match="Blocked uncited"):
        adapter.record_finding(
            assessment_id="A-BAD",
            case_id="C-1",
            summary="Uncited",
            confidence="low",
            likelihood="low",
            evidence_ids=["EV-MISSING"],
        )

    adapter.record_finding(
        assessment_id="A-OK",
        case_id="C-1",
        summary="Cited check",
        confidence="moderate",
        likelihood="moderate",
        evidence_ids=["EV-1"],
    )
    assert adapter.generate_structured_report("C-1")["approved_findings_count"] == 0
    adapter.approve_assessment("A-OK", reviewer="lead_analyst")
    assert adapter.generate_structured_report("C-1")["approved_findings_count"] == 1


def test_pipeline_and_tfidf_ranking(tmp_path: Path) -> None:
    fx = tmp_path / "in.json"
    fx.write_text(
        json.dumps(
            {
                "items": [
                    {"value": "Observed c2-mirror.test on 198.51.100.7", "title": "Primary"},
                    {"value": "Echo copy c2-mirror.test 198.51.100.7", "title": "Echo"},
                ]
            }
        ),
        encoding="utf-8",
    )
    res1 = run_deterministic_pipeline(
        case_id="C-PIPE", input_path=fx, cas_root=tmp_path / "cas", db_path=tmp_path / "db.sqlite"
    )
    res2 = run_deterministic_pipeline(
        case_id="C-PIPE", input_path=fx, cas_root=tmp_path / "cas", db_path=tmp_path / "db.sqlite"
    )
    assert res1["duplicates_suppressed"] == 1
    assert res2["cas_deduplicated"] is True

    hits = rank_documents_tfidf(
        [{"id": "1", "text": "alpha bravo"}, {"id": "2", "text": "charlie delta"}],
        "alpha",
    )
    assert hits[0]["doc_id"] == "1"
