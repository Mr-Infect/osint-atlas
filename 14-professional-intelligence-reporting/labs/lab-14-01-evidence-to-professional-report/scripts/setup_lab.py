#!/usr/bin/env python3
"""Setup script for LAB-14-01: Converting Raw Evidence & Poor Drafts into Cited Intelligence Reports."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-14-01"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-14-01-evidence-to-professional-report"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.report_engine import render_deterministic_report, validate_report_citations
    ds = REPO_ROOT / "14-professional-intelligence-reporting" / "datasets"
    spec = json.loads((ds / "m14_report_spec.json").read_text(encoding="utf-8"))
    reg = json.loads((ds / "m14_ev_registry.json").read_text(encoding="utf-8"))
    audit = validate_report_citations(spec, reg)
    (WORK_DIR / "audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
    (WORK_DIR / "brief.md").write_text(render_deterministic_report(spec, fmt="markdown"), encoding="utf-8")
    print(f"[{LAB_ID}] Generated audited brief at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
