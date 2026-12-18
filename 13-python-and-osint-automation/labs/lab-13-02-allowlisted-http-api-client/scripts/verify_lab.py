#!/usr/bin/env python3
"""Verification script for LAB-13-02: Authorized Loopback API Client & SSRF Allowlist Enforcement."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-02"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-02-allowlisted-http-api-client"


def main() -> int:
    doc = json.loads((WORK_DIR / "api_test.json").read_text(encoding="utf-8"))
    assert doc["ssrf_blocked"] is True and doc["cap"]["match_count"] == 1
    print(f"[{LAB_ID}] PASS: Localhost collection succeeded while metadata SSRF host stayed blocked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
