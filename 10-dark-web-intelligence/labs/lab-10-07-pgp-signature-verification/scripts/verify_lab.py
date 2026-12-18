#!/usr/bin/env python3
"""Verification script for LAB-10-07: OpenPGP Detached Signature Verification and Key Continuity."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-07"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-07-pgp-signature-verification"


def main() -> int:
    import shutil, subprocess, tempfile
    gpg_home = Path(tempfile.mkdtemp(prefix="osint_lab1007_ver_"))
    try:
        env = {"GNUPGHOME": str(gpg_home), "PATH": "/usr/bin:/bin"}
        subprocess.run(["gpg", "--import", str(WORK_DIR / "pubkey.asc")], check=True, env=env, capture_output=True)
        ok = subprocess.run(["gpg", "--verify", str(WORK_DIR / "statement.txt.asc"), str(WORK_DIR / "statement.txt")], env=env, capture_output=True)
        bad = subprocess.run(["gpg", "--verify", str(WORK_DIR / "statement.txt.asc"), str(WORK_DIR / "statement_tampered.txt")], env=env, capture_output=True)
        assert ok.returncode == 0, "Authentic signed statement must verify"
        assert bad.returncode != 0, "Tampered statement MUST fail OpenPGP verification"
    finally:
        shutil.rmtree(gpg_home, ignore_errors=True)
    print(f"[{LAB_ID}] PASS: OpenPGP verified authentic claim and rejected forged claim.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
