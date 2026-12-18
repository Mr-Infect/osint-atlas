"""Infrastructure correlation graph builder with CDN/supernode false-attribution filtering.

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


def build_infra_graph(
    assets: list[dict[str, object]],
    *,
    supernode_degree_threshold: int = 4,
) -> dict[str, object]:
    """Construct heterogeneous Domain-IP-ASN-Cert graph, isolating shared CDN/NS supernodes."""
    nodes: dict[str, dict[str, object]] = {}
    edges: list[dict[str, object]] = []
    infra_degree: dict[str, int] = defaultdict(int)
    explicit_shared: set[str] = set()

    def _add_node(nid: str, ntype: str, shared: bool = False) -> None:
        if nid not in nodes:
            nodes[nid] = {"id": nid, "type": ntype, "explicit_shared": shared}
        elif shared:
            nodes[nid]["explicit_shared"] = True
        if shared:
            explicit_shared.add(nid)

    for a in assets:
        dom = str(a.get("hostname", "")).lower().strip(".")
        if not dom:
            continue
        _add_node(dom, "domain")
        is_cdn = bool(a.get("hosting_model") == "shared_cdn_edge" or a.get("shared_cdn"))

        raw_ips = a.get("ips")
        ip_vals = (
            [str(x) for x in raw_ips]
            if isinstance(raw_ips, list)
            else ([str(a["ip"])] if a.get("ip") else [])
        )
        for ip in ip_vals:
            _add_node(ip, "ip", shared=is_cdn)
            infra_degree[ip] += 1
            edges.append({"source": dom, "target": ip, "rel": "resolves_to"})

        if a.get("asn"):
            asn = str(a["asn"]).upper()
            _add_node(asn, "asn", shared=is_cdn)
            infra_degree[asn] += 1
            edges.append({"source": dom, "target": asn, "rel": "routed_by"})

        if a.get("cert_serial"):
            cser = f"cert:{a['cert_serial']}"
            multi_san = bool(a.get("multi_tenant_cert", False))
            _add_node(cser, "certificate", shared=multi_san)
            infra_degree[cser] += 1
            edges.append({"source": dom, "target": cser, "rel": "presents_cert"})

        if a.get("nameserver"):
            ns = str(a["nameserver"]).lower().strip(".")
            shared_ns = bool(a.get("shared_registrar_ns", False))
            _add_node(ns, "nameserver", shared=shared_ns)
            infra_degree[ns] += 1
            edges.append({"source": dom, "target": ns, "rel": "delegated_to"})

    supernodes = {
        nid
        for nid, ndata in nodes.items()
        if ndata["type"] != "domain"
        and (nid in explicit_shared or infra_degree.get(nid, 0) >= supernode_degree_threshold)
    }
    for nid in supernodes:
        nodes[nid]["excluded_supernode"] = True

    # Compute conservative attribution clusters using non-supernode bridge edges ONLY.
    adj: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        s, t = str(e["source"]), str(e["target"])
        if s in supernodes or t in supernodes:
            continue
        adj[s].add(t)
        adj[t].add(s)

    visited: set[str] = set()
    clusters: list[list[str]] = []
    for nid, ndata in sorted(nodes.items()):
        if ndata["type"] != "domain" or nid in visited:
            continue
        stack = [nid]
        dom_cluster: list[str] = []
        while stack:
            cur = stack.pop()
            if cur in visited:
                continue
            visited.add(cur)
            if nodes[cur]["type"] == "domain":
                dom_cluster.append(cur)
            for nb in adj.get(cur, ()):
                if nb not in visited:
                    stack.append(nb)
        clusters.append(sorted(dom_cluster))

    return {
        "node_count": len(nodes),
        "edge_count": len(edges),
        "excluded_supernodes": sorted(supernodes),
        "conservative_domain_clusters": [c for c in clusters if c],
        "nodes": list(nodes.values()),
        "edges": edges,
        "attribution_note": (
            "High-degree CDNs, shared registrar NS, and multi-tenant certs are excluded."
        ),
    }


def export_infra_graphml(graph: dict[str, object], out_path: Path) -> None:
    """Export infrastructure graph to NetworkX/Gephi-compatible GraphML."""
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">',
        '  <key id="d0" for="node" attr.name="type" attr.type="string"/>',
        '  <key id="d1" for="edge" attr.name="rel" attr.type="string"/>',
        '  <graph id="InfraGraph" edgedefault="directed">',
    ]
    nodes_list: list[dict[str, object]] = graph["nodes"]  # type: ignore[assignment]
    edges_list: list[dict[str, object]] = graph["edges"]  # type: ignore[assignment]
    for n in nodes_list:
        nid_esc = escape(str(n["id"]))
        ntype_esc = escape(str(n["type"]))
        lines.append(f'    <node id="{nid_esc}"><data key="d0">{ntype_esc}</data></node>')
    for idx, e in enumerate(edges_list):
        src_esc = escape(str(e["source"]))
        tgt_esc = escape(str(e["target"]))
        rel_esc = escape(str(e["rel"]))
        lines.append(
            f'    <edge id="e{idx}" source="{src_esc}" target="{tgt_esc}">'
            f'<data key="d1">{rel_esc}</data></edge>'
        )
    lines.extend(["  </graph>", "</graphml>"])
    out_path.write_text("\n".join(lines), encoding="utf-8")


def export_infra_svg(graph: dict[str, object], out_path: Path) -> None:
    """Render readable summary diagram highlighting excluded shared supernodes."""
    nodes: list[dict[str, object]] = graph["nodes"]  # type: ignore[assignment]
    w, h = 760, max(220, 48 + len(nodes) * 26)
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#0f172a"/>',
        '<text x="20" y="28" fill="#f8fafc" font-family="sans-serif" font-size="14" '
        'font-weight="bold">Infrastructure Correlation Summary</text>',
    ]
    y = 54
    for n in nodes[:40]:
        sup = bool(n.get("excluded_supernode"))
        col = "#f87171" if sup else ("#38bdf8" if n["type"] == "domain" else "#4ade80")
        tag = " [EXCLUDED SUPERNODE]" if sup else ""
        label = f"[{escape(str(n['type']))}] {escape(str(n['id']))}{tag}"
        svg.append(
            f'<text x="24" y="{y}" fill="{col}" font-family="monospace" '
            f'font-size="11">{label}</text>'
        )
        y += 22
    svg.append("</svg>")
    out_path.write_text("\n".join(svg), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-infra-graph."""
    p = argparse.ArgumentParser(
        prog="osint-infra-graph",
        description="Build weighted infrastructure graph filtering CDN/multi-tenant supernodes.",
    )
    p.add_argument("--inventory", required=True, help="JSON inventory/assets file")
    p.add_argument("--supernode-threshold", type=int, default=4)
    p.add_argument("--export-json", required=True, help="Write graph JSON summary")
    p.add_argument("--graphml", default=None, help="Optional GraphML export path")
    p.add_argument("--svg", default=None, help="Optional SVG visualization path")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-infra-graph."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        raw = json.loads(Path(args.inventory).read_text(encoding="utf-8"))
        assets = raw.get("assets", raw) if isinstance(raw, dict) else raw
        g = build_infra_graph(assets, supernode_degree_threshold=args.supernode_threshold)
        Path(args.export_json).write_text(json.dumps(g, indent=2), encoding="utf-8")
        if args.graphml:
            export_infra_graphml(g, Path(args.graphml))
        if args.svg:
            export_infra_svg(g, Path(args.svg))
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Infrastructure graph failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
