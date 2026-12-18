"""Automated verifier for LAB-09-01."""
from __future__ import annotations
import json
from pathlib import Path
from osint_atlas.corp_record_normalizer import normalize_corporate_records, validate_lei

REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-09-01"

def main() -> int:
    rows = json.loads((WORK_DIR / "synthetic_corporates.json").read_text("utf-8"))["entities"]
    res = normalize_corporate_records(rows, agent_hub_threshold=3)
    assert res["record_count"] == 4
    assert "meridian freight solutions" in res["name_collision_groups"]  # type: ignore[operator]
    assert res["shared_registered_agent_hubs"]
    assert validate_lei("5493001KJTIIGC8Y1R12")["valid"] is True
    assert validate_lei("5493001KJTIIGC8Y1R99")["valid"] is False
    print("[PASS] LAB-09-01 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
