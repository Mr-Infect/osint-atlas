"""End-to-end execution tests for all 12 Phase 2 laboratories (LAB-02-01..06 & LAB-03-01..06)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, cwd=REPO_ROOT, check=True)


def test_module_02_labs_end_to_end() -> None:
    py = sys.executable
    m02 = REPO_ROOT / "02-privacy-and-operational-security" / "labs"

    # LAB-02-01
    l21 = m02 / "lab-02-01-investigator-threat-modeling"
    _run([py, str(l21 / "scripts/setup_lab.py")])
    _run(
        [
            py,
            "-m",
            "osint_atlas.opsec_checklist",
            "--case-id",
            "CASE-2026-TM-01",
            "--adversary-tier",
            "2",
            "--collection-mode",
            "passive-and-active",
            "--handles-untrusted-docs",
            "-o",
            str(REPO_ROOT / "lab-work/lab-02-01/opsec-checklist.md"),
        ]
    )
    _run([py, str(l21 / "scripts/verify_lab.py")])

    # LAB-02-02
    l22 = m02 / "lab-02-02-browser-exposure-and-fingerprint-analysis"
    _run([py, str(l22 / "scripts/setup_lab.py")])
    _run([py, str(l22 / "scripts/verify_lab.py")])

    # LAB-02-03
    l23 = m02 / "lab-02-03-cookies-and-tracking-analysis"
    _run([py, str(l23 / "scripts/setup_lab.py")])
    _run([py, str(l23 / "scripts/verify_lab.py")])

    # LAB-02-04
    l24 = m02 / "lab-02-04-dns-and-webrtc-exposure-analysis"
    _run([py, str(l24 / "scripts/setup_lab.py")])
    _run([py, str(l24 / "scripts/verify_lab.py")])

    # LAB-02-05
    l25 = m02 / "lab-02-05-document-metadata-and-safe-handling"
    _run([py, str(l25 / "scripts/setup_lab.py")])
    _run(
        [
            py,
            "-m",
            "osint_atlas.metadata_redactor",
            "strip",
            str(REPO_ROOT / "lab-work/lab-02-05/raw/leaky-screenshot.png"),
            "-o",
            str(REPO_ROOT / "lab-work/lab-02-05/clean/clean-screenshot.png"),
        ]
    )
    _run(
        [
            py,
            "-m",
            "osint_atlas.metadata_redactor",
            "strip",
            str(REPO_ROOT / "lab-work/lab-02-05/raw/leaky-photo.jpg"),
            "-o",
            str(REPO_ROOT / "lab-work/lab-02-05/clean/clean-photo.jpg"),
        ]
    )
    _run([py, str(l25 / "scripts/verify_lab.py")])

    # LAB-02-06
    l26 = m02 / "lab-02-06-encrypted-evidence-management"
    _run([py, str(l26 / "scripts/setup_lab.py")])
    _run(
        [
            py,
            "-m",
            "osint_atlas.manifest_gen",
            "create",
            str(REPO_ROOT / "lab-work/lab-02-06/evidence"),
            "--case-id",
            "CASE-2026-ENC-06",
            "--collector",
            "pytest-runner",
        ]
    )
    _run(
        [
            "tar",
            "-czf",
            str(REPO_ROOT / "lab-work/lab-02-06/evidence.tar.gz"),
            "-C",
            str(REPO_ROOT / "lab-work/lab-02-06"),
            "evidence",
        ]
    )
    _run(
        [
            "gpg",
            "--batch",
            "--yes",
            "--pinentry-mode",
            "loopback",
            "--passphrase",
            "atlas-lab-demo-passphrase",
            "--symmetric",
            "--cipher-algo",
            "AES256",
            "-o",
            str(REPO_ROOT / "lab-work/lab-02-06/evidence.tar.gz.gpg"),
            str(REPO_ROOT / "lab-work/lab-02-06/evidence.tar.gz"),
        ]
    )
    _run([py, str(l26 / "scripts/verify_lab.py")])


def test_module_03_labs_end_to_end() -> None:
    py = sys.executable
    m03 = REPO_ROOT / "03-advanced-search-and-discovery" / "labs"
    for lab_name in (
        "lab-03-01-advanced-search-query-construction",
        "lab-03-02-search-engine-result-comparison",
        "lab-03-03-historical-website-reconstruction",
        "lab-03-04-public-document-discovery-and-validation",
        "lab-03-05-multilingual-information-verification",
        "lab-03-06-research-pivoting-and-circular-reporting",
    ):
        lab_dir = m03 / lab_name
        _run([py, str(lab_dir / "scripts/setup_lab.py")])
        _run([py, str(lab_dir / "scripts/verify_lab.py")])
