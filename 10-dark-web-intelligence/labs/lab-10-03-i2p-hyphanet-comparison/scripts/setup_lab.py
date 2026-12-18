#!/usr/bin/env python3
"""Setup script for LAB-10-03: Tor, I2P, and Hyphanet Architecture Comparative Analysis."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-03"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-03-i2p-hyphanet-comparison"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    samples = [
        {"network": "Tor", "identifier": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab234d.onion", "routing": "3-hop bidirectional circuit + HSDir"},
        {"network": "I2P", "identifier": "examplehashbase32encoded52charsidentifierplaceholder.b32.i2p", "routing": "Unidirectional garlic tunnels + netDb"},
        {"network": "Hyphanet", "identifier": "USK@syntheticPublicKeyBlob,AQACAAE/riverwatch-notes/1/", "routing": "Distributed encrypted F2F/opennet datastore"},
    ]
    (WORK_DIR / "overlay_samples.json").write_text(json.dumps(samples, indent=2), encoding="utf-8")
    print(f"[{LAB_ID}] Setup complete at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
