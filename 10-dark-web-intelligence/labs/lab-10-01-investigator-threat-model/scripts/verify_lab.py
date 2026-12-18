#!/usr/bin/env python3
"""Verification script for LAB-10-01: Investigator Threat Modeling and Workspace Isolation."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-01"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-01-investigator-threat-model"


def main() -> int:
    data = json.loads((WORK_DIR / "workstation_audit.json").read_text(encoding="utf-8"))
    controls = data["workstation_controls"]
    assert controls["browser_security_level"].startswith("Safest"), "Browser must run at Safest level"
    assert controls["office_macros"] == "disabled", "Macros must stay disabled"
    assert controls["personal_accounts_logged_in"] is False, "Personal accounts must never co-exist"
    assert all(r["mitigated"] for r in data["risk_findings"]), "All high risks must be mitigated"
    print(f"[{LAB_ID}] PASS: Investigator threat model & workspace isolation verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
