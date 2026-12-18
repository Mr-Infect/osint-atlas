"""Automated verification script for Lab 00-01."""

from __future__ import annotations

from pathlib import Path

from osint_atlas.evidence_hash import verify_hash_list
from osint_atlas.file_metadata import extract_metadata

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-00-01"


def main() -> int:
    evidence_dir = WORK_DIR / "evidence"
    sums_file = WORK_DIR / "SHA256SUMS"
    assert evidence_dir.is_dir(), "Run setup_lab.py first."
    assert sums_file.is_file(), "Missing SHA256SUMS in lab-work/lab-00-01."

    disguised = extract_metadata(evidence_dir / "notice-attachment.txt")
    assert disguised.detected_format == "PDF", f"Expected PDF, got {disguised.detected_format}"
    assert any("Extension mismatch" in w for w in disguised.warnings), "Missing extension warning"

    passed, messages = verify_hash_list(sums_file, base_dir=evidence_dir)
    assert not passed, "Expected verification failure due to tampered-note.txt"
    assert any("OK: company-profile.json" in m for m in messages)
    assert any("OK: notice-attachment.txt" in m for m in messages)
    assert any("MISMATCH: tampered-note.txt" in m for m in messages)

    print("[PASS] Lab 00-01 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
