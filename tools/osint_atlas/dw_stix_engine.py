"""OASIS STIX 2.1 bundle validator, generator & low-RAM SQLite TIP store (`Local processing`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
import uuid
from collections import Counter
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

UUID_RE = re.compile(r"^[a-z0-9-]+--[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")


def validate_stix_bundle(bundle: dict[str, object]) -> dict[str, object]:
    """Validate core OASIS STIX 2.1 bundle structure, IDs, spec_version, and SRO endpoints."""
    errors: list[str] = []
    if bundle.get("type") != "bundle":
        errors.append("Root object type must equal 'bundle'.")
    objs = bundle.get("objects")
    if not isinstance(objs, list):
        errors.append("Bundle 'objects' must be a list.")
        return {"valid": False, "errors": errors, "object_count": 0}

    ids: set[str] = set()
    type_counts: Counter[str] = Counter()
    rels: list[dict[str, object]] = []

    for idx, obj in enumerate(objs):
        if not isinstance(obj, dict):
            errors.append(f"Object {idx} is not a JSON dict.")
            continue
        oid = str(obj.get("id", ""))
        otype = str(obj.get("type", ""))
        type_counts[otype] += 1
        if obj.get("spec_version") != "2.1":
            errors.append(f"{oid}: spec_version must equal '2.1'.")
        if not UUID_RE.match(oid) or not oid.startswith(f"{otype}--"):
            errors.append(f"Invalid STIX 2.1 identifier format: '{oid}' for type '{otype}'.")
        ids.add(oid)
        if otype == "indicator" and not str(obj.get("pattern", "")).startswith("["):
            errors.append(f"{oid}: STIX indicator missing bracketed pattern string.")
        if otype == "relationship":
            rels.append(obj)

    for rel in rels:
        if str(rel.get("source_ref", "")) not in ids or str(rel.get("target_ref", "")) not in ids:
            errors.append(f"{rel.get('id')}: broken source_ref/target_ref missing from bundle.")

    return {
        "valid": len(errors) == 0,
        "object_count": len(objs),
        "type_counts": dict(sorted(type_counts.items())),
        "errors": errors,
    }


def ingest_stix_sqlite(bundle: dict[str, object], db_path: Path) -> dict[str, object]:
    """Ingest STIX 2.1 bundle into lightweight SQLite TIP (`<20 MB RAM` OpenCTI/MISP alt)."""
    val = validate_stix_bundle(bundle)
    if not val["valid"]:
        raise ValueError(f"Refusing invalid STIX bundle: {val['errors']}")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS stix_objects "
            "(id TEXT PRIMARY KEY, type TEXT, name TEXT, confidence INTEGER, raw_json TEXT)"
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS stix_edges "
            "(id TEXT PRIMARY KEY, rel_type TEXT, source_ref TEXT, target_ref TEXT)"
        )
        objs = bundle.get("objects", [])
        inserted = 0
        if isinstance(objs, list):
            for o in objs:
                if not isinstance(o, dict):
                    continue
                conf_raw = o.get("confidence", 50)
                conf = int(conf_raw) if isinstance(conf_raw, (int, float)) else 50
                conn.execute(
                    "INSERT OR REPLACE INTO stix_objects VALUES (?, ?, ?, ?, ?)",
                    (str(o["id"]), str(o["type"]), str(o.get("name", "")), conf, json.dumps(o)),
                )
                if o["type"] == "relationship":
                    conn.execute(
                        "INSERT OR REPLACE INTO stix_edges VALUES (?, ?, ?, ?)",
                        (
                            str(o["id"]),
                            str(o.get("relationship_type", "")),
                            str(o["source_ref"]),
                            str(o["target_ref"]),
                        ),
                    )
                inserted += 1
        conn.commit()
    return {"db_path": str(db_path), "objects_stored": inserted}


def build_indicator_bundle(
    domain: str, *, tlp: str = "GREEN", confidence: int = 70
) -> dict[str, object]:
    """Build valid OASIS STIX 2.1 indicator bundle deterministically."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    ind_id = f"indicator--{uuid.uuid5(uuid.NAMESPACE_DNS, domain)}"
    return {
        "type": "bundle",
        "id": f"bundle--{uuid.uuid5(uuid.NAMESPACE_DNS, f'bundle-{domain}')}",
        "objects": [
            {
                "type": "indicator",
                "spec_version": "2.1",
                "id": ind_id,
                "created": now,
                "modified": now,
                "name": f"Defanged indicator ({domain})",
                "pattern": f"[domain-name:value = '{domain}']",
                "pattern_type": "stix",
                "valid_from": now,
                "confidence": confidence,
                "labels": [f"tlp:{tlp.lower()}"],
            }
        ],
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dw-stix."""
    p = argparse.ArgumentParser(
        prog="osint-dw-stix",
        description="Validate STIX 2.1 bundles, generate indicators, and store in SQLite TIP.",
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    v = sub.add_parser("validate", help="Validate STIX 2.1 JSON bundle")
    v.add_argument("bundle_json")

    ing = sub.add_parser("ingest-sqlite", help="Load validated STIX 2.1 bundle into SQLite TIP")
    ing.add_argument("bundle_json")
    ing.add_argument("--db", required=True)

    gen = sub.add_parser("create-indicator", help="Emit valid STIX 2.1 bundle for a domain")
    gen.add_argument("domain")
    gen.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dw-stix."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        if args.cmd == "validate":
            b = json.loads(Path(args.bundle_json).read_text(encoding="utf-8"))
            res = validate_stix_bundle(b)
            print(json.dumps(res, indent=2))
            return 0 if res["valid"] else 1
        if args.cmd == "ingest-sqlite":
            b = json.loads(Path(args.bundle_json).read_text(encoding="utf-8"))
            print(json.dumps(ingest_stix_sqlite(b, Path(args.db)), indent=2))
            return 0
        out = json.dumps(build_indicator_bundle(args.domain), indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("STIX operation failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
