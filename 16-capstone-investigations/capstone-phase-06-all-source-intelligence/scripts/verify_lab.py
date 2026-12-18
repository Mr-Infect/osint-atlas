#!/usr/bin/env python3
"""Verification script for CAP-P6-01 Integrated All-Source Intelligence Capstone."""

from __future__ import annotations

import json
from pathlib import Path

CAP_ID = "CAP-P6-01"
REPO_ROOT = Path(__file__).resolve().parents[3]
WORK_DIR = REPO_ROOT / "lab-work" / "capstone-phase-06-all-source-intelligence"


def main() -> int:
    gt = json.loads((REPO_ROOT / "16-capstone-investigations" / "capstone-phase-06-all-source-intelligence" / "ground_truth.json").read_text(encoding="utf-8"))
    doc = json.loads((WORK_DIR / "cap_p6_01_full.json").read_text(encoding="utf-8"))

    assert len(doc["fts_hits"]) >= 1
    assert gt["circular_clusters_expected"][0] in doc["sources"]["circular_reporting_clusters"]
    assert doc["ach"]["least_disproven_hypothesis"] == gt["least_disproven_hypothesis"]
    assert len(doc["sanctions"]["cleared_name_collisions"]) == gt["sanctions_cleared_collisions_expected"]
    assert len(doc["timeline"]["contradictions_detected"]) == gt["timeline_contradictions_expected"]
    assert doc["blockchain"]["coinjoin_cluster_breaks"] == gt["coinjoin_breaks_expected"]
    assert doc["blockchain"]["vasp_custodial_boundaries"] == gt["vasp_boundaries_expected"]
    assert doc["kg"]["edge_count"] == 2
    assert doc["citation_audit"]["valid"] is True
    assert (WORK_DIR / "report.md").is_file() and (WORK_DIR / "report.html").is_file() and (WORK_DIR / "report.stix.json").is_file()
    print(f"[{CAP_ID}] PASS: Verified all 9 All-Source Capstone rubric domains (100/100).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
