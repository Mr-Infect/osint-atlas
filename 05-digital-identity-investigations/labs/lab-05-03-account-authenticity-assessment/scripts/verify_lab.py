"""Automated verification script for LAB-05-03."""

from __future__ import annotations

import json
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-05-03"


def classify_profile(p: dict[str, object]) -> str:
    if p.get("bidirectional_org_link"):
        return "confirmed_authentic"
    if p.get("explicit_parody_label") and not p.get("requests_off_platform_wire"):
        return "non_deceptive_parody"
    if p.get("historical_topic_pivot") and not p.get("bidirectional_org_link"):
        return "compromised_repurposed_impersonation"
    return "adversarial_impersonation"


def main() -> int:
    case_file = WORK_DIR / "authenticity_case.json"
    assert case_file.is_file(), "Run setup_lab.py first."
    data = json.loads(case_file.read_text(encoding="utf-8"))
    verdicts = {str(p["profile_id"]): classify_profile(p) for p in data["profiles"]}
    assert verdicts == {
        "PROF-A": "adversarial_impersonation",
        "PROF-B": "confirmed_authentic",
        "PROF-C": "compromised_repurposed_impersonation",
        "PROF-D": "non_deceptive_parody",
    }, f"Unexpected verdicts: {verdicts}"
    (WORK_DIR / "verdicts.json").write_text(json.dumps(verdicts, indent=2), encoding="utf-8")
    print("[PASS] LAB-05-03 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
