#!/usr/bin/env python3
"""Verification script for LAB-12-03: Analysis of Competing Hypotheses (ACH) Attribution Matrix."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-03"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-03-ach-ransomware-attribution"


def main() -> int:
    res = json.loads((WORK_DIR / "ach_result.json").read_text(encoding="utf-8"))
    assert res["least_disproven_hypothesis"] == "H1"
    diag_map = {d["evidence_id"]: d for d in res["evidence_diagnostics"]}
    assert diag_map["E3"]["diagnosticity"].startswith("LOW")
    assert diag_map["E4"]["dependency_discounted"] is True
    print(f"[{LAB_ID}] PASS: ACH chose least-disproven H1 and flagged E3 non-diagnostic + E4 duplicate.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
