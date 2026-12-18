"""Automated verification script for LAB-05-04."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = LAB_DIR.parents[2]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-05-04"

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def main() -> int:
    feed_path = WORK_DIR / "hibp_mock_feed.json"
    assert feed_path.is_file(), "Run setup_lab.py first."
    feed = json.loads(feed_path.read_text(encoding="utf-8"))
    assert feed["domain_auth_txt"] == "osint-atlas-verify=nwc-2026-ok"

    roster: dict[str, dict[str, object]] = feed["roster"]
    domain = str(feed["authorized_domain"])
    triage: dict[str, list[str]] = {
        "critical": [],
        "low_phishing": [],
        "disabled_verify": [],
        "out_of_scope": [],
    }
    for hit in feed["breach_hits"]:
        addr = str(hit["email"])
        if not addr.endswith(f"@{domain}"):
            triage["out_of_scope"].append(addr)
            continue
        emp = roster.get(addr, {})
        if emp.get("status") != "active":
            triage["disabled_verify"].append(addr)
        elif "Passwords" in hit["data_classes"] and not emp.get("mfa_enforced"):
            triage["critical"].append(addr)
        else:
            triage["low_phishing"].append(addr)

    assert triage["critical"] == ["morgan.ellis@northwind-civic.example"]
    assert triage["low_phishing"] == ["alex.chen@northwind-civic.example"]
    assert triage["disabled_verify"] == ["former.staff@northwind-civic.example"]
    assert triage["out_of_scope"] == ["bystander@example.org"]

    # Local k-anonymity range check
    digest = hashlib.sha1(b"synthetic-demo-token-2026").hexdigest().upper()
    prefix, suffix = digest[:5], digest[5:]
    range_lines = (WORK_DIR / f"range_{prefix}.txt").read_text(encoding="utf-8").splitlines()
    matches = [ln for ln in range_lines if ln.startswith(f"{suffix}:")]
    assert len(matches) == 1 and matches[0].endswith(":42")

    raw_note = (
        f"Critical password rotation + MFA required for {', '.join(triage['critical'])}. "
        f"Out-of-scope bystander {', '.join(triage['out_of_scope'])} ignored."
    )
    redacted_bystander = EMAIL_RE.sub("[REDACTED-EMAIL]", "bystander@example.org")
    header = (
        "# Authorized Exposure Triage Report\n\n"
        "- Critical Action: Force password reset, revoke sessions, enforce phishing-resistant MFA.\n"
        f"- Out-of-Scope Scrub Check: {redacted_bystander}\n"
    )
    (WORK_DIR / "incident-report-redacted.md").write_text(header, encoding="utf-8")
    assert "bystander@example.org" not in header and "[REDACTED-EMAIL]" in header
    assert raw_note

    print("[PASS] LAB-05-04 checks succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
