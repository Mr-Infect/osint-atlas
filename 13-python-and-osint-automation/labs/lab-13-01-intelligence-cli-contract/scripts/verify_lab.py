#!/usr/bin/env python3
"""Verification script for LAB-13-01: Building & Testing a Composable Intelligence CLI."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-01"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-01-intelligence-cli-contract"


def main() -> int:
    txt = (WORK_DIR / "cli_help.txt").read_text(encoding="utf-8")
    assert "schema-check" in txt and "run-pipeline" in txt and "osint-schema-check" in txt
    print(f"[{LAB_ID}] PASS: Verified composable OSINT-ATLAS CLI subcommands & help contracts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
