"""Automated verifier for LAB-08-01."""
from __future__ import annotations
import json
from pathlib import Path
from osint_atlas.asn_prefix_analyzer import inspect_cidr

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-01"

def main() -> int:
    inv = json.loads((WORK_DIR / "cidrs_inventory.json").read_text(encoding="utf-8"))
    results = {c: inspect_cidr(c) for c in inv["cidrs"]}
    assert results["198.51.100.193/26"]["network_address"] == "198.51.100.192"
    assert results["198.51.100.193/26"]["broadcast_address"] == "198.51.100.255"
    assert results["198.51.100.193/26"]["usable_hosts"] == 62
    assert results["192.0.2.129/28"]["usable_hosts"] == 14
    assert "RFC 6598" in str(results["100.64.5.12/24"]["classification"])
    assert "RFC 1918" in str(results["10.12.0.5/16"]["classification"])
    assert "RFC 3849" in str(results["2001:db8:42::1/48"]["classification"])
    print("[PASS] LAB-08-01 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
