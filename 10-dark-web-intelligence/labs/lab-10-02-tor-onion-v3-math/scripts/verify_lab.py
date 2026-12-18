#!/usr/bin/env python3
"""Verification script for LAB-10-02: Tor v3 Onion Address Encoding and Layered Crypto Simulation."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-02"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-02-tor-onion-v3-math"


def main() -> int:
    import base64, hashlib
    doc = json.loads((WORK_DIR / "synthetic_onion_v3.json").read_text(encoding="utf-8"))
    addr = doc["onion_address"]
    assert addr.endswith(".onion") and len(addr.removesuffix(".onion")) == 56, "v3 onion must be 56 base32 chars"
    raw = base64.b32decode(addr.removesuffix(".onion").upper())
    pub, chk, ver = raw[:32], raw[32:34], raw[34:35]
    expected = hashlib.sha3_256(b".onion checksum" + pub + ver).digest()[:2]
    assert ver == b"\x03" and chk == expected, "SHA3-256 Proposal 224 checksum mismatch"
    print(f"[{LAB_ID}] PASS: Validated 56-char Proposal 224 v3 onion checksum offline.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
