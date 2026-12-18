#!/usr/bin/env python3
"""Verification script for LAB-10-03: Tor, I2P, and Hyphanet Architecture Comparative Analysis."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-03"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-03-i2p-hyphanet-comparison"


def main() -> int:
    samples = json.loads((WORK_DIR / "overlay_samples.json").read_text(encoding="utf-8"))
    nets = {s["network"]: s for s in samples}
    assert ".onion" in nets["Tor"]["identifier"]
    assert nets["I2P"]["identifier"].endswith(".b32.i2p")
    assert "USK@" in nets["Hyphanet"]["identifier"]
    print(f"[{LAB_ID}] PASS: Classified Tor, I2P (.b32.i2p), and Hyphanet (USK@) overlay artifacts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
