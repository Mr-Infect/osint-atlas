#!/usr/bin/env python3
"""Setup script for LAB-10-09: Privacy-Preserving Credential Exposure Triage."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-09"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-09-credential-exposure-triage"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    notice = {
        "org_domain": "riverwatch-example.test",
        "affected_accounts": [
            {"user": "ops.svc@riverwatch-example.test", "secret_status": "[REDACTED_SHA256_PREFIX:9f86d0]", "mfa_enabled": False},
            {"user": "helpdesk02@riverwatch-example.test", "secret_status": "[REDACTED_SHA256_PREFIX:4b2277]", "mfa_enabled": True},
        ],
    }
    (WORK_DIR / "exposure_notice.json").write_text(json.dumps(notice, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Setup complete at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
