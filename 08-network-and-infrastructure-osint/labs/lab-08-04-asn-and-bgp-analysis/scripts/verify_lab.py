"""Automated verifier for LAB-08-04."""
from __future__ import annotations
import json
from pathlib import Path
from osint_atlas.asn_prefix_analyzer import validate_bgp_against_roas

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-04"

def main() -> int:
    routes = json.loads((WORK_DIR / "bgp_routes.json").read_text(encoding="utf-8"))["routes"]
    roas = json.loads((WORK_DIR / "rpki_roas.json").read_text(encoding="utf-8"))["roas"]
    res = validate_bgp_against_roas(routes, roas)
    by_pref = {r["prefix"]: r for r in res["routes"]}  # type: ignore[attr-defined]
    assert by_pref["198.51.100.0/24"]["rpki_rov_state"] == "valid"
    assert by_pref["198.51.100.0/25"]["rpki_rov_state"] == "invalid_length"
    assert by_pref["198.51.100.0/25"]["origin_prepend_count"] == 1
    assert by_pref["198.51.100.128/25"]["rpki_rov_state"] == "invalid_asn"
    assert by_pref["203.0.113.0/24"]["rpki_rov_state"] == "not_found"
    print("[PASS] LAB-08-04 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
