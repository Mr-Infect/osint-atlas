"""Automated verifier for LAB-08-08."""
from __future__ import annotations
import json
from pathlib import Path
from osint_atlas.asn_prefix_analyzer import audit_inventory_risk
from osint_atlas.infra_graph import build_infra_graph, export_infra_graphml, export_infra_svg

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-08"

def main() -> int:
    assets = json.loads((WORK_DIR / "cloud_inventory.json").read_text(encoding="utf-8"))["assets"]
    audit = audit_inventory_risk(assets)
    assert audit["finding_count"] == 3

    g = build_infra_graph(assets)
    sup = set(g["excluded_supernodes"])  # type: ignore[arg-type]
    assert {"203.0.113.50", "AS64530", "cert:9988F"}.issubset(sup)
    clusters = g["conservative_domain_clusters"]
    assert ["cafe-bakery.test"] in clusters  # type: ignore[operator]

    export_infra_graphml(g, WORK_DIR / "graph.graphml")
    export_infra_svg(g, WORK_DIR / "graph.svg")
    assert (WORK_DIR / "graph.graphml").is_file() and (WORK_DIR / "graph.svg").is_file()
    print("[PASS] LAB-08-08 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
