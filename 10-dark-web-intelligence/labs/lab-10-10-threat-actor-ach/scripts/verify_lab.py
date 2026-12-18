#!/usr/bin/env python3
"""Verification script for LAB-10-10: Threat Actor Graph Analysis and False Attribution Suppression."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-10"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-10-threat-actor-ach"


def main() -> int:
    graph = json.loads((WORK_DIR / "actor_graph.json").read_text(encoding="utf-8"))
    suppressed = set(graph["suppressed_commodity_nodes"])
    assert "T1059" in suppressed and "cdn-edge.test" in suppressed
    assert len(graph["actor_clusters"]) == 2, "Commodity supernodes must NOT merge SYNTH-ALPHA & SYNTH-BETA"
    assert (WORK_DIR / "actor_graph.graphml").is_file()
    print(f"[{LAB_ID}] PASS: Built actor graph and prevented false merge across T1059 / shared CDN.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
