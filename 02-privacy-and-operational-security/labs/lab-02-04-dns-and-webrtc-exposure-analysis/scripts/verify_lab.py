"""Automated verification script for LAB-02-04."""

from __future__ import annotations

import json
from pathlib import Path

from osint_atlas.dns_log_analyzer import analyze_dns_log

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-02-04"


def main() -> int:
    report = analyze_dns_log(WORK_DIR / "sanitized-dns.log")
    assert report.queries_parsed == 4
    assert report.plaintext_do53_count == 2
    assert report.canary_suspect_count == 1
    assert len(report.findings) >= 3

    ice = json.loads((WORK_DIR / "webrtc-ice-candidates.json").read_text(encoding="utf-8"))
    srflx = [c for c in ice["ice_candidates"] if c["type"] == "srflx"]
    assert len(srflx) == 1 and srflx[0]["exposed_ip"] == "198.51.100.25"

    print("[PASS] LAB-02-04 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
