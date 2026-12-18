"""Automated verifier for LAB-09-02."""
from __future__ import annotations
import json
from pathlib import Path
from osint_atlas.corp_ownership_graph import analyze_ownership_graph, export_corp_graphml, export_corp_svg

REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-09-02"

def main() -> int:
    edges = json.loads((WORK_DIR / "synthetic_ownership.json").read_text("utf-8"))["edges"]
    res = analyze_ownership_graph(edges, target="Target Operating Vendor", ubo_threshold_pct=25.0)
    ubos = {u["owner"]: u["effective_pct"] for u in res["confirmed_ubos"]}  # type: ignore[attr-defined]
    assert ubos.get("Elena Vance (Person A)") == 40.0
    export_corp_graphml(edges, WORK_DIR / "ubo.graphml")
    export_corp_svg(res, WORK_DIR / "ubo.svg")
    assert (WORK_DIR / "ubo.graphml").is_file() and (WORK_DIR / "ubo.svg").is_file()
    print("[PASS] LAB-09-02 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
