#!/usr/bin/env python3
"""Setup script for LAB-12-02: Source Reliability, Circular Reporting & Contradictory Claims."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-02"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-02-source-reliability-circular-reporting"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.source_eval import evaluate_sources, render_worksheet_markdown
    src = json.loads((REPO_ROOT / "12-intelligence-analysis-and-reporting" / "datasets" / "m12_sources.json").read_text(encoding="utf-8"))
    res = evaluate_sources(src["items"])
    (WORK_DIR / "source_eval.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    (WORK_DIR / "worksheet.md").write_text(render_worksheet_markdown(res), encoding="utf-8")
    print(f"[{LAB_ID}] Evaluated circular & contradicting sources into {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
