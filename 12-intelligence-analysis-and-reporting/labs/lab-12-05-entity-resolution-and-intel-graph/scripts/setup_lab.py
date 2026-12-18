#!/usr/bin/env python3
"""Setup script for LAB-12-05: Entity Resolution & Provenance Knowledge Graph Analysis."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-05"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-05-entity-resolution-and-intel-graph"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.intel_graph import analyze_intelligence_graph, export_intel_graphml
    kg = json.loads((REPO_ROOT / "12-intelligence-analysis-and-reporting" / "datasets" / "m12_intel_graph.json").read_text(encoding="utf-8"))
    res = analyze_intelligence_graph(kg["nodes"], kg["edges"])
    (WORK_DIR / "kg_analysis.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    export_intel_graphml(res, WORK_DIR / "kg.graphml")
    print(f"[{LAB_ID}] Computed provenance graph centrality & GraphML at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
