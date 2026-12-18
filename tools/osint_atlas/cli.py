"""Unified CLI entry point for OSINT-ATLAS utilities.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from osint_atlas import (
    __version__,
    ach_engine,
    api_collector,
    archive_parser,
    asn_prefix_analyzer,
    bayesian_analyzer,
    corp_dd_report,
    corp_ownership_graph,
    corp_record_normalizer,
    corpus_search,
    csv_cleaner,
    ct_analyzer,
    curriculum_validator,
    dns_analyzer,
    dns_log_analyzer,
    dw_actor_graph,
    dw_advisory_ingest,
    dw_blockchain_analyzer,
    dw_collector,
    dw_dataset_gen,
    dw_deduplicator,
    dw_forum_parser,
    dw_ioc_extractor,
    dw_monitor,
    dw_stix_engine,
    email_forensics,
    entity_resolver,
    evidence_cas,
    evidence_hash,
    evidence_pipeline,
    exam_engine,
    exposure_server,
    fft_spectrum_analyzer,
    file_metadata,
    financial_analyzer,
    geo_coords,
    geojson_validator,
    http_analyzer,
    identity_dataset_gen,
    image_dup_detector,
    image_metadata,
    infra_graph,
    infra_timeline,
    intel_db,
    intel_graph,
    intel_pipeline,
    intel_schema,
    iq_sigmf_analyzer,
    json_normalizer,
    linkage_evaluator,
    manifest_gen,
    metadata_redactor,
    narrative_analyzer,
    ocr_pipeline,
    opsec_checklist,
    perceptual_hash,
    raster_analyzer,
    rdap_processor,
    report_engine,
    rf_waveform_gen,
    rss_collector,
    search_comparator,
    search_query_builder,
    social_dataset_gen,
    social_graph_analyzer,
    source_citation,
    source_eval,
    structured_extractor,
    temporal_analyzer,
    timeline_reconstructor,
    timestamp_utils,
    url_normalizer,
    video_inspector,
    wireless_pcap_analyzer,
    workbench_server,
    x509_inspector,
)


def main(argv: Sequence[str] | None = None) -> int:
    """Dispatch subcommands to individual OSINT-ATLAS tools."""
    parser = argparse.ArgumentParser(
        prog="osint-atlas",
        description="OSINT-ATLAS local investigation, evidence, and assessment CLI.",
    )
    parser.add_argument("--version", action="version", version=f"osint-atlas {__version__}")
    sub = parser.add_subparsers(dest="tool", required=True)
    sub.add_parser("hash", help="Compute or verify SHA-256/SHA-512/BLAKE2b evidence hashes")
    sub.add_parser("meta", help="Extract safe local structural and filesystem metadata")
    sub.add_parser("manifest", help="Generate or verify evidence chain-of-custody manifests")
    sub.add_parser("validate", help="Validate curriculum alignment and assessment banks")
    sub.add_parser("exam", help="Run practice quizzes and mock certification exams")
    sub.add_parser("headers", help="Analyze HTTP headers for attribution and tracking risks")
    sub.add_parser("exposure-server", help="Start 127.0.0.1 local browser exposure lab server")
    sub.add_parser("redact", help="Strip PNG/JPEG metadata into a clean output copy")
    sub.add_parser("opsec", help="Generate threat-modeled pre-investigation OPSEC checklists")
    sub.add_parser("dnslog", help="Analyze sanitized DNS logs for leaks and canary queries")
    sub.add_parser("query", help="Build and validate search engine queries")
    sub.add_parser("url", help="Canonicalize URLs and strip tracking parameters")
    sub.add_parser("rss", help="Collect and deduplicate RSS/Atom feeds")
    sub.add_parser("archive", help="Parse CDX, CDXJ, and WARC archive metadata")
    sub.add_parser("search-compare", help="Compare multi-engine SERP overlap and unique hits")
    sub.add_parser("cite", help="Audit source citations and detect circular reporting")
    sub.add_parser("collect", help="Collect paginated HTTP/REST APIs with rate limits and retries")
    sub.add_parser("json-norm", help="Flatten nested JSON/JSONL records into CSV or JSONL")
    sub.add_parser("csv-clean", help="Clean CSV encoding/nulls and audit duplicate conflicts")
    sub.add_parser("time", help="Normalize heterogeneous timestamps to ISO 8601 UTC")
    sub.add_parser("extract", help="Extract structured HTML tables/JSON-LD or XML records")
    sub.add_parser("pipeline", help="Run full ELT evidence collection and SQLite load")
    sub.add_parser("id-gen", help="Generate deterministic synthetic identity datasets")
    sub.add_parser("resolve", help="Run explainable entity resolution and record linkage")
    sub.add_parser(
        "eval-linkage", help="Evaluate entity-resolution predictions against ground truth"
    )
    sub.add_parser("soc-gen", help="Generate deterministic synthetic social media ecosystems")
    sub.add_parser("graph", help="Analyze social network centrality, components, and GraphML")
    sub.add_parser("temporal", help="Analyze UTC posting timelines, bursts, and synchronization")
    sub.add_parser("narrative", help="Analyze TF-IDF templates, hashtags, and lexicon sentiment")
    sub.add_parser(
        "img-meta", help="Inspect binary image headers, EXIF/XMP/IFD1, and contradictions"
    )
    sub.add_parser("phash", help="Compute SHA-256, aHash, dHash, and 2D-DCT pHash")
    sub.add_parser("img-dup", help="Compare image directories via perceptual Hamming thresholds")
    sub.add_parser("video", help="Inspect video/audio streams and extract hashed keyframes")
    sub.add_parser("ocr", help="Run Tesseract OCR extraction and CER/WER transcript checks")
    sub.add_parser("coord", help="Convert DMS/DD/UTM/3857 and compute Haversine distance")
    sub.add_parser("geojson", help="Validate RFC 7946 GeoJSON geometries and export SVG")
    sub.add_parser("raster", help="Compute multispectral NDVI and Delta NDVI change metrics")
    sub.add_parser("dns", help="Analyze DNS records, CNAMEs, TTL, DNSSEC, or run dig cleanly")
    sub.add_parser("rdap", help="Parse RDAP domain and RIR IP allocation JSON records")
    sub.add_parser("x509", help="Inspect X.509 PEM metadata and verify CA trust chains")
    sub.add_parser("ct", help="Deduplicate CT logs and flag multi-tenant SAN certificates")
    sub.add_parser("eml", help="Inspect .eml Received hops and SPF/DKIM/DMARC alignment")
    sub.add_parser("asn", help="Compute CIDR subnets, BGP RPKI ROV, and org asset triage")
    sub.add_parser(
        "infra-graph", help="Build weighted infrastructure graphs filtering CDN supernodes"
    )
    sub.add_parser("infra-time", help="Merge historical DNS, RDAP, and CT logs into UTC timelines")
    sub.add_parser("corp-norm", help="Normalize corporate filings & verify ISO 17442 LEI checksums")
    sub.add_parser("corp-graph", help="Trace multi-hop UBO equity & circular corporate loops")
    sub.add_parser("fin", help="Compute corporate financial ratios & cash-flow divergence cues")
    sub.add_parser("corp-dd", help="Generate unified corporate due diligence & sanctions scorecard")
    sub.add_parser("dw-gen", help="Generate synthetic Dark Web forum, STIX & ledger datasets")
    sub.add_parser("dw-collect", help="Safely collect allowlisted local or 127.0.0.1 range items")
    sub.add_parser("dw-forum", help="Parse synthetic forum threads & sockpuppet vouch anomalies")
    sub.add_parser("dw-ioc", help="Extract, defang, and warninglist-filter CTI indicators")
    sub.add_parser("dw-dedup", help="Deduplicate circular advisories and claims")
    sub.add_parser("dw-actors", help="Build CTI actor graphs suppressing commodity noise")
    sub.add_parser("dw-stix", help="Validate STIX 2.1 bundles and store in lightweight SQLite TIP")
    sub.add_parser("dw-advisory", help="Ingest local XML/RSS or JSON defensive advisories")
    sub.add_parser("dw-chain", help="Analyze synthetic UTXO ledgers with CoinJoin/VASP guards")
    sub.add_parser(
        "dw-monitor", help="Run allowlisted defensive monitoring & alert triage pipeline"
    )
    sub.add_parser("rf-gen", help="Generate deterministic synthetic SigMF IQ & 802.11 PCAPs")
    sub.add_parser("iq", help="Inspect SigMF IQ metadata, SHA-512 & DC/RMS metrics")
    sub.add_parser("fft", help="Compute Hann-windowed FFT spectra and SVG plots")
    sub.add_parser("wifi", help="Analyze offline 802.11 PCAP beacons & MAC randomization")
    sub.add_parser("source-eval", help="Admiralty source grading & circularity check")
    sub.add_parser("ach", help="Run Analysis of Competing Hypotheses with sensitivity")
    sub.add_parser("bayes", help="Compute Bayes posterior updates & confusion/Brier scores")
    sub.add_parser("intel-graph", help="Analyze provenance knowledge graphs & centrality")
    sub.add_parser("timeline", help="Reconstruct UTC timelines & detect causal contradictions")
    sub.add_parser("schema-check", help="Validate & canonicalize unified intelligence records")
    sub.add_parser("cas", help="Manage immutable SHA-256 content-addressed evidence store")
    sub.add_parser("db", help="Migrate & query the SQLite + FTS5 intelligence database")
    sub.add_parser("corpus", help="Search local TF-IDF / FTS5 intelligence corpora")
    sub.add_parser("run-pipeline", help="Run idempotent CAS + Schema + Dedup + DB pipeline")
    sub.add_parser("report-gen", help="Validate citations & render deterministic Jinja2 reports")
    sub.add_parser("workbench", help="Start local ATLAS Intelligence Workbench HTTP UI & API")

    args_list = list(argv) if argv is not None else sys.argv[1:]
    if not args_list or args_list[0] in ("-h", "--help", "--version"):
        parser.parse_args(args_list)
        return 0

    tool = args_list[0]
    rest = args_list[1:]
    dispatch = {
        "hash": evidence_hash.main,
        "meta": file_metadata.main,
        "manifest": manifest_gen.main,
        "validate": curriculum_validator.main,
        "exam": exam_engine.main,
        "headers": http_analyzer.main,
        "exposure-server": exposure_server.main,
        "redact": metadata_redactor.main,
        "opsec": opsec_checklist.main,
        "dnslog": dns_log_analyzer.main,
        "query": search_query_builder.main,
        "url": url_normalizer.main,
        "rss": rss_collector.main,
        "archive": archive_parser.main,
        "search-compare": search_comparator.main,
        "cite": source_citation.main,
        "collect": api_collector.main,
        "json-norm": json_normalizer.main,
        "csv-clean": csv_cleaner.main,
        "time": timestamp_utils.main,
        "extract": structured_extractor.main,
        "pipeline": evidence_pipeline.main,
        "id-gen": identity_dataset_gen.main,
        "resolve": entity_resolver.main,
        "eval-linkage": linkage_evaluator.main,
        "soc-gen": social_dataset_gen.main,
        "graph": social_graph_analyzer.main,
        "temporal": temporal_analyzer.main,
        "narrative": narrative_analyzer.main,
        "img-meta": image_metadata.main,
        "phash": perceptual_hash.main,
        "img-dup": image_dup_detector.main,
        "video": video_inspector.main,
        "ocr": ocr_pipeline.main,
        "coord": geo_coords.main,
        "geojson": geojson_validator.main,
        "raster": raster_analyzer.main,
        "dns": dns_analyzer.main,
        "rdap": rdap_processor.main,
        "x509": x509_inspector.main,
        "ct": ct_analyzer.main,
        "eml": email_forensics.main,
        "asn": asn_prefix_analyzer.main,
        "infra-graph": infra_graph.main,
        "infra-time": infra_timeline.main,
        "corp-norm": corp_record_normalizer.main,
        "corp-graph": corp_ownership_graph.main,
        "fin": financial_analyzer.main,
        "corp-dd": corp_dd_report.main,
        "dw-gen": dw_dataset_gen.main,
        "dw-collect": dw_collector.main,
        "dw-forum": dw_forum_parser.main,
        "dw-ioc": dw_ioc_extractor.main,
        "dw-dedup": dw_deduplicator.main,
        "dw-actors": dw_actor_graph.main,
        "dw-stix": dw_stix_engine.main,
        "dw-advisory": dw_advisory_ingest.main,
        "dw-chain": dw_blockchain_analyzer.main,
        "dw-monitor": dw_monitor.main,
        "rf-gen": rf_waveform_gen.main,
        "iq": iq_sigmf_analyzer.main,
        "fft": fft_spectrum_analyzer.main,
        "wifi": wireless_pcap_analyzer.main,
        "source-eval": source_eval.main,
        "ach": ach_engine.main,
        "bayes": bayesian_analyzer.main,
        "intel-graph": intel_graph.main,
        "timeline": timeline_reconstructor.main,
        "schema-check": intel_schema.main,
        "cas": evidence_cas.main,
        "db": intel_db.main,
        "corpus": corpus_search.main,
        "run-pipeline": intel_pipeline.main,
        "report-gen": report_engine.main,
        "workbench": workbench_server.main,
    }
    handler = dispatch.get(tool)
    if handler is None:
        parser.error(f"Unknown subcommand: {tool}")
        return 2
    return handler(rest)


if __name__ == "__main__":
    sys.exit(main())
