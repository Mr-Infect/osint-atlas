#!/usr/bin/env python3
"""Setup script for LAB-14-03: Technical CTI + STIX 2.1 Bundle & Executive Briefing Delivery."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-14-03"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-14-03-threat-intel-and-executive-stix"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.report_engine import render_deterministic_report
    spec = json.loads((REPO_ROOT / "14-professional-intelligence-reporting" / "datasets" / "m14_report_spec.json").read_text(encoding="utf-8"))
    (WORK_DIR / "exec.json").write_text(render_deterministic_report(spec, fmt="json"), encoding="utf-8")
    (WORK_DIR / "cti.stix.json").write_text(render_deterministic_report(spec, fmt="stix"), encoding="utf-8")
    print(f"[{LAB_ID}] Rendered synchronized Executive JSON & STIX 2.1 at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
