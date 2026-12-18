"""Automated verification script for LAB-02-06."""

from __future__ import annotations

import os
import shutil
import subprocess
import tarfile
from pathlib import Path

from osint_atlas.evidence_hash import verify_hash_list

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-02-06"


def main() -> int:
    ev_dir = WORK_DIR / "evidence"
    manifest_orig = ev_dir / "manifest.json"
    assert manifest_orig.is_file(), "Missing manifest.json; run osint-manifest create first."

    gpg_bin = shutil.which("gpg")
    assert gpg_bin is not None, "gpg binary is required for LAB-02-06 verification."

    enc_file = WORK_DIR / "evidence.tar.gz.gpg"
    assert enc_file.is_file(), "Missing evidence.tar.gz.gpg."
    raw_enc = enc_file.read_bytes()
    assert b"vanguard-maritime.example" not in raw_enc, "Archive appears unencrypted!"

    restored_tar = WORK_DIR / "restored" / "verified.tar.gz"
    gnupg_home = WORK_DIR / ".gnupg"
    gnupg_home.mkdir(mode=0o700, exist_ok=True)
    env = dict(os.environ, GNUPGHOME=str(gnupg_home))

    subprocess.run(
        [
            gpg_bin,
            "--batch",
            "--yes",
            "--pinentry-mode",
            "loopback",
            "--passphrase",
            "atlas-lab-demo-passphrase",
            "--decrypt",
            "-o",
            str(restored_tar),
            str(enc_file),
        ],
        check=True,
        env=env,
        capture_output=True,
    )

    extract_dir = WORK_DIR / "restored" / "extracted"
    extract_dir.mkdir(exist_ok=True)
    with tarfile.open(restored_tar, "r:gz") as tf:
        tf.extractall(extract_dir, filter="data")

    restored_manifest = extract_dir / "evidence" / "manifest.json"
    passed, messages = verify_hash_list(restored_manifest)
    assert passed, f"Restored manifest failed verification: {messages}"

    print("[PASS] LAB-02-06 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
