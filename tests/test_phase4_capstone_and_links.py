"""End-to-end execution test for CAP-P4-01 capstone and Phase 4 SVG/documentation assets."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_phase4_capstone_end_to_end() -> None:
    py = sys.executable
    cap = REPO_ROOT / "16-capstone-investigations" / "capstone-phase-04-multimedia-infrastructure"
    try:
        subprocess.run([py, str(cap / "scripts" / "setup_lab.py")], cwd=REPO_ROOT, check=True)
        subprocess.run([py, str(cap / "scripts" / "verify_lab.py")], cwd=REPO_ROOT, check=True)
    finally:
        shutil.rmtree(REPO_ROOT / "lab-work" / "cap-p4-01", ignore_errors=True)
        lw = REPO_ROOT / "lab-work"
        if lw.is_dir() and not any(lw.iterdir()):
            lw.rmdir()


def test_phase4_svgs_and_core_docs_exist() -> None:
    m07 = REPO_ROOT / "07-image-video-and-geospatial-osint"
    m08 = REPO_ROOT / "08-network-and-infrastructure-osint"
    assert len(list((m07 / "lessons").glob("07-*.md"))) == 18
    assert len(list((m08 / "lessons").glob("08-*.md"))) == 18
    assert len(list((m07 / "assets").glob("*.svg"))) >= 4
    assert len(list((m08 / "assets").glob("*.svg"))) >= 4
    assert len(list((m07 / "tools").glob("*.md"))) == 23
    assert len(list((m08 / "tools").glob("*.md"))) == 27
