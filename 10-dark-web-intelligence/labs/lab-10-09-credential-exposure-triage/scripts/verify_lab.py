#!/usr/bin/env python3
"""Verification script for LAB-10-09: Privacy-Preserving Credential Exposure Triage."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-09"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-09-credential-exposure-triage"


def main() -> int:
    notice = json.loads((WORK_DIR / "exposure_notice.json").read_text(encoding="utf-8"))
    no_mfa = [a["user"] for a in notice["affected_accounts"] if not a["mfa_enabled"]]
    assert all("[REDACTED" in a["secret_status"] for a in notice["affected_accounts"])
    assert no_mfa == ["ops.svc@riverwatch-example.test"]
    print(f"[{LAB_ID}] PASS: Prioritized non-MFA exposed service account with full secret redaction.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
