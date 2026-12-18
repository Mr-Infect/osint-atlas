"""Deterministic idempotent OSINT-ATLAS Intelligence Processing Pipeline (`Local processing`).

Stages: Approved Local/Loopback Input -> Immutable CAS Hash -> Unified Schema Validation ->
Deduplication -> IOC Extraction -> SQLite/FTS5 Persistence -> Audit Checkpointing.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.dw_collector import collect_allowlisted
from osint_atlas.dw_deduplicator import deduplicate_intelligence_items
from osint_atlas.dw_ioc_extractor import extract_indicators
from osint_atlas.evidence_cas import ContentAddressedEvidenceStore
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.intel_schema import normalize_to_unified_record
from osint_atlas.logging_utils import configure_logging


def run_deterministic_pipeline(
    *,
    case_id: str,
    input_path: Path,
    cas_root: Path,
    db_path: Path,
    classification: str = "TLP:GREEN",
) -> dict[str, object]:
    """Execute full idempotent ETL + provenance indexing pipeline offline."""
    cap = collect_allowlisted(str(input_path))
    raw_bytes = input_path.read_bytes()
    cas = ContentAddressedEvidenceStore(cas_root)
    cas_res = cas.ingest_bytes(
        raw_bytes,
        source_id=f"fixture:{input_path.name}",
        filename=input_path.name,
        classification=classification,
    )

    db = IntelligenceDatabase(db_path)
    db.create_case(case_id, f"Pipeline Case {case_id}", "Local deterministic pipeline run")
    db.register_source(f"fixture:{input_path.name}", input_path.name, "local_fixture")

    raw_doc = json.loads(raw_bytes.decode("utf-8"))
    items = raw_doc if isinstance(raw_doc, list) else raw_doc.get("items", [raw_doc])
    dedup = deduplicate_intelligence_items([r for r in items if isinstance(r, dict)])

    ev_id = f"EV-{str(cas_res['sha256'])[:12]}"
    db.add_evidence(
        evidence_id=ev_id,
        case_id=case_id,
        source_id=f"fixture:{input_path.name}",
        sha256=str(cas_res["sha256"]),
        byte_size=int(str(cas_res["byte_size"])),
        raw_excerpt=json.dumps(items)[:1500],
        classification=classification,
    )

    normalized_records: list[dict[str, object]] = []
    raw_dedup = dedup.get("deduplicated_items", [])
    dedup_items = raw_dedup if isinstance(raw_dedup, list) else []
    for idx, entry in enumerate(dedup_items, start=1):
        if not isinstance(entry, dict) or not isinstance(entry.get("item"), dict):
            continue
        item = entry["item"]
        normalized_records.append(
            normalize_to_unified_record(
                {
                    "record_id": f"{case_id}-REC-{idx:03d}",
                    "record_type": str(item.get("record_type", "text")),
                    "source_id": f"fixture:{input_path.name}",
                    "acquired_utc": cap["acquired_utc"],
                    "observed_utc": item.get("observed_utc", cap["acquired_utc"]),
                    "original_value": str(item.get("value", item.get("title", json.dumps(item)))),
                    "evidence_ref": ev_id,
                    "classification": classification,
                }
            )
        )

    iocs = extract_indicators(json.dumps(normalized_records))
    raw_ips = iocs.get("ipv4", [])
    raw_doms = iocs.get("domains", [])
    raw_cves = iocs.get("cves", [])
    ip_list = raw_ips if isinstance(raw_ips, list) else []
    dom_list = raw_doms if isinstance(raw_doms, list) else []
    cve_list = raw_cves if isinstance(raw_cves, list) else []
    with db.connect() as conn:
        for idx, rec in enumerate(normalized_records, start=1):
            conn.execute(
                "INSERT OR REPLACE INTO observations (observation_id, case_id, evidence_id, "
                "record_type, original_value, normalized_value, observed_utc) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    f"OBS-{ev_id}-{idx:03d}",
                    case_id,
                    ev_id,
                    str(rec["record_type"]),
                    str(rec["original_value"]),
                    str(rec["normalized_value"]),
                    str(rec["observed_utc"]),
                ),
            )
        for ip_row in ip_list:
            if isinstance(ip_row, dict):
                raw_v = str(ip_row["raw"])
                conn.execute(
                    "INSERT OR REPLACE INTO indicators "
                    "(indicator_id, case_id, ioc_type, raw_value, defanged_value, evidence_id) "
                    "VALUES (?, ?, 'ipv4', ?, ?, ?)",
                    (f"IND-IP-{raw_v}", case_id, raw_v, str(ip_row["defanged"]), ev_id),
                )
        for dom_row in dom_list:
            if isinstance(dom_row, dict):
                raw_d = str(dom_row["raw"])
                conn.execute(
                    "INSERT OR REPLACE INTO indicators "
                    "(indicator_id, case_id, ioc_type, raw_value, defanged_value, evidence_id) "
                    "VALUES (?, ?, 'domain', ?, ?, ?)",
                    (f"IND-DOM-{raw_d}", case_id, raw_d, str(dom_row["defanged"]), ev_id),
                )
        conn.commit()

    return {
        "case_id": case_id,
        "evidence_id": ev_id,
        "cas_deduplicated": cas_res["deduplicated"],
        "sha256": cas_res["sha256"],
        "unique_records": len(normalized_records),
        "duplicates_suppressed": dedup["duplicates_suppressed"],
        "iocs_extracted": {
            "ipv4_count": len(ip_list),
            "domain_count": len(dom_list),
            "cve_count": len(cve_list),
        },
        "db_path": str(db_path),
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-run-pipeline."""
    p = argparse.ArgumentParser(
        prog="osint-run-pipeline",
        description="Execute idempotent CAS + Schema + Dedup + IOC + SQLite/FTS5 ETL pipeline.",
    )
    p.add_argument("input", help="Local JSON fixture file to ingest")
    p.add_argument("--case-id", default="CASE-DEFAULT")
    p.add_argument("--cas", default="lab-work/pipeline-cas")
    p.add_argument("--db", default="lab-work/atlas_intel.sqlite")
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-run-pipeline."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        res = run_deterministic_pipeline(
            case_id=args.case_id,
            input_path=Path(args.input),
            cas_root=Path(args.cas),
            db_path=Path(args.db),
        )
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out + "\n", encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        logger.error("Pipeline run failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
