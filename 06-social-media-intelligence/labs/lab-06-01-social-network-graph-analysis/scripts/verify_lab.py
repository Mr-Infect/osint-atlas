"""Automated verification script for LAB-06-01."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

from osint_atlas.social_graph_analyzer import (
    analyze_social_graph,
    export_graphml,
    export_svg_summary,
    load_edges,
)

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-06-01"


def main() -> int:
    edges_path = WORK_DIR / "edges.json"
    assert edges_path.is_file(), "Run setup_lab.py first."

    nodes, edges = load_edges(edges_path)
    metrics = analyze_social_graph(nodes, edges, directed=True)
    assert int(str(metrics["node_count"])) >= 80
    assert int(str(metrics["community_count"])) >= 3
    assert float(str(metrics["modularity_q"])) >= 0.4

    r_nodes, r_edges = load_edges(edges_path, edge_type_filter="repost")
    r_metrics = analyze_social_graph(r_nodes, r_edges, directed=True)
    assert int(str(r_metrics["raw_edge_events"])) < int(str(metrics["raw_edge_events"]))

    graphml_out = WORK_DIR / "graph.graphml"
    svg_out = WORK_DIR / "graph.svg"
    export_graphml(nodes, edges, metrics, graphml_out)
    export_svg_summary(edges, metrics, svg_out)
    ET.fromstring(graphml_out.read_text(encoding="utf-8"))
    assert "<svg" in svg_out.read_text(encoding="utf-8")

    (WORK_DIR / "metrics-all.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print("[PASS] LAB-06-01 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
