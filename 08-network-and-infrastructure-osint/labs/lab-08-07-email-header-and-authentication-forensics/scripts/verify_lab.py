"""Automated verifier for LAB-08-07."""
from __future__ import annotations
from pathlib import Path
from osint_atlas.email_forensics import analyze_eml_file

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-08-07"

def main() -> int:
    bad = analyze_eml_file(WORK_DIR / "notice_impersonation.eml")
    bad_auth = bad["authentication_summary"]
    assert bad_auth["spf"] == "pass"  # type: ignore[index]
    assert bad_auth["computed_dmarc_alignment_pass"] is False  # type: ignore[index]
    assert len(bad["impersonation_or_tamper_cues"]) >= 4  # type: ignore[arg-type]

    good = analyze_eml_file(WORK_DIR / "legitimate_forwarded.eml")
    good_auth = good["authentication_summary"]
    assert good_auth["spf"] == "softfail"  # type: ignore[index]
    assert good_auth["computed_dmarc_alignment_pass"] is True  # type: ignore[index]
    print("[PASS] LAB-08-07 checks succeeded.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
