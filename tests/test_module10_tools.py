"""Unit and integration tests for Module 10 Dark Web & CTI Python utilities."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from osint_atlas.dw_actor_graph import build_actor_graph, export_actor_graphml
from osint_atlas.dw_advisory_ingest import ingest_advisory_feed
from osint_atlas.dw_blockchain_analyzer import analyze_blockchain_ledger, export_chain_graphml
from osint_atlas.dw_collector import collect_allowlisted
from osint_atlas.dw_dataset_gen import generate_dw_datasets
from osint_atlas.dw_deduplicator import deduplicate_intelligence_items
from osint_atlas.dw_forum_parser import analyze_forum_posts
from osint_atlas.dw_ioc_extractor import defang_ioc, extract_indicators
from osint_atlas.dw_monitor import run_monitoring_pipeline
from osint_atlas.dw_stix_engine import (
    build_indicator_bundle,
    ingest_stix_sqlite,
    validate_stix_bundle,
)


def test_dw_dataset_generator_and_advisory_xml(tmp_path: Path) -> None:
    counts = generate_dw_datasets(tmp_path, seed=2026)
    assert int(str(counts["forum_posts"])) >= 3
    assert (tmp_path / "synthetic_stix_bundle.json").is_file()

    adv = ingest_advisory_feed(tmp_path / "synthetic_advisories.json")
    assert int(str(adv["advisory_count"])) >= 2

    rss_path = tmp_path / "feed.xml"
    rss_path.write_text(
        "<rss><channel><item><title>CVE-2026-10042 Check</title>"
        "<description>Observe T1190 edge hardening.</description>"
        "<pubDate>2026-12-01T00:00:00Z</pubDate></item></channel></rss>",
        encoding="utf-8",
    )
    rss_res = ingest_advisory_feed(rss_path)
    assert rss_res["advisory_count"] == 1


def test_dw_collector_enforces_strict_allowlist(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="Blocked non-allowlisted host"):
        collect_allowlisted("https://example.org/disallowed")

    sample = tmp_path / "local.json"
    sample.write_text(json.dumps({"hits": ["riverwatch.test"]}), encoding="utf-8")
    res = collect_allowlisted(str(sample), query="riverwatch")
    assert int(str(res["byte_size"])) > 10
    assert res["match_count"] == 1


def test_dw_ioc_defang_warninglist_and_dedup() -> None:
    assert defang_ioc("https://c2.example.test") == "hxxps://c2[.]example[.]test"
    text = "IOCs: 198.51.100.7, 8.8.8.8, c2-mirror.test, cdn-edge.test, CVE-2026-5000, T1486"
    extracted = extract_indicators(text)
    assert any(x["defanged"] == "198[.]51[.]100[.]7" for x in extracted["ipv4"])  # type: ignore[attr-defined]
    assert "8.8.8.8" in extracted["warninglist_suppressed"]  # type: ignore[operator]
    assert "cdn-edge.test" in extracted["warninglist_suppressed"]  # type: ignore[operator]

    dedup = deduplicate_intelligence_items(
        [
            {"id": "1", "msg": "CVE-2026-5000 via c2-mirror.test"},
            {"id": "2", "msg": "Re-syndicated: c2-mirror.test CVE-2026-5000"},
        ]
    )
    assert dedup["unique_count"] == 1
    assert dedup["duplicates_suppressed"] == 1


def test_dw_forum_actor_graph_stix_chain_and_monitor(tmp_path: Path) -> None:
    generate_dw_datasets(tmp_path, seed=42)
    posts = json.loads((tmp_path / "synthetic_forum.json").read_text(encoding="utf-8"))["posts"]
    f_res = analyze_forum_posts(posts)
    assert len(f_res["sockpuppet_vouch_alerts"]) >= 1  # type: ignore[arg-type]

    graph = build_actor_graph(
        [
            {"name": "A1", "ttps": ["T1059"], "indicators": ["cdn-edge.test", "a1.test"]},
            {"name": "A2", "ttps": ["T1059"], "indicators": ["cdn-edge.test", "a2.test"]},
        ]
    )
    assert len(graph["actor_clusters"]) == 2  # type: ignore[arg-type]
    export_actor_graphml(graph, tmp_path / "actors.graphml")
    assert (tmp_path / "actors.graphml").is_file()

    bundle = build_indicator_bundle("a1.test", tlp="GREEN", confidence=75)
    assert validate_stix_bundle(bundle)["valid"] is True
    db = tmp_path / "cti.sqlite"
    assert int(str(ingest_stix_sqlite(bundle, db)["objects_stored"])) == 1
    full_bundle = json.loads((tmp_path / "synthetic_stix_bundle.json").read_text(encoding="utf-8"))
    assert int(str(ingest_stix_sqlite(full_bundle, db)["objects_stored"])) >= 5

    ledger = json.loads((tmp_path / "synthetic_blockchain.json").read_text(encoding="utf-8"))
    chain = analyze_blockchain_ledger(ledger)
    assert len(chain["coinjoin_cluster_breaks"]) >= 1  # type: ignore[arg-type]
    export_chain_graphml(chain, tmp_path / "chain.graphml")
    assert (tmp_path / "chain.graphml").is_file()

    mon = run_monitoring_pipeline(
        [str(tmp_path / "synthetic_advisories.json"), str(tmp_path / "synthetic_forum.json")],
        watch_domain="riverwatch",
    )
    assert mon["human_review_required"] is True
    assert len(mon["provenance"]) == 2  # type: ignore[arg-type]
