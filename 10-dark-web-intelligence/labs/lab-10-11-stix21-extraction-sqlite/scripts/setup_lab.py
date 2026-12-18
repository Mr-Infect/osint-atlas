#!/usr/bin/env python3
"""Setup script for LAB-10-11: IOC Defanging, Warninglist Filtering, and STIX 2.1 SQLite Ingestion."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-11"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-11-stix21-extraction-sqlite"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    import sqlite3
    from osint_atlas.dw_ioc_extractor import extract_indicators
    from osint_atlas.dw_stix_engine import ingest_stix_sqlite
    sample = "Observed C2 at 198.51.100.44 and c2-mirror.test referencing CVE-2026-10042 plus 8.8.8.8 resolver."
    ioc_res = extract_indicators(sample)
    (WORK_DIR / "extracted_iocs.json").write_text(json.dumps(ioc_res, indent=2), encoding="utf-8")
    bundle = json.loads((REPO_ROOT / "10-dark-web-intelligence" / "datasets" / "synthetic_stix_bundle.json").read_text(encoding="utf-8"))
    ingest_stix_sqlite(bundle, WORK_DIR / "stix_cti.sqlite")
    print(f"[{LAB_ID}] Created IOC report + STIX SQLite DB at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
