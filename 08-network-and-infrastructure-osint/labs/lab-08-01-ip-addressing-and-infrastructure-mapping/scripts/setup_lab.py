"""Setup script for LAB-08-01."""
from __future__ import annotations
import json
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-01"

def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    inventory = {
        "scope_note": "All prefixes strictly RFC 5737 / 3849 / 6598 / 1918 safe fixtures.",
        "cidrs": [
            "198.51.100.193/26",
            "192.0.2.129/28",
            "100.64.5.12/24",
            "10.12.0.5/16",
            "2001:db8:42::1/48",
        ],
    }
    (WORK_DIR / "cidrs_inventory.json").write_text(json.dumps(inventory, indent=2), encoding="utf-8")
    print(f"[OK] LAB-08-01 workspace prepared at {WORK_DIR}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
