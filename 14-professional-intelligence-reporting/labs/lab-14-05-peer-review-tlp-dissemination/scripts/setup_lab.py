#!/usr/bin/env python3
"""Setup script for LAB-14-05: Peer Review Citation Failure Catching & TLP Governance."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-14-05"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-14-05-peer-review-tlp-dissemination"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.report_engine import validate_report_citations
    flawed = {
        "tlp": "TLP:AMBER+STRICT",
        "findings": [
            {"id": "BAD-1", "summary": "Uncited guess", "evidence_ids": [], "approved_by": ""},
            {"id": "BAD-2", "summary": "Broken ref", "evidence_ids": ["EV-MISSING"], "approved_by": "reviewer"},
        ],
    }
    audit = validate_report_citations(flawed, {"EV-OK": {"sha256": "a"*64}})
    (WORK_DIR / "peer_review_gate.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Audited flawed draft into {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
