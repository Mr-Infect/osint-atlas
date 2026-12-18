"""Integration tests for Phase 5 integrated capstones (CAP-P5-01..03) and file integrity."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from osint_atlas.curriculum_validator import REQUIRED_LAB_FILES

REPO_ROOT = Path(__file__).resolve().parents[1]
CAP_ROOT = REPO_ROOT / "16-capstone-investigations"


def test_phase5_capstones_run_and_verify() -> None:
    slugs = (
        "capstone-phase-05-corporate-due-diligence",
        "capstone-phase-05-dark-web-intelligence",
        "capstone-phase-05-wireless-intelligence",
    )
    for slug in slugs:
        cdir = CAP_ROOT / slug
        assert cdir.is_dir()
        for req in REQUIRED_LAB_FILES:
            assert (cdir / req).is_file(), f"Missing {req} in {slug}"
        assert (cdir / "rubric.md").is_file()
        assert (cdir / "example_report.md").is_file()

        subprocess.run(
            [sys.executable, str(cdir / "scripts" / "setup_lab.py")], cwd=REPO_ROOT, check=True
        )
        res = subprocess.run(
            [sys.executable, str(cdir / "scripts" / "verify_lab.py")],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        assert "PASS:" in res.stdout
