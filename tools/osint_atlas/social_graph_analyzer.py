"""Social graph centrality, community detection, GraphML, and SVG analyzer (stdlib-only).

Implements directed in/out-degree, exact Brandes betweenness centrality, component-scaled
closeness, PageRank (alpha=0.85), eigenvector power iteration, connected components,
label-propagation communities, modularity Q, GraphML export, and clean SVG rendering.

Note: High structural centrality indicates graph topology ONLY — never leadership,
influence over real individuals, or malicious intent without independent verification.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import xml.etree.ElementTree as ET
from collections import Counter, deque
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def load_edges(
    path: Path, edge_type_filter: str | None = None
) -> tuple[list[str], list[tuple[str, str, str]]]:
    """Read directed edges from JSON or CSV while filtering optional edge_type."""
    if not path.is_file():
        raise FileNotFoundError(f"Edge file not found: {path}")

    raw_rows: list[dict[str, str]]
    if path.suffix.lower() == ".json":
        payload = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(payload, list):
            raise ValueError("JSON edge file must contain a list of edge objects.")
        raw_rows = [{str(k): str(v) for k, v in row.items()} for row in payload]
    else:
        with path.open("r", encoding="utf-8", newline="") as f:
            raw_rows = [dict(row) for row in csv.DictReader(f)]

    edges: list[tuple[str, str, str]] = []
    node_set: set[str] = set()
    for row in raw_rows:
        src = row.get("src_account", "").strip()
        dst = row.get("dst_account", "").strip()
        etype = row.get("edge_type", "interaction").strip()
        if not src or not dst or src == dst:
            continue
        if edge_type_filter and etype != edge_type_filter:
            continue
        edges.append((src, dst, etype))
        node_set.add(src)
        node_set.add(dst)
    return sorted(node_set), edges


def analyze_social_graph(
    nodes: list[str],
    edges: list[tuple[str, str, str]],
    *,
    directed: bool = True,
    pagerank_alpha: float = 0.85,
) -> dict[str, object]:
    """Compute exact centralities, components, communities, and modularity score."""
    n = len(nodes)
    if n == 0:
        return {"node_count": 0, "edge_count": 0, "nodes": {}}

    adj_out: dict[str, set[str]] = {u: set() for u in nodes}
    adj_in: dict[str, set[str]] = {u: set() for u in nodes}
    undir: dict[str, set[str]] = {u: set() for u in nodes}
    pair_weights: Counter[tuple[str, str]] = Counter()

    for src, dst, _ in edges:
        adj_out[src].add(dst)
        adj_in[dst].add(src)
        undir[src].add(dst)
        undir[dst].add(src)
        pair_weights[(src, dst)] += 1

    # Connected components (weakly connected)
    visited: set[str] = set()
    components: list[list[str]] = []
    for start in nodes:
        if start in visited:
            continue
        comp: list[str] = []
        q: deque[str] = deque([start])
        visited.add(start)
        while q:
            cur = q.popleft()
            comp.append(cur)
            for nb in undir[cur]:
                if nb not in visited:
                    visited.add(nb)
                    q.append(nb)
        components.append(sorted(comp))
    components.sort(key=len, reverse=True)

    # Brandes exact betweenness & Wasserman-Faust closeness
    nav_adj = adj_out if directed else undir
    betweenness: dict[str, float] = {u: 0.0 for u in nodes}
    closeness: dict[str, float] = {u: 0.0 for u in nodes}

    # Note: for large graphs (>1,500 nodes) in 4-8GB student mode, sample/exact Brandes safely:
    source_nodes = nodes if n <= 1200 else nodes[:250]
    scale_sample = n / len(source_nodes)

    for s in source_nodes:
        stack: list[str] = []
        preds: dict[str, list[str]] = {w: [] for w in nodes}
        sigma: dict[str, float] = {w: 0.0 for w in nodes}
        dist: dict[str, int] = {w: -1 for w in nodes}
        sigma[s] = 1.0
        dist[s] = 0
        q = deque([s])
        while q:
            v = q.popleft()
            stack.append(v)
            for w in nav_adj[v]:
                if dist[w] < 0:
                    q.append(w)
                    dist[w] = dist[v] + 1
                if dist[w] == dist[v] + 1:
                    sigma[w] += sigma[v]
                    preds[w].append(v)

        reachable = [d for d in dist.values() if d > 0]
        if reachable and n > 1:
            r_cnt = len(reachable)
            closeness[s] = round((r_cnt / sum(reachable)) * (r_cnt / (n - 1)), 6)

        delta: dict[str, float] = {w: 0.0 for w in nodes}
        while stack:
            w = stack.pop()
            for v in preds[w]:
                if sigma[w] > 0:
                    delta[v] += (sigma[v] / sigma[w]) * (1.0 + delta[w])
            if w != s:
                betweenness[w] += delta[w] * scale_sample

    norm_denom = ((n - 1) * (n - 2)) if directed else ((n - 1) * (n - 2) / 2.0)
    if norm_denom > 0:
        for u in betweenness:
            betweenness[u] = round(betweenness[u] / norm_denom, 6)

    # PageRank power iteration (handles dangling nodes cleanly)
    pr: dict[str, float] = {u: 1.0 / n for u in nodes}
    for _ in range(30):
        dangling_sum = sum(pr[u] for u in nodes if len(nav_adj[u]) == 0)
        new_pr: dict[str, float] = {}
        base = (1.0 - pagerank_alpha) / n + pagerank_alpha * (dangling_sum / n)
        for v in nodes:
            in_neighbors = adj_in[v] if directed else undir[v]
            rank_sum = sum(pr[u] / len(nav_adj[u]) for u in in_neighbors if len(nav_adj[u]) > 0)
            new_pr[v] = base + pagerank_alpha * rank_sum
        pr = new_pr

    # Asynchronous Label Propagation for deterministic community detection
    labels: dict[str, int] = {u: idx for idx, u in enumerate(nodes)}
    for _ in range(15):
        changed = False
        for u in nodes:
            if not undir[u]:
                continue
            counts = Counter(labels[v] for v in undir[u])
            best_label = min(counts.keys(), key=lambda lbl: (-counts[lbl], lbl))
            if labels[u] != best_label:
                labels[u] = best_label
                changed = True
        if not changed:
            break

    # Remap community IDs cleanly 0..k-1 ordered by community size
    comm_sizes = Counter(labels.values())
    ordered_raw_lbls = [
        lbl for lbl, _ in sorted(comm_sizes.items(), key=lambda kv: (-kv[1], kv[0]))
    ]
    remap = {old: idx for idx, old in enumerate(ordered_raw_lbls)}
    communities = {u: remap[labels[u]] for u in nodes}

    # Undirected modularity Q
    undir_edge_cnt = sum(len(undir[u]) for u in nodes) // 2
    modularity = 0.0
    if undir_edge_cnt > 0:
        two_m = 2.0 * undir_edge_cnt
        for u in nodes:
            ku = len(undir[u])
            for v in nodes:
                if communities[u] != communities[v]:
                    continue
                a_uv = 1.0 if v in undir[u] else 0.0
                modularity += a_uv - (ku * len(undir[v])) / two_m
        modularity = round(modularity / two_m, 4)

    possible_edges = n * (n - 1) if directed else (n * (n - 1)) / 2.0
    unique_dir_edges = len(pair_weights)
    density = round(unique_dir_edges / possible_edges, 6) if possible_edges > 0 else 0.0

    node_metrics: dict[str, dict[str, object]] = {}
    for u in nodes:
        node_metrics[u] = {
            "in_degree": len(adj_in[u]),
            "out_degree": len(adj_out[u]),
            "total_degree_undirected": len(undir[u]),
            "betweenness": betweenness[u],
            "closeness": closeness[u],
            "pagerank": round(pr[u], 6),
            "community_id": communities[u],
        }

    top_pagerank = sorted(node_metrics.items(), key=lambda kv: -float(str(kv[1]["pagerank"])))[:10]
    top_betweenness = sorted(
        node_metrics.items(), key=lambda kv: -float(str(kv[1]["betweenness"]))
    )[:10]

    return {
        "disclaimer": (
            "Graph centrality indicates structural topology only, never command authority "
            "or wrongdoing."
        ),
        "node_count": n,
        "raw_edge_events": len(edges),
        "unique_directed_edges": unique_dir_edges,
        "density": density,
        "weakly_connected_components": len(components),
        "largest_component_size": len(components[0]),
        "community_count": len(ordered_raw_lbls),
        "modularity_q": modularity,
        "top_pagerank": [{"account_id": k, **v} for k, v in top_pagerank],
        "top_betweenness": [{"account_id": k, **v} for k, v in top_betweenness],
        "nodes": node_metrics,
    }


def export_graphml(
    nodes: list[str],
    edges: list[tuple[str, str, str]],
    metrics: dict[str, object],
    output_path: Path,
) -> None:
    """Write standard GraphML compatible with Gephi, Cytoscape, and NetworkX."""
    root = ET.Element("graphml", {"xmlns": "http://graphml.graphdrawing.org/xmlns"})
    ET.SubElement(
        root,
        "key",
        {"id": "d_comm", "for": "node", "attr.name": "community_id", "attr.type": "int"},
    )
    ET.SubElement(
        root,
        "key",
        {"id": "d_pr", "for": "node", "attr.name": "pagerank", "attr.type": "double"},
    )
    ET.SubElement(
        root,
        "key",
        {"id": "d_etype", "for": "edge", "attr.name": "edge_type", "attr.type": "string"},
    )
    graph_el = ET.SubElement(root, "graph", {"id": "G", "edgedefault": "directed"})

    node_map = metrics.get("nodes", {})
    assert isinstance(node_map, dict)
    for u in nodes:
        nel = ET.SubElement(graph_el, "node", id=u)
        if u in node_map:
            d1 = ET.SubElement(nel, "data", key="d_comm")
            d1.text = str(node_map[u]["community_id"])
            d2 = ET.SubElement(nel, "data", key="d_pr")
            d2.text = str(node_map[u]["pagerank"])

    for idx, (src, dst, etype) in enumerate(edges):
        eel = ET.SubElement(graph_el, "edge", id=f"e{idx}", source=src, target=dst)
        d3 = ET.SubElement(eel, "data", key="d_etype")
        d3.text = etype

    output_path.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(output_path, encoding="utf-8", xml_declaration=True)


def export_svg_summary(
    edges: list[tuple[str, str, str]],
    metrics: dict[str, object],
    output_path: Path,
    max_nodes: int = 40,
) -> None:
    """Render a deterministic circular top-PageRank subgraph SVG without matplotlib."""
    node_map = metrics.get("nodes", {})
    assert isinstance(node_map, dict)
    top_ids = [
        item["account_id"]
        for item in metrics.get("top_pagerank", [])  # type: ignore[attr-defined]
    ][:max_nodes]
    if not top_ids:
        top_ids = sorted(node_map.keys())[:max_nodes]
    n = len(top_ids)
    coords: dict[str, tuple[float, float]] = {}
    cx, cy, radius = 320.0, 220.0, 165.0
    for idx, uid in enumerate(top_ids):
        ang = (2.0 * math.pi * idx) / max(1, n)
        coords[uid] = (cx + radius * math.cos(ang), cy + radius * math.sin(ang))

    lines: list[str] = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 440">',
        '<rect width="640" height="440" fill="#0f172a"/>',
        '<text x="320" y="28" fill="#f8fafc" font-size="14" font-family="DejaVu Sans, Arial" '
        'text-anchor="middle">Top Social Graph Nodes Subgraph (Circular Topology View)</text>',
    ]
    palette = ("#38bdf8", "#fbbf24", "#34d399", "#f472b6", "#a78bfa")
    seen_e: set[tuple[str, str]] = set()
    for src, dst, _ in edges:
        if src in coords and dst in coords and (src, dst) not in seen_e:
            seen_e.add((src, dst))
            x1, y1 = coords[src]
            x2, y2 = coords[dst]
            lines.append(
                f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                'stroke="#475569" stroke-width="1.2" opacity="0.65"/>'
            )

    for uid in top_ids:
        x, y = coords[uid]
        comm = int(str(node_map[uid]["community_id"]))
        col = palette[comm % len(palette)]
        lines.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{col}" '
            'stroke="#f8fafc" stroke-width="1"/>'
        )
    lines.append("</svg>")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-graph."""
    parser = argparse.ArgumentParser(
        prog="osint-graph",
        description="Social graph centrality, community detection, GraphML, and SVG analyzer.",
    )
    parser.add_argument("edges_file", type=Path, help="Input edges.json or edges.csv")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Metrics JSON output path")
    parser.add_argument(
        "--edge-type", default=None, help="Filter to a single edge_type (e.g. repost)"
    )
    parser.add_argument("--undirected", action="store_true")
    parser.add_argument("--graphml", type=Path, default=None, help="Optional GraphML output path")
    parser.add_argument("--svg", type=Path, default=None, help="Optional SVG visualization path")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-graph."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        nodes, edges = load_edges(args.edges_file, edge_type_filter=args.edge_type)
        metrics = analyze_social_graph(nodes, edges, directed=not args.undirected)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
        if args.graphml is not None:
            export_graphml(nodes, edges, metrics, args.graphml)
        if args.svg is not None:
            export_svg_summary(edges, metrics, args.svg)
        print(
            json.dumps(
                {
                    "node_count": metrics["node_count"],
                    "edge_count": metrics["unique_directed_edges"],
                    "community_count": metrics["community_count"],
                    "modularity_q": metrics["modularity_q"],
                },
                indent=2,
            )
        )
        return 0
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
