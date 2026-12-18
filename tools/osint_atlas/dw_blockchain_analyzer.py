"""Synthetic UTXO/account blockchain transaction graph & heuristic guardrail analyzer.

Detects collaborative CoinJoin transactions and regulated VASP boundaries cleanly.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from collections.abc import Sequence
from pathlib import Path
from xml.sax.saxutils import escape

from osint_atlas.logging_utils import configure_logging


def analyze_blockchain_ledger(ledger: dict[str, object]) -> dict[str, object]:
    """Trace UTXO flows, miner fees, co-spend pairs, CoinJoin breaks & VASP hubs."""
    txs = ledger.get("transactions", [])
    labels_raw = ledger.get("labels", {})
    labels = {str(k): str(v) for k, v in labels_raw.items()} if isinstance(labels_raw, dict) else {}

    tx_summaries: list[dict[str, object]] = []
    co_spend_clusters: list[list[str]] = []
    coinjoin_breaks: list[str] = []
    edges: list[tuple[str, str, float, str]] = []
    vasp_hits: list[str] = []

    for tx in txs if isinstance(txs, list) else []:
        txid = str(tx.get("txid", "unknown"))
        ins = tx.get("inputs", [])
        outs = tx.get("outputs", [])
        in_addrs = [str(i["address"]) for i in ins] if isinstance(ins, list) else []
        out_addrs = [str(o["address"]) for o in outs] if isinstance(outs, list) else []
        total_in = (
            round(sum(float(str(i["amount"])) for i in ins), 8) if isinstance(ins, list) else 0.0
        )
        total_out = (
            round(sum(float(str(o["amount"])) for o in outs), 8) if isinstance(outs, list) else 0.0
        )
        fee = round(total_in - total_out, 8)

        # Equal-denomination multi-party output heuristic OR explicit label marks CoinJoin break.
        out_amts = (
            [round(float(str(o["amount"])), 6) for o in outs] if isinstance(outs, list) else []
        )
        amt_freq = Counter(out_amts).most_common(1)[0][1] if out_amts else 0
        is_cj = str(tx.get("tx_type", "")).lower() == "coinjoin" or (
            len(in_addrs) >= 3 and amt_freq >= 3
        )

        if is_cj:
            coinjoin_breaks.append(txid)
        elif len(set(in_addrs)) >= 2:
            co_spend_clusters.append(sorted(set(in_addrs)))

        for oa in out_addrs:
            if "vasp" in labels.get(oa, "").lower() or oa.startswith("VASP_"):
                vasp_hits.append(oa)

        for ia in in_addrs:
            for oa in out_addrs:
                edges.append((ia, oa, total_out, txid))

        tx_summaries.append(
            {
                "txid": txid,
                "total_in": total_in,
                "total_out": total_out,
                "implied_fee": fee,
                "is_coinjoin_break": is_cj,
            }
        )

    # Balance check across ledger addresses
    inflows: dict[str, float] = defaultdict(float)
    outflows: dict[str, float] = defaultdict(float)
    for tx in txs if isinstance(txs, list) else []:
        for i in tx.get("inputs", []):
            outflows[str(i["address"])] += float(str(i["amount"]))
        for o in tx.get("outputs", []):
            inflows[str(o["address"])] += float(str(o["amount"]))

    return {
        "tx_count": len(tx_summaries),
        "transactions": tx_summaries,
        "conservative_cospend_groups": co_spend_clusters,
        "coinjoin_cluster_breaks": coinjoin_breaks,
        "vasp_custodial_boundaries": sorted(set(vasp_hits)),
        "address_net_inflows": {k: round(v, 6) for k, v in sorted(inflows.items())},
        "graph_edges_count": len(edges),
        "edges": [{"from": a, "to": b, "txid": t} for a, b, _, t in edges],
        "heuristic_caveat": (
            "Co-spend heuristics break on CoinJoin/PayJoin; attribution stops at VASP deposit hubs."
        ),
    }


def export_chain_graphml(res: dict[str, object], out_path: Path) -> None:
    """Export synthetic transaction flow graph to GraphML."""
    edges: list[dict[str, str]] = res["edges"]  # type: ignore[assignment]
    nodes = sorted({e["from"] for e in edges} | {e["to"] for e in edges})
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">',
        '  <key id="d0" for="edge" attr.name="txid" attr.type="string"/>',
        '  <graph id="ChainFlow" edgedefault="directed">',
    ]
    for n in nodes:
        lines.append(f'    <node id="{escape(n)}"/>')
    for idx, e in enumerate(edges):
        lines.append(
            f'    <edge id="e{idx}" source="{escape(e["from"])}" target="{escape(e["to"])}">'
            f'<data key="d0">{escape(e["txid"])}</data></edge>'
        )
    lines.extend(["  </graph>", "</graphml>"])
    out_path.write_text("\n".join(lines), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dw-chain."""
    p = argparse.ArgumentParser(
        prog="osint-dw-chain",
        description="Trace synthetic UTXO flows, CoinJoin boundaries, and VASP hubs offline.",
    )
    p.add_argument("input", help="Synthetic blockchain JSON ledger")
    p.add_argument("--graphml", default=None)
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dw-chain."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        ledger = json.loads(Path(args.input).read_text(encoding="utf-8"))
        res = analyze_blockchain_ledger(ledger)
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        if args.graphml:
            export_chain_graphml(res, Path(args.graphml))
        return 0
    except (OSError, ValueError, KeyError) as exc:
        logger.error("Blockchain graph analysis failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
