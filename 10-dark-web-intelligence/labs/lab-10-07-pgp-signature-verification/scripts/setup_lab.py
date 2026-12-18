#!/usr/bin/env python3
"""Setup script for LAB-10-07: OpenPGP Detached Signature Verification and Key Continuity."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-07"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-07-pgp-signature-verification"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    import shutil, subprocess, tempfile
    assert shutil.which("gpg"), "GnuPG binary required for LAB-10-07"
    gpg_home = Path(tempfile.mkdtemp(prefix="osint_lab1007_gpg_"))
    try:
        env = {"GNUPGHOME": str(gpg_home), "PATH": "/usr/bin:/bin"}
        batch = "%no-protection\nKey-Type: RSA\nKey-Length: 2048\nName-Real: Synth Actor Lab1007\nName-Email: synth1007@example.test\n%commit\n"
        subprocess.run(["gpg", "--batch", "--gen-key"], input=batch, text=True, check=True, env=env, capture_output=True)
        msg_path = WORK_DIR / "statement.txt"
        sig_path = WORK_DIR / "statement.txt.asc"
        tampered_path = WORK_DIR / "statement_tampered.txt"
        msg_path.write_text("Official canary statement: riverwatch-audit-2026-01\n", encoding="utf-8")
        tampered_path.write_text("Forged claim: riverwatch-audit-2026-99\n", encoding="utf-8")
        subprocess.run(["gpg", "--batch", "--yes", "--armor", "--detach-sign", "-o", str(sig_path), str(msg_path)], check=True, env=env, capture_output=True)
        subprocess.run(["gpg", "--batch", "--yes", "--armor", "--export", "-o", str(WORK_DIR / "pubkey.asc")], check=True, env=env, capture_output=True)
    finally:
        shutil.rmtree(gpg_home, ignore_errors=True)
    print(f"[{LAB_ID}] Created GPG signed & tampered test artifacts at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
