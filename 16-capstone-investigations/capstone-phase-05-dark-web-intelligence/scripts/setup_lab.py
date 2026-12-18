#!/usr/bin/env python3
"""Setup script for CAP-P5-02 Flagship Dark Web Capstone."""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from osint_atlas.dw_actor_graph import build_actor_graph
from osint_atlas.dw_blockchain_analyzer import analyze_blockchain_ledger
from osint_atlas.dw_ioc_extractor import extract_indicators
from osint_atlas.dw_stix_engine import build_indicator_bundle, ingest_stix_sqlite

CAP_ID = "CAP-P5-02"
REPO_ROOT = Path(__file__).resolve().parents[3]
WORK_DIR = REPO_ROOT / "lab-work" / "capstone-phase-05-dark-web-intelligence"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    ev = json.loads((REPO_ROOT / "16-capstone-investigations" / "capstone-phase-05-dark-web-intelligence" / "datasets" / "cap_p5_02_evidence.json").read_text(encoding="utf-8"))

    # 1. OpenPGP check via ephemeral isolated keyring
    assert shutil.which("gpg"), "GnuPG binary required for CAP-P5-02"
    gpg_home = Path(tempfile.mkdtemp(prefix="osint_capp502_gpg_"))
    try:
        env = {"GNUPGHOME": str(gpg_home), "PATH": "/usr/bin:/bin"}
        batch = "%no-protection\nKey-Type: RSA\nKey-Length: 2048\nName-Real: Riverwatch Canary\nName-Email: canary@riverwatch.test\n%commit\n"
        subprocess.run(["gpg", "--batch", "--gen-key"], input=batch, text=True, check=True, env=env, capture_output=True)
        canary = WORK_DIR / "canary.txt"
        forged = WORK_DIR / "forged.txt"
        sig = WORK_DIR / "canary.txt.asc"
        canary.write_text(ev["signed_canary"], encoding="utf-8")
        forged.write_text(ev["forged_claim"], encoding="utf-8")
        subprocess.run(["gpg", "--batch", "--yes", "--armor", "--detach-sign", "-o", str(sig), str(canary)], check=True, env=env, capture_output=True)
        subprocess.run(["gpg", "--batch", "--yes", "--armor", "--export", "-o", str(WORK_DIR / "pubkey.asc")], check=True, env=env, capture_output=True)
    finally:
        shutil.rmtree(gpg_home, ignore_errors=True)

    # 2. Integrated CTI + Graph + Blockchain + STIX execution
    iocs = extract_indicators(ev["raw_intel_notes"])
    actors = build_actor_graph(ev["actor_profiles"])
    chain = analyze_blockchain_ledger(ev["blockchain_ledger"])
    stix = build_indicator_bundle("c2-mirror.test", tlp="GREEN", confidence=65)
    stix_stats = ingest_stix_sqlite(stix, WORK_DIR / "cap_p5_02_stix.sqlite")

    out_summary = {
        "extortion_recycled_match": ev["extortion_post"]["archive_baseline_match_id"] == "DOC-2021-04",
        "iocs": iocs,
        "actors": actors,
        "chain": chain,
        "stix_stats": stix_stats,
        "evidence_sha256": hashlib.sha256((REPO_ROOT / "16-capstone-investigations" / "capstone-phase-05-dark-web-intelligence" / "datasets" / "cap_p5_02_evidence.json").read_bytes()).hexdigest(),
    }
    (WORK_DIR / "cap_p5_02_analysis.json").write_text(json.dumps(out_summary, indent=2), encoding="utf-8")
    print(f"[{CAP_ID}] Staged complete Flagship Dark Web assessment packet at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
