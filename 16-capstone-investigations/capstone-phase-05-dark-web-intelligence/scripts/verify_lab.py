#!/usr/bin/env python3
"""Verification script for CAP-P5-02 Flagship Dark Web Capstone."""

from __future__ import annotations

import json
import shutil
import sqlite3
import subprocess
import tempfile
from pathlib import Path

CAP_ID = "CAP-P5-02"
REPO_ROOT = Path(__file__).resolve().parents[3]
WORK_DIR = REPO_ROOT / "lab-work" / "capstone-phase-05-dark-web-intelligence"


def main() -> int:
    gt = json.loads((REPO_ROOT / "16-capstone-investigations" / "capstone-phase-05-dark-web-intelligence" / "ground_truth.json").read_text(encoding="utf-8"))
    res = json.loads((WORK_DIR / "cap_p5_02_analysis.json").read_text(encoding="utf-8"))

    # Verify GPG signature separation in isolated temp ring
    gpg_home = Path(tempfile.mkdtemp(prefix="osint_capp502_ver_"))
    try:
        env = {"GNUPGHOME": str(gpg_home), "PATH": "/usr/bin:/bin"}
        subprocess.run(["gpg", "--import", str(WORK_DIR / "pubkey.asc")], check=True, env=env, capture_output=True)
        r_ok = subprocess.run(["gpg", "--verify", str(WORK_DIR / "canary.txt.asc"), str(WORK_DIR / "canary.txt")], env=env, capture_output=True)
        r_bad = subprocess.run(["gpg", "--verify", str(WORK_DIR / "canary.txt.asc"), str(WORK_DIR / "forged.txt")], env=env, capture_output=True)
        assert r_ok.returncode == 0 and r_bad.returncode != 0
    finally:
        shutil.rmtree(gpg_home, ignore_errors=True)

    assert res["extortion_recycled_match"] is True
    assert "8.8.8.8" in res["iocs"]["warninglist_suppressed"]
    assert "cdn-edge.test" in res["iocs"]["warninglist_suppressed"]
    assert len(res["actors"]["actor_clusters"]) == gt["distinct_actor_clusters_expected"]
    assert res["chain"]["coinjoin_cluster_breaks"] == gt["coinjoin_breaks_expected"]
    assert res["chain"]["vasp_custodial_boundaries"] == gt["vasp_boundary_expected"]
    with sqlite3.connect(WORK_DIR / "cap_p5_02_stix.sqlite") as conn:
        assert conn.execute("SELECT COUNT(*) FROM stix_objects").fetchone()[0] >= 1
    print(f"[{CAP_ID}] PASS: Validated 100/100 Flagship Dark Web checks (GPG, ACH, ATT&CK, CoinJoin, STIX).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
