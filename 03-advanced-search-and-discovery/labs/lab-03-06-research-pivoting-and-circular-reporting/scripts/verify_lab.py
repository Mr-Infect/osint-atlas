"""Automated verification script for LAB-03-06."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.source_citation import audit_citations

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-03-06"


def main() -> int:
    corpus = json.loads((WORK_DIR / "synthetic-corpus.json").read_text(encoding="utf-8"))
    reg_hits = [s["domain"] for s in corpus["sites"] if s.get("registry_id") == "REG-77410"]
    assert reg_hits == ["northstar-group.example", "port-authority.gov.example"]

    report = audit_citations(WORK_DIR / "citations.json")
    assert report["total_citations"] == 5
    assert report["independent_origin_count"] == 2
    clusters = report["circular_clusters"]
    assert isinstance(clusters, dict) and len(clusters.get("OR-TIP-01", [])) == 4

    print("[PASS] LAB-03-06 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
