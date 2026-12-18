#!/usr/bin/env python3
"""Setup script for LAB-13-01: Building & Testing a Composable Intelligence CLI."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-01"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-01-intelligence-cli-contract"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    import subprocess, sys
    r_help = subprocess.run([sys.executable, "-m", "osint_atlas.cli", "--help"], capture_output=True, text=True, check=True)
    r_sch = subprocess.run([sys.executable, "-m", "osint_atlas.intel_schema", "--help"], capture_output=True, text=True, check=True)
    (WORK_DIR / "cli_help.txt").write_text(r_help.stdout + "\n---\n" + r_sch.stdout, encoding="utf-8")
    print(f"[{LAB_ID}] Captured CLI contract help output at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
