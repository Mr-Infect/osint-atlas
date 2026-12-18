#!/usr/bin/env python3
"""Setup script for LAB-10-10: Threat Actor Graph Analysis and False Attribution Suppression."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-10"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-10-threat-actor-ach"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.dw_actor_graph import build_actor_graph, export_actor_graphml
    profiles = [
        {"name": "SYNTH-ALPHA", "indicators": ["alpha-drop.test", "cdn-edge.test"], "ttps": ["T1059", "T1566"]},
        {"name": "SYNTH-BETA", "indicators": ["beta-relay.test", "cdn-edge.test"], "ttps": ["T1059", "T1059.001"]},
    ]
    graph = build_actor_graph(profiles)
    (WORK_DIR / "actor_graph.json").write_text(json.dumps(graph, indent=2), encoding="utf-8")
    export_actor_graphml(graph, WORK_DIR / "actor_graph.graphml")
    print(f"[{LAB_ID}] Built actor graph + GraphML export at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
