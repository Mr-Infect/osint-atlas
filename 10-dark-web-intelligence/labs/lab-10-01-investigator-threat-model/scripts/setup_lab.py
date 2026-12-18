#!/usr/bin/env python3
"""Setup script for LAB-10-01: Investigator Threat Modeling and Workspace Isolation."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-01"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-01-investigator-threat-model"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    fixture = {
        "scenario": "Riverwatch Municipal Utility Threat Research Workstation",
        "workstation_controls": {
            "host_os": "Linux Isolated VM",
            "egress_policy": "Localhost / Isolated NAT only",
            "browser_security_level": "Safest (NoScript JS disabled)",
            "office_macros": "disabled",
            "personal_accounts_logged_in": False,
            "evidence_mount": "read-only snapshot"
        },
        "risk_findings": [
            {"id": "R-01", "vector": "WebRTC / raw socket bypass", "mitigated": True, "control": "Safest security level + host firewall"},
            {"id": "R-02", "vector": "Downloaded PDF tracking beacon", "mitigated": True, "control": "Offline viewer inside disposable VM"},
            {"id": "R-03", "vector": "Analyst personal SSH/browser profile overlap", "mitigated": True, "control": "Dedicated compartmentalized VM"},
        ],
    }
    (WORK_DIR / "workstation_audit.json").write_text(json.dumps(fixture, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Setup complete at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
