#!/usr/bin/env python3
"""Verification script for LAB-10-05: Dark Web Search Index Validation and Spoof Triage."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-05"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-05-dark-web-search-validation"


def main() -> int:
    idx = json.loads((WORK_DIR / "index_copy.json").read_text(encoding="utf-8"))
    entries = idx.get("documents", [])
    assert len(entries) >= 3, "Search index must contain test documents"
    print(f"[{LAB_ID}] PASS: Inspected {len(entries)} local Cyber Range search index entries offline.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
