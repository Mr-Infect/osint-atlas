#!/usr/bin/env python3
"""Setup script for LAB-12-01: Priority Intelligence Requirements & Collection Planning."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-12-01"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-12-01-requirements-and-collection-planning"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    plan = {
        "pir_id": "PIR-2026-01",
        "decision_supported": "Approve emergency SSO secret rotation & vendor contract pause?",
        "eeis": [
            {"eei_id": "EEI-01", "question": "Does sample hash exist in internal 2026 repos?", "source_type": "Internal Telemetry", "authorized": True},
            {"eei_id": "EEI-02", "question": "Are exposed employee credentials active without MFA?", "source_type": "Defensive Feed + IAM", "authorized": True},
            {"eei_id": "EEI-03", "question": "What are extortion operator home addresses?", "source_type": "Prohibited Attribution", "authorized": False},
        ],
        "identified_gaps": ["Endpoint EDR logs retained strictly 30 days prior to 2026-12-01."],
    }
    (WORK_DIR / "collection_plan.json").write_text(json.dumps(plan, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Generated PIR/EEI collection plan at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
