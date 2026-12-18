"""Provenance-backed All-Source Intelligence Graph & Centrality Analyzer (`Local processing`).

Builds typed entity-relationship graphs in pure Python stdlib, preserves edge evidence_ref
provenance, computes BFS shortest paths, connected components, Degree, Closeness, Brandes
Betweenness centrality, and PageRank, and exports standard GraphML for Gephi / NetworkX.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict, deque
from collections.abc import Sequence
from pathlib import Path
from xml.sax.saxutils import escape

from osint_atlas.logging_utils import configure_logging


def analyze_intelligence_graph(
    nodes: list[dict[str, object]], edges: list[dict[str, object]], *, directed: bool = True
) -> dict[str, object]:
    """Compute provenance-verified graph topology, components, centrality, and PageRank."""
    node_meta: dict[str, dict[str, object]] = {}
    for n in nodes:
        nid = str(n["id"])
        node_meta[nid] = {
            "id": nid,
            "type": str(n.get("type", "entity")),
            "label": str(n.get("label", nid)),
        }

    out_adj: dict[str, set[str]] = defaultdict(set)
    undir_adj: dict[str, set[str]] = defaultdict(set)
    clean_edges: list[dict[str, object]] = []

    for e in edges:
        src = str(e["source"])
        dst = str(e["target"])
        prov = str(e.get("evidence_ref", "")).strip()
        if not prov:
            raise ValueError(f"Edge {src} -> {dst} rejected: missing mandatory 'evidence_ref'.")
        node_meta.setdefault(src, {"id": src, "type": "entity", "label": src})
        node_meta.setdefault(dst, {"id": dst, "type": "entity", "label": dst})
        out_adj[src].add(dst)
        if not directed:
            out_adj[dst].add(src)
        undir_adj[src].add(dst)
        undir_adj[dst].add(src)
        clean_edges.append(
            {
                "source": src,
                "target": dst,
                "rel_type": str(e.get("rel_type", "related_to")),
                "evidence_ref": prov,
                "confidence": str(e.get("confidence", "moderate")),
            }
        )

    n_ids = sorted(node_meta)
    n_count = len(n_ids)
    # Weakly connected components
    visited: set[str] = set()
    components: list[list[str]] = []
    for nid in n_ids:
        if nid in visited:
            continue
        q: deque[str] = deque([nid])
        comp: list[str] = []
        visited.add(nid)
        while q:
            cur = q.popleft()
            comp.append(cur)
            for nb in sorted(undir_adj[cur]):
                if nb not in visited:
                    visited.add(nb)
                    q.append(nb)
        components.append(sorted(comp))

    # Undirected Brandes Betweenness + Closeness
    betweenness: dict[str, float] = {v: 0.0 for v in n_ids}
    closeness: dict[str, float] = {v: 0.0 for v in n_ids}
    for s in n_ids:
        stack: list[str] = []
        pred: dict[str, list[str]] = {w: [] for w in n_ids}
        sigma: dict[str, int] = {t: 0 for t in n_ids}
        sigma[s] = 1
        dist: dict[str, int] = {t: -1 for t in n_ids}
        dist[s] = 0
        dq: deque[str] = deque([s])
        while dq:
            v = dq.popleft()
            stack.append(v)
            for w in sorted(undir_adj[v]):
                if dist[w] < 0:
                    dq.append(w)
                    dist[w] = dist[v] + 1
                if dist[w] == dist[v] + 1:
                    sigma[w] += sigma[v]
                    pred[w].append(v)

        reachable_dists = [d for d in dist.values() if d > 0]
        if reachable_dists and n_count > 1:
            closeness[s] = round(
                (len(reachable_dists) / sum(reachable_dists))
                * (len(reachable_dists) / (n_count - 1)),
                4,
            )

        delta: dict[str, float] = {t: 0.0 for t in n_ids}
        while stack:
            w = stack.pop()
            for v in pred[w]:
                if sigma[w] > 0:
                    delta[v] += (sigma[v] / sigma[w]) * (1.0 + delta[w])
            if w != s:
                betweenness[w] += delta[w]

    norm_denom = ((n_count - 1) * (n_count - 2)) if n_count > 2 else 1.0
    # Power-iteration PageRank
    pr: dict[str, float] = {v: (1.0 / n_count if n_count else 0.0) for v in n_ids}
    damping = 0.85
    for _ in range(30):
        nxt = {v: (1.0 - damping) / n_count for v in n_ids} if n_count else {}
        dangling_sum = sum(pr[v] for v in n_ids if not out_adj[v])
        for v in n_ids:
            nxt[v] += damping * (dangling_sum / n_count if n_count else 0.0)
        for u in n_ids:
            if out_adj[u]:
                share = damping * pr[u] / len(out_adj[u])
                for w in out_adj[u]:
                    nxt[w] += share
        pr = nxt

    metrics: dict[str, dict[str, float | int]] = {}
    for v in n_ids:
        metrics[v] = {
            "total_degree": len(undir_adj[v]),
            "betweenness": round(betweenness[v] / norm_denom, 4),
            "closeness": closeness[v],
            "pagerank": round(pr[v], 4),
        }

    return {
        "node_count": n_count,
        "edge_count": len(clean_edges),
        "connected_components": components,
        "node_metrics": metrics,
        "nodes": [node_meta[v] for v in n_ids],
        "edges": clean_edges,
        "centrality_caveat": (
            "Structural centrality identifies topological hubs and brokers—NOT culpability, "
            "command authority, or wrongdoing."
        ),
    }


def export_intel_graphml(graph_res: dict[str, object], out_path: Path) -> None:
    """Write provenance-preserving GraphML cleanly for Gephi / NetworkX."""
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">',
        '  <key id="ntype" for="node" attr.name="type" attr.type="string"/>',
        '  <key id="rel" for="edge" attr.name="rel_type" attr.type="string"/>',
        '  <key id="prov" for="edge" attr.name="evidence_ref" attr.type="string"/>',
        '  <graph id="OSINT_ATLAS_KG" edgedefault="directed">',
    ]
    raw_nodes = graph_res.get("nodes", [])
    if isinstance(raw_nodes, list):
        for n in raw_nodes:
            if isinstance(n, dict):
                nid = escape(str(n["id"]))
                ntype = escape(str(n.get("type", "entity")))
                lines.append(f'    <node id="{nid}"><data key="ntype">{ntype}</data></node>')
    raw_edges = graph_res.get("edges", [])
    if isinstance(raw_edges, list):
        for idx, e in enumerate(raw_edges, start=1):
            if isinstance(e, dict):
                s = escape(str(e["source"]))
                t = escape(str(e["target"]))
                r = escape(str(e.get("rel_type", "related_to")))
                p = escape(str(e.get("evidence_ref", "")))
                lines.append(
                    f'    <edge id="e{idx}" source="{s}" target="{t}">'
                    f'<data key="rel">{r}</data><data key="prov">{p}</data></edge>'
                )
    lines.extend(["  </graph>", "</graphml>"])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-intel-graph."""
    p = argparse.ArgumentParser(
        prog="osint-intel-graph",
        description="Analyze provenance-backed OSINT knowledge graphs and export GraphML.",
    )
    p.add_argument("input", help="JSON file containing 'nodes' and 'edges'")
    p.add_argument("--graphml", default=None, help="Optional GraphML output path")
    p.add_argument("-o", "--output", default=None, help="Optional JSON metrics output path")
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-intel-graph."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        res = analyze_intelligence_graph(raw.get("nodes", []), raw.get("edges", []))
        if args.graphml:
            export_intel_graphml(res, Path(args.graphml))
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out + "\n", encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        logger.error("Knowledge graph analysis failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
