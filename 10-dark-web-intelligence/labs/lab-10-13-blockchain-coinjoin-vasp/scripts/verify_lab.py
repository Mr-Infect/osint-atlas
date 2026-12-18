#!/usr/bin/env python3
"""Verification script for LAB-10-13: UTXO Blockchain Tracing, CoinJoin Breaks, and VASP Handoff."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-13"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-13-blockchain-coinjoin-vasp"


def main() -> int:
    res = json.loads((WORK_DIR / "chain_analysis.json").read_text(encoding="utf-8"))
    assert len(res["coinjoin_cluster_breaks"]) >= 1, "Must flag CoinJoin cluster breaks"
    assert len(res["vasp_custodial_boundaries"]) >= 1, "Must identify VASP off-ramp custody boundary"
    assert (WORK_DIR / "chain_flow.graphml").is_file()
    print(f"[{LAB_ID}] PASS: Enforced CoinJoin CIOH breaks & VASP custody boundaries.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
