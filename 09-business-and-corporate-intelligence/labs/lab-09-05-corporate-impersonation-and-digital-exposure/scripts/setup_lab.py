"""Setup script for LAB-09-05."""
from __future__ import annotations
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-09-05"

def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    (WORK_DIR / "brand_ct.json").write_text(
        json.dumps(
            {
                "entries": [
                    {
                        "issuer": "CN=Public ACME CA",
                        "serial_number": "CORP771",
                        "not_before": "2026-12-08T00:00:00Z",
                        "san_domains": ["meridian-billing-verify.test"],
                    }
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (WORK_DIR / "billing_spoof.eml").write_text(
        "Return-Path: <ap@invoice-corp.test>\r\n"
        "Received: from mx.meridian.example ([198.51.100.30]) by store.meridian.example; Tue, 08 Dec 2026 11:00:00 +0000\r\n"
        "Authentication-Results: mx.meridian.example; spf=pass smtp.mailfrom=invoice-corp.test; dmarc=fail\r\n"
        'From: "Meridian Billing" <billing@meridian.example>\r\n'
        "Reply-To: wire@invoice-corp.test\r\n"
        "Subject: Synthetic Remittance Account Update\r\n\r\n"
        "Synthetic invoice spoofing fixture.\r\n",
        encoding="utf-8",
    )
    print(f"[OK] LAB-09-05 workspace prepared at {WORK_DIR}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
