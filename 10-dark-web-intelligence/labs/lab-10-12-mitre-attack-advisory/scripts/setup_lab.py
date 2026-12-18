#!/usr/bin/env python3
"""Setup script for LAB-10-12: Threat Advisory Deduplication and ATT&CK Prioritization."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-12"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-12-mitre-attack-advisory"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.dw_advisory_ingest import ingest_advisory_feed
    from osint_atlas.dw_deduplicator import deduplicate_intelligence_items
    adv = ingest_advisory_feed(REPO_ROOT / "10-dark-web-intelligence" / "datasets" / "synthetic_advisories.json")
    items = list(adv["advisories"])
    # Inject deliberate circular duplicate echo
    echo = dict(items[0], id="ECHO-COPY-01", source="Aggregator Echo")
    dedup = deduplicate_intelligence_items(items + [echo])
    (WORK_DIR / "advisory_triage.json").write_text(json.dumps({"adv": adv, "dedup": dedup}, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Created advisory triage packet at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
