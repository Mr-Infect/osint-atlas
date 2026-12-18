#!/usr/bin/env python3
"""Verification script for LAB-14-05: Peer Review Citation Failure Catching & TLP Governance."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-14-05"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-14-05-peer-review-tlp-dissemination"


def main() -> int:
    audit = json.loads((WORK_DIR / "peer_review_gate.json").read_text(encoding="utf-8"))
    assert audit["valid"] is False
    assert "BAD-1" in audit["unsupported_claims"]
    assert "BAD-1" in audit["unreviewed_findings"]
    assert "BAD-2->EV-MISSING" in audit["missing_evidence_refs"]
    print(f"[{LAB_ID}] PASS: Peer review gate blocked uncited, unreviewed, and broken-ref claims.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
