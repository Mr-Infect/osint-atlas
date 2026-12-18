"""Automated verifier for LAB-08-05."""
from __future__ import annotations
from pathlib import Path
from osint_atlas.x509_inspector import inspect_x509_pem

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-05"

def main() -> int:
    p1 = inspect_x509_pem(WORK_DIR / "leaf_portal.pem", ca_bundle=WORK_DIR / "ca_chain.pem", san_warn_threshold=5)
    assert p1["ca_verify_ok"] is True
    assert "staging-api.org.example" in p1["san_dns"]  # type: ignore[operator]
    assert p1["warnings"] == []

    p2 = inspect_x509_pem(WORK_DIR / "leaf_multitenant_cdn.pem", ca_bundle=WORK_DIR / "ca_chain.pem", san_warn_threshold=5)
    assert p2["ca_verify_ok"] is True
    assert len(p2["warnings"]) >= 1  # type: ignore[arg-type]
    print("[PASS] LAB-08-05 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
