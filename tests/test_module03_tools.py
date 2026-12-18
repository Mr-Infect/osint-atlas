"""Unit tests for Module 03 search, URL, RSS, archive, comparison, and citation utilities."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.archive_parser import parse_cdx_file, parse_warc_file
from osint_atlas.rss_collector import parse_feed_xml
from osint_atlas.search_comparator import compare_serps
from osint_atlas.search_query_builder import build_search_query
from osint_atlas.source_citation import audit_citations
from osint_atlas.url_normalizer import normalize_url


def test_query_builder_and_deprecated_warning() -> None:
    q = build_search_query(
        engine="google",
        site="example.org",
        filetype="pdf",
        any_terms=["audit", "compliance"],
        exclude=["careers"],
    )
    assert q.query == "site:example.org filetype:pdf (audit OR compliance) -careers"
    assert not q.warnings

    q_bad = build_search_query(engine="google", terms=["cache:example.org"])
    assert any("Deprecated" in w for w in q_bad.warnings)


def test_url_normalizer_unwraps_google_and_strips_utm() -> None:
    raw = (
        "https://www.google.com/url?q=HTTPS://Example.ORG:443/doc.pdf%3Futm_source%3Dx%26id%3D7#p2"
    )
    assert normalize_url(raw) == "https://example.org/doc.pdf?id=7"


def test_rss_deduplication() -> None:
    xml = """<?xml version="1.0"?>
    <rss version="2.0"><channel>
      <item><title>A</title><link>https://example.org/x?utm_source=1</link><description>d</description></item>
      <item><title>A</title><link>HTTPS://example.org:443/x</link><description>d</description></item>
    </channel></rss>"""
    items = parse_feed_xml(xml)
    assert len(items) == 1
    assert items[0].url == "https://example.org/x"


def test_archive_cdx_and_warc(tmp_path: Path) -> None:
    cdx = tmp_path / "cdx.json"
    cdx.write_text(
        json.dumps(
            [
                ["timestamp", "original", "statuscode", "mimetype", "digest"],
                ["20240101000000", "https://example.org/", "200", "text/html", "D1"],
                ["20250101000000", "https://example.org/", "404", "text/html", "D2"],
            ]
        ),
        encoding="utf-8",
    )
    summary = parse_cdx_file(cdx)
    assert summary.total_captures == 2
    assert summary.status_transitions == ["20240101000000:200", "20250101000000:404"]

    warc = tmp_path / "test.warc"
    warc.write_text(
        "WARC/1.1\nWARC-Type: response\nWARC-Target-URI: https://example.org/\n"
        "WARC-Date: 2024-01-01T00:00:00Z\nContent-Length: 2\n\nok\n",
        encoding="utf-8",
    )
    recs = parse_warc_file(warc)
    assert len(recs) == 1 and recs[0]["type"] == "response"


def test_search_comparator_and_citations(tmp_path: Path) -> None:
    s1 = tmp_path / "g.json"
    s2 = tmp_path / "b.json"
    s1.write_text(json.dumps({"engine": "g", "results": ["https://a.example/1"]}), encoding="utf-8")
    s2.write_text(
        json.dumps({"engine": "b", "results": ["https://a.example/1", "https://b.example/2"]}),
        encoding="utf-8",
    )
    comp = compare_serps([s1, s2])
    assert comp["total_unique_urls"] == 2
    assert comp["pairwise_jaccard_overlap"] == {"g_vs_b": 0.5}

    cites = tmp_path / "cites.json"
    cites.write_text(
        json.dumps(
            {
                "citations": [
                    {
                        "id": "C1",
                        "url": "https://a.example/1",
                        "admiralty": "F4",
                        "origin_id": "O1",
                    },
                    {
                        "id": "C2",
                        "url": "https://b.example/2",
                        "admiralty": "D4",
                        "origin_id": "O1",
                    },
                ]
            }
        ),
        encoding="utf-8",
    )
    rep = audit_citations(cites)
    assert rep["total_citations"] == 2
    assert rep["independent_origin_count"] == 1
