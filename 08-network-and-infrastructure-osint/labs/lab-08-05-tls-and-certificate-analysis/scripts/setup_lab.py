"""Setup script for LAB-08-05."""
from __future__ import annotations
import shutil
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-05"
CERT_DIR = REPO_ROOT / "08-network-and-infrastructure-osint" / "datasets" / "synthetic_certs"

def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    for fn in ("ca_chain.pem", "leaf_portal.pem", "leaf_multitenant_cdn.pem", "root_ca.pem"):
        shutil.copy2(CERT_DIR / fn, WORK_DIR / fn)
    print(f"[OK] LAB-08-05 workspace prepared at {WORK_DIR}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
