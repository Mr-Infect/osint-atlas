"""Automated verifier for LAB-08-03."""
from __future__ import annotations
import json
from pathlib import Path
from osint_atlas.infra_timeline import merge_infra_timeline
from osint_atlas.rdap_processor import analyze_rdap_bundle

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-03"

def main() -> int:
    rdap = analyze_rdap_bundle(json.loads((WORK_DIR / "rdap_records.json").read_text(encoding="utf-8")))
    recs = rdap["records"]  # type: ignore[index]
    assert recs[0]["privacy_or_redaction_flags"]
    assert "server hold" in recs[1]["status_alerts"]

    rir = analyze_rdap_bundle(json.loads((WORK_DIR / "rir_ip_rdap.json").read_text(encoding="utf-8")))
    assert rir["records"][1]["allocation_type"] == "REASSIGNED"  # type: ignore[index]

    hist = json.loads((WORK_DIR / "historical_dns.json").read_text(encoding="utf-8"))["history"]
    raw_rd = json.loads((WORK_DIR / "rdap_records.json").read_text(encoding="utf-8"))["records"]
    tl = merge_infra_timeline(dns_history=hist, rdap_records=raw_rd)
    assert tl["event_count"] == 9
    print("[PASS] LAB-08-03 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
