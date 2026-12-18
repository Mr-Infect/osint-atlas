#!/usr/bin/env python3
"""Setup script for LAB-14-02: Confidence & Uncertainty Calibration Under Contradictory Telemetry."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-14-02"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-14-02-confidence-judgment-contradictory"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    spec = {
        "judgments": [
            {"id": "J1", "event_likelihood": "roughly_even", "confidence": "low", "gap_reason": "SOC retained only 14 days of edge firewall telemetry."}
        ]
    }
    (WORK_DIR / "confidence_eval.json").write_text(json.dumps(spec, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Staged ICD 203 confidence vs likelihood separation at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
