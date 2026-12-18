#!/usr/bin/env python3
"""Setup script for LAB-10-05: Dark Web Search Index Validation and Spoof Triage."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-05"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-05-dark-web-search-validation"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    idx = json.loads((REPO_ROOT / "10-dark-web-intelligence" / "cyber-range" / "datasets" / "search_index.json").read_text(encoding="utf-8"))
    (WORK_DIR / "index_copy.json").write_text(json.dumps(idx, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Prepared local search index snapshot at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
