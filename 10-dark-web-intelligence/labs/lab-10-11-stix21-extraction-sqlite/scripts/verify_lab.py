#!/usr/bin/env python3
"""Verification script for LAB-10-11: IOC Defanging, Warninglist Filtering, and STIX 2.1 SQLite Ingestion."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-11"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-11-stix21-extraction-sqlite"


def main() -> int:
    import sqlite3
    ioc_res = json.loads((WORK_DIR / "extracted_iocs.json").read_text(encoding="utf-8"))
    ips = [i["defanged"] for i in ioc_res["ipv4"]]
    assert "198[.]51[.]100[.]44" in ips and "8.8.8.8" not in str(ips)
    assert "8.8.8.8" in ioc_res["warninglist_suppressed"]
    with sqlite3.connect(WORK_DIR / "stix_cti.sqlite") as conn:
        cnt = conn.execute("SELECT COUNT(*) FROM stix_objects").fetchone()[0]
    assert cnt >= 5
    print(f"[{LAB_ID}] PASS: Defanged IOCs, suppressed 8.8.8.8, and ingested {cnt} STIX 2.1 objects into SQLite.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
