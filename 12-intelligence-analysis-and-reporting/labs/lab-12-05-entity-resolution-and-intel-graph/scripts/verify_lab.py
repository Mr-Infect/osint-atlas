#!/usr/bin/env python3
"""Verification script for LAB-12-05: Entity Resolution & Provenance Knowledge Graph Analysis."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-05"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-05-entity-resolution-and-intel-graph"


def main() -> int:
    res = json.loads((WORK_DIR / "kg_analysis.json").read_text(encoding="utf-8"))
    assert res["node_count"] == 5 and res["edge_count"] == 3
    assert float(res["node_metrics"]["cdn-edge.test"]["betweenness"]) > 0.0
    assert (WORK_DIR / "kg.graphml").is_file()
    print(f"[{LAB_ID}] PASS: Verified provenance graph betweenness hub caveat & GraphML export.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
