#!/usr/bin/env python3
"""Setup script for LAB-10-13: UTXO Blockchain Tracing, CoinJoin Breaks, and VASP Handoff."""

from __future__ import annotations

import json
from pathlib import Path

LAB_ID = "LAB-10-13"
REPO_ROOT = Path(__file__).resolve().parents[4]
WORK_DIR = REPO_ROOT / "lab-work" / "lab-10-13-blockchain-coinjoin-vasp"


def main() -> int:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    from osint_atlas.dw_blockchain_analyzer import analyze_blockchain_ledger, export_chain_graphml
    ledger = json.loads((REPO_ROOT / "10-dark-web-intelligence" / "datasets" / "synthetic_blockchain.json").read_text(encoding="utf-8"))
    res = analyze_blockchain_ledger(ledger)
    (WORK_DIR / "chain_analysis.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    export_chain_graphml(res, WORK_DIR / "chain_flow.graphml")
    print(f"[{LAB_ID}] Generated conservative UTXO analysis at {WORK_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
