"""Threat actor relationship graph builder filtering commodity ATT&CK & CDN supernodes.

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

COMMODITY_LOW_DIAGNOSTIC_NODES = {"T1059", "T1059.001", "T1566", "cdn-edge.test"}


def build_actor_graph(profiles: list[dict[str, object]]) -> dict[str, object]:
    """Build Actor/Intrusion-Set -> TTP/Tool/Indicator graph rejecting weak commodity merges."""
    nodes: dict[str, str] = {}
    edges: list[dict[str, str]] = []
    adj: dict[str, set[str]] = defaultdict(set)
    suppressed: set[str] = set()

    for prof in profiles:
        actor = str(prof.get("name", "unknown"))
        nodes[actor] = "intrusion-set"
        for field, ntype, rel in (
            ("ttps", "attack-pattern", "uses"),
            ("indicators", "indicator", "operates"),
            ("pgp_keys", "pgp-key", "signs_with"),
        ):
            raw_items = prof.get(field, [])
            if not isinstance(raw_items, list):
                continue
            for val in raw_items:
                vs = str(val)
                nodes[vs] = ntype
                edges.append({"source": actor, "target": vs, "rel": rel})
                if vs in COMMODITY_LOW_DIAGNOSTIC_NODES:
                    suppressed.add(vs)
                else:
                    adj[actor].add(vs)
                    adj[vs].add(actor)

    visited: set[str] = set()
    clusters: list[list[str]] = []
    for actor in sorted(n for n, t in nodes.items() if t == "intrusion-set"):
        if actor in visited:
            continue
        stack = [actor]
        comp: list[str] = []
        while stack:
            cur = stack.pop()
            if cur in visited:
                continue
            visited.add(cur)
            if nodes[cur] == "intrusion-set":
                comp.append(cur)
            for nb in adj.get(cur, ()):
                if nb not in visited:
                    stack.append(nb)
        clusters.append(sorted(comp))

    return {
        "node_count": len(nodes),
        "edge_count": len(edges),
        "suppressed_commodity_nodes": sorted(suppressed),
        "actor_clusters": clusters,
        "nodes": [{"id": k, "type": v} for k, v in sorted(nodes.items())],
        "edges": edges,
        "attribution_note": (
            "Commodity tools/TTPs suppressed; attribution requires exclusive proof."
        ),
    }


def export_actor_graphml(graph: dict[str, object], out_path: Path) -> None:
    """Export actor relationship graph to GraphML."""
    nodes: list[dict[str, str]] = graph["nodes"]  # type: ignore[assignment]
    edges: list[dict[str, str]] = graph["edges"]  # type: ignore[assignment]
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">',
        '  <key id="d0" for="node" attr.name="type" attr.type="string"/>',
        '  <graph id="ActorGraph" edgedefault="directed">',
    ]
    for n in nodes:
        lines.append(
            f'    <node id="{escape(n["id"])}"><data key="d0">{escape(n["type"])}</data></node>'
        )
    for idx, e in enumerate(edges):
        lines.append(
            f'    <edge id="e{idx}" source="{escape(e["source"])}" target="{escape(e["target"])}"/>'
        )
    lines.extend(["  </graph>", "</graphml>"])
    out_path.write_text("\n".join(lines), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dw-actors."""
    p = argparse.ArgumentParser(
        prog="osint-dw-actors",
        description="Build CTI actor relationship graph suppressing commodity base-rate nodes.",
    )
    p.add_argument("input", help="JSON file of synthetic actor profiles")
    p.add_argument("-o", "--output", default=None)
    p.add_argument("--graphml", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dw-actors."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        profs = raw.get("actors", raw) if isinstance(raw, dict) else raw
        res = build_actor_graph(profs)
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        if args.graphml:
            export_actor_graphml(res, Path(args.graphml))
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Actor graph failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
