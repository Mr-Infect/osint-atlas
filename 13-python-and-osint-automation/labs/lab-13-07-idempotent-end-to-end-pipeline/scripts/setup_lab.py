#!/usr/bin/env python3
"""Setup script for LAB-13-07: Idempotent End-to-End Intelligence Processing Pipeline."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-13-07"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-13-07-idempotent-end-to-end-pipeline"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    import shutil
    from osint_atlas.intel_pipeline import run_deterministic_pipeline
    shutil.rmtree(WORK_DIR / "cas", ignore_errors=True)
    fx = REPO_ROOT / "13-python-and-osint-automation" / "datasets" / "m13_pipeline_fixture.json"
    run1 = run_deterministic_pipeline(case_id="C-1307", input_path=fx, cas_root=WORK_DIR / "cas", db_path=WORK_DIR / "pipe.sqlite")
    run2 = run_deterministic_pipeline(case_id="C-1307", input_path=fx, cas_root=WORK_DIR / "cas", db_path=WORK_DIR / "pipe.sqlite")
    (WORK_DIR / "pipeline_runs.json").write_text(json.dumps({"run1": run1, "run2": run2}, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Executed idempotent pipeline twice at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
