#!/usr/bin/env python3
"""Setup script for LAB-10-02: Tor v3 Onion Address Encoding and Layered Crypto Simulation."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-02"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-02-tor-onion-v3-math"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    import base64, hashlib
    # Synthetic deterministic 32-byte placeholder public key (NOT a live Ed25519 identity)
    pubkey = hashlib.sha256(b"osint-atlas-synthetic-onion-v3-seed").digest()
    version = b"\x03"
    checksum = hashlib.sha3_256(b".onion checksum" + pubkey + version).digest()[:2]
    onion_addr = base64.b32encode(pubkey + checksum + version).decode("ascii").lower() + ".onion"
    (WORK_DIR / "synthetic_onion_v3.json").write_text(
        json.dumps({"pubkey_hex": pubkey.hex(), "onion_address": onion_addr, "hops": ["Guard", "Middle", "Rendezvous"]}, indent=2),
        encoding="utf-8",
    )
    print(f"[{LAB_ID}] Generated synthetic v3 onion descriptor ({len(onion_addr)} chars) at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
