"""Automated verifier for LAB-09-05."""
from __future__ import annotations
import json
from pathlib import Path
from osint_atlas.ct_analyzer import analyze_ct_entries
from osint_atlas.email_forensics import analyze_eml_file

REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-09-05"

def main() -> int:
    ct = analyze_ct_entries(json.loads((WORK_DIR / "brand_ct.json").read_text("utf-8"))["entries"])
    assert "meridian-billing-verify.test" in ct["discovered_hostnames"]  # type: ignore[operator]
    eml = analyze_eml_file(WORK_DIR / "billing_spoof.eml")
    assert eml["authentication_summary"]["computed_dmarc_alignment_pass"] is False  # type: ignore[index]
    print("[PASS] LAB-09-05 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
