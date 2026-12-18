#!/usr/bin/env python3
"""Setup script for LAB-14-04: Zero-Base Chart Integrity & XSS-Escaped HTML Visualizations."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-14-04"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-14-04-unbiased-charts-and-html-visuals"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.report_engine import render_deterministic_report
    spec = {"title": "Chart & XSS Test", "case_id": "C-1404", "tlp": "TLP:GREEN", "bluf": "<script>alert(1)</script>", "findings": [], "gaps": []}
    (WORK_DIR / "safe_brief.html").write_text(render_deterministic_report(spec, fmt="html"), encoding="utf-8")
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 200"><text x="10" y="20">Zero-Baseline Axis (y_min=0)</text><rect x="40" y="60" width="40" height="100" fill="#38bdf8"/></svg>'
    (WORK_DIR / "bar_zero_base.svg").write_text(svg, encoding="utf-8")
    print(f"[{LAB_ID}] Rendered escaped HTML & zero-baseline SVG at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
