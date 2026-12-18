"""Automated verification script for Lab 00-02."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.evidence_hash import verify_hash_list

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-00-02"


def main() -> int:
    for note in ("00-scope.md", "01-collection-log.md", "02-analysis.md"):
        assert (WORK_DIR / note).is_file(), f"Missing notebook file: {note}"

    manifest_path = WORK_DIR / "evidence" / "raw" / "manifest.json"
    assert manifest_path.is_file(), "Missing manifest.json; run osint-manifest create first."

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["case_id"] == "CASE-2026-ATLAS-002"
    assert manifest["file_count"] == 2

    passed, messages = verify_hash_list(manifest_path)
    assert passed, f"Manifest verification failed: {messages}"
    print("[PASS] Lab 00-02 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
