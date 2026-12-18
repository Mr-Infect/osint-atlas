"""Unit and integration tests for Module 04 Python utilities."""

from __future__ import annotations

import json
import threading
from pathlib import Path

import pytest

from osint_atlas.api_collector import collect_paginated_api
from osint_atlas.api_collector import main as collect_main
from osint_atlas.csv_cleaner import clean_csv_file
from osint_atlas.csv_cleaner import main as csv_main
from osint_atlas.evidence_hash import verify_hash_list
from osint_atlas.evidence_pipeline import run_evidence_pipeline
from osint_atlas.json_normalizer import extract_records, flatten_dict, write_normalized_records
from osint_atlas.json_normalizer import main as json_main
from osint_atlas.lab_http_server import create_lab_server
from osint_atlas.structured_extractor import extract_html_structure, extract_xml_records
from osint_atlas.structured_extractor import main as extract_main
from osint_atlas.timestamp_utils import main as time_main
from osint_atlas.timestamp_utils import normalize_timestamp_utc


def test_json_normalizer_flatten_and_export(tmp_path: Path) -> None:
    nested: dict[str, object] = {
        "id": "ENT-1",
        "meta": {"tier": 2, "tags": ["civic", "transit"]},
        "aliases": [{"name": "NWT"}],
    }
    flat = flatten_dict(nested)
    assert flat["meta.tier"] == 2
    assert flat["meta.tags"] == "civic; transit"

    payload = {"items": [nested]}
    recs = extract_records(payload, record_path="items")
    assert len(recs) == 1
    in_json = tmp_path / "in.json"
    out_csv = tmp_path / "out.csv"
    in_json.write_text(json.dumps(payload), encoding="utf-8")
    write_normalized_records(recs, tmp_path / "out.jsonl", fmt="jsonl")
    assert (tmp_path / "out.jsonl").is_file()
    rc_json = json_main(
        [str(in_json), "-o", str(out_csv), "--record-path", "items", "--format", "csv"]
    )
    assert rc_json == 0
    assert "meta.tier" in out_csv.read_text(encoding="utf-8")


def test_csv_cleaner_dedup_and_conflicts(tmp_path: Path) -> None:
    raw_csv = tmp_path / "raw.csv"
    clean_csv = tmp_path / "clean.csv"
    raw_csv.write_text(
        "entity_id,name,status\n"
        "E-1, Northwind  Transit ,active\n"
        "E-1,Northwind Transit,inactive\n"
        "E-2,Bluejay Harbor,N/A\n",
        encoding="utf-8",
    )
    rep = clean_csv_file(raw_csv, clean_csv, dedup_key="entity_id")
    assert rep.rows_read == 3
    assert rep.rows_written == 2
    assert rep.duplicates_collapsed == 1
    assert rep.conflicts_detected == 1
    rc_csv = csv_main([str(raw_csv), "-o", str(tmp_path / "cli.csv"), "--dedup-key", "entity_id"])
    assert rc_csv == 0


def test_timestamp_utils_formats_and_ambiguity() -> None:
    assert normalize_timestamp_utc("1700000000") == "2023-11-14T22:13:20Z"
    assert normalize_timestamp_utc("1700000000000") == "2023-11-14T22:13:20Z"
    assert normalize_timestamp_utc("2026-03-10T14:30:00+02:00") == "2026-03-10T12:30:00Z"
    assert normalize_timestamp_utc("04/05/2026", date_order="dmy") == "2026-05-04T00:00:00Z"
    assert normalize_timestamp_utc("04/05/2026", date_order="mdy") == "2026-04-05T00:00:00Z"
    assert normalize_timestamp_utc("Tue, 10 Mar 2026 12:30:00 GMT") == "2026-03-10T12:30:00Z"
    with pytest.raises(ValueError):
        normalize_timestamp_utc("04/05/2026")
    with pytest.raises(ValueError):
        normalize_timestamp_utc("")
    assert time_main(["2026-01-01T00:00:00Z"]) == 0


def test_structured_extractor_html_and_xml(tmp_path: Path) -> None:
    html_file = tmp_path / "page.html"
    html_file.write_text(
        "<html><head><title>Org</title>"
        '<meta name="author" content="OSINT Lab"/>'
        '<script type="application/ld+json">{"@type": "Organization", "name": "Apex"}</script>'
        "</head><body>"
        '<a href="https://example.org/docs">Docs</a>'
        "<table><tr><th>ID</th><th>Name</th></tr><tr><td>1</td><td>Apex</td></tr></table>"
        "</body></html>",
        encoding="utf-8",
    )
    res = extract_html_structure(html_file)
    assert res["title"] == "Org"
    assert res["links"] == ["https://example.org/docs"]
    assert res["meta"] == {"author": "OSINT Lab"}
    assert len(res["json_ld"]) == 1  # type: ignore[arg-type]
    assert res["tables"] == [[{"ID": "1", "Name": "Apex"}]]

    xml_file = tmp_path / "filings.xml"
    xml_file.write_text(
        '<filings><filing id="F1"><org>Apex</org></filing></filings>',
        encoding="utf-8",
    )
    recs = extract_xml_records(xml_file, item_tag="filing")
    assert recs == [{"@id": "F1", "org": "Apex"}]
    assert extract_main(["--json", "html", str(html_file)]) == 0
    assert extract_main(["xml", str(xml_file), "--tag", "filing"]) == 0


def test_api_collector_and_evidence_pipeline_local_server(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OSINT_TEST_TOKEN", "test-tok")
    server = create_lab_server(0, require_token="test-tok", simulate_429_once=True)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        # Dry run writes zero files and returns synthetic dry-run descriptor
        dry = collect_paginated_api(
            f"http://127.0.0.1:{port}/api/v1/records?limit=2",
            output_dir=tmp_path / "dry",
            dry_run=True,
        )
        assert len(dry) == 1 and dry[0].content_type == "dry-run"
        assert not (tmp_path / "dry").exists()

        # CLI authenticated collection with 429 retry
        rc = collect_main(
            [
                "--url",
                f"http://127.0.0.1:{port}/api/v1/records?limit=2",
                "-o",
                str(tmp_path / "col"),
                "--token-env",
                "OSINT_TEST_TOKEN",
                "--rps",
                "50",
            ]
        )
        assert rc == 0
        assert (tmp_path / "col" / "collection-log.json").is_file()

        summary = run_evidence_pipeline(
            case_id="CASE-TEST-PIPE",
            api_url=f"http://127.0.0.1:{port}/api/v1/records?limit=2",
            html_url=f"http://127.0.0.1:{port}/org",
            workspace=tmp_path / "pipe",
            auth_token="test-tok",
        )
        assert summary["raw_files_manifested"] == 3
        assert summary["normalized_record_count"] == 5
        ok, msgs = verify_hash_list(tmp_path / "pipe" / "raw" / "manifest.json")
        assert ok, f"Manifest verify failed: {msgs}"
    finally:
        server.shutdown()
        server.server_close()
