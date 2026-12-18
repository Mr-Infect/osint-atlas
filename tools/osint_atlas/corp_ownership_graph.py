"""Multi-hop corporate ownership & UBO equity graph analyzer (`Local processing`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from collections.abc import Sequence
from pathlib import Path
from xml.sax.saxutils import escape

from osint_atlas.logging_utils import configure_logging


def analyze_ownership_graph(
    edges: list[dict[str, object]],
    *,
    target: str,
    ubo_threshold_pct: float = 25.0,
) -> dict[str, object]:
    """Compute cumulative direct + indirect ownership toward `target`, flagging cycles & UBOs."""
    # Reverse adjacency: child -> list of (parent, pct, entity_type, sanctioned)
    rev: dict[str, list[tuple[str, float, str, bool]]] = defaultdict(list)
    all_nodes: dict[str, str] = {}
    for e in edges:
        owner = str(e["owner"])
        owned = str(e["owned"])
        pct = float(str(e["share_pct"]))
        otype = str(e.get("owner_type", "unknown"))
        sanc = bool(e.get("owner_sanctioned", False))
        rev[owned].append((owner, pct, otype, sanc))
        all_nodes.setdefault(owner, otype)
        all_nodes.setdefault(owned, "company")

    effective_equity: dict[str, float] = defaultdict(float)
    sanctioned_indirect: dict[str, float] = defaultdict(float)
    cycles: list[list[str]] = []

    def _dfs(cur: str, mult: float, stack: list[str]) -> None:
        for parent, pct, otype, sanc in rev.get(cur, ()):
            if parent in stack:
                cycles.append([*stack, parent])
                continue
            w = mult * (pct / 100.0)
            if otype == "natural_person" or parent not in rev:
                effective_equity[parent] += w * 100.0
            if sanc:
                sanctioned_indirect[parent] += w * 100.0
            _dfs(parent, w, [*stack, parent])

    _dfs(target, 1.0, [target])

    ubos = [
        {"owner": k, "effective_pct": round(v, 4), "owner_type": all_nodes.get(k, "unknown")}
        for k, v in sorted(effective_equity.items(), key=lambda kv: (-kv[1], kv[0]))
        if v >= ubo_threshold_pct
    ]
    all_effective = [
        {"owner": k, "effective_pct": round(v, 4), "owner_type": all_nodes.get(k, "unknown")}
        for k, v in sorted(effective_equity.items(), key=lambda kv: (-kv[1], kv[0]))
    ]
    total_sanctioned_pct = round(sum(sanctioned_indirect.values()), 4)

    return {
        "target_entity": target,
        "ubo_threshold_pct": ubo_threshold_pct,
        "confirmed_ubos": ubos,
        "all_ultimate_stakeholders": all_effective,
        "aggregate_sanctioned_equity_pct": total_sanctioned_pct,
        "ofac_50pct_rule_triggered": total_sanctioned_pct >= 50.0,
        "cycles_detected": cycles,
        "cycle_warning": bool(cycles),
        "governance_caveat": (
            "Equity below 25% can still carry decisive control via super-voting shares "
            "or veto rights."
        ),
    }


def export_corp_graphml(edges: list[dict[str, object]], out_path: Path) -> None:
    """Export ownership tree to GraphML for Gephi / NetworkX."""
    nodes = sorted({str(e["owner"]) for e in edges} | {str(e["owned"]) for e in edges})
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">',
        '  <key id="d0" for="edge" attr.name="share_pct" attr.type="double"/>',
        '  <graph id="CorpOwnership" edgedefault="directed">',
    ]
    for n in nodes:
        lines.append(f'    <node id="{escape(n)}"/>')
    for idx, e in enumerate(edges):
        s, t = escape(str(e["owner"])), escape(str(e["owned"]))
        lines.append(
            f'    <edge id="e{idx}" source="{s}" target="{t}">'
            f'<data key="d0">{float(str(e["share_pct"]))}</data></edge>'
        )
    lines.extend(["  </graph>", "</graphml>"])
    out_path.write_text("\n".join(lines), encoding="utf-8")


def export_corp_svg(res: dict[str, object], out_path: Path) -> None:
    """Render concise SVG summary of ultimate equity stakes and cycle alerts."""
    stakes: list[dict[str, object]] = res["all_ultimate_stakeholders"]  # type: ignore[assignment]
    w, h = 720, max(200, 75 + len(stakes) * 26)
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#0f172a"/>',
        f'<text x="20" y="28" fill="#f8fafc" font-family="sans-serif" font-size="14" '
        f'font-weight="bold">UBO Equity Breakdown: {escape(str(res["target_entity"]))}</text>',
    ]
    y = 58
    for row in stakes:
        pct = float(str(row["effective_pct"]))
        col = "#fbbf24" if pct >= float(str(res["ubo_threshold_pct"])) else "#94a3b8"
        lines.append(
            f'<text x="24" y="{y}" fill="{col}" font-family="monospace" font-size="12">'
            f"{escape(str(row['owner']))}: {pct:.2f}% ({escape(str(row['owner_type']))})</text>"
        )
        y += 24
    lines.append("</svg>")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-corp-graph."""
    p = argparse.ArgumentParser(
        prog="osint-corp-graph",
        description="Trace indirect UBO equity, detect circular loops, and export GraphML/SVG.",
    )
    p.add_argument("input", help="JSON ownership edge list file")
    p.add_argument("--target", required=True, help="Target corporate entity name")
    p.add_argument("--threshold", type=float, default=25.0)
    p.add_argument("-o", "--output", default=None)
    p.add_argument("--graphml", default=None)
    p.add_argument("--svg", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-corp-graph."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        edges = raw.get("edges", raw) if isinstance(raw, dict) else raw
        res = analyze_ownership_graph(edges, target=args.target, ubo_threshold_pct=args.threshold)
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        if args.graphml:
            export_corp_graphml(edges, Path(args.graphml))
        if args.svg:
            export_corp_svg(res, Path(args.svg))
        return 0
    except (OSError, ValueError, KeyError) as exc:
        logger.error("Ownership analysis failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
