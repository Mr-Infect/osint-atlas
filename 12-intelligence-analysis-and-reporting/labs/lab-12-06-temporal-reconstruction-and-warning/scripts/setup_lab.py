#!/usr/bin/env python3
"""Setup script for LAB-12-06: Multi-Source UTC Timeline Reconstruction & Contradiction Triage."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-06"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-06-temporal-reconstruction-and-warning"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.timeline_reconstructor import export_timeline_html, reconstruct_timeline
    raw = json.loads((REPO_ROOT / "12-intelligence-analysis-and-reporting" / "datasets" / "m12_timeline.json").read_text(encoding="utf-8"))
    tl = reconstruct_timeline(raw["events"])
    (WORK_DIR / "timeline_norm.json").write_text(json.dumps(tl, indent=2), encoding="utf-8")
    export_timeline_html(tl, WORK_DIR / "timeline.html")
    print(f"[{LAB_ID}] Reconstructed UTC timeline & HTML at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
