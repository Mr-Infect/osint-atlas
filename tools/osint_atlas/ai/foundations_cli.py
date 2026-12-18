"""CLI helper for Module 18 (AI Foundations, BPE Tokenization, Attention & Embeddings).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence

from osint_atlas.ai.embeddings import (
    DeterministicHashEmbedder,
    SimpleBPETokenizer,
    estimate_context_budget,
    scaled_dot_product_attention,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="osint-ai-foundations",
        description="Module 18 educational CLI for BPE tokenization, attention math, and embeddings.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    tok_p = sub.add_parser("tokenize", help="Train educational BPE and tokenize sample text")
    tok_p.add_argument("--corpus", required=True, help="Training text snippet")
    tok_p.add_argument("--text", required=True, help="Target text to tokenize")
    tok_p.add_argument("--merges", type=int, default=30)

    bud_p = sub.add_parser("budget", help="Estimate prompt context window budget")
    bud_p.add_argument("--context-window", type=int, default=8192)
    bud_p.add_argument("--system", default="You are an intelligence analyst.")
    bud_p.add_argument("--instruction", required=True)
    bud_p.add_argument("--evidence", action="append", default=[])
    bud_p.add_argument("--reserve-output", type=int, default=1024)

    attn_p = sub.add_parser("attention", help="Run scaled dot-product attention on a 3-token demo")
    attn_p.add_argument("--causal", action="store_true")

    sim_p = sub.add_parser("similarity", help="Compare two strings via deterministic embeddings")
    sim_p.add_argument("--query", required=True)
    sim_p.add_argument("--doc", action="append", required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.command == "tokenize":
        bpe = SimpleBPETokenizer()
        bpe.train(args.corpus, num_merges=args.merges)
        toks = bpe.tokenize(args.text)
        ids = bpe.encode(args.text)
        print(json.dumps({"tokens": toks, "ids": ids, "merges": len(bpe.merges)}, indent=2))
        return 0

    if args.command == "budget":
        res = estimate_context_budget(
            context_window=args.context_window,
            system_text=args.system,
            instruction_text=args.instruction,
            evidence_texts=args.evidence,
            reserved_output_tokens=args.reserve_output,
        )
        print(json.dumps(res.__dict__, indent=2))
        return 0

    if args.command == "attention":
        q = [[1.0, 0.0], [0.5, 0.5], [0.0, 1.0]]
        k = [[1.0, 0.0], [0.0, 1.0], [0.8, 0.6]]
        v = [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]]
        res = scaled_dot_product_attention(q, k, v, causal_mask=args.causal)
        print(json.dumps(res.__dict__, indent=2))
        return 0

    if args.command == "similarity":
        from osint_atlas.ai.embeddings import rank_by_similarity

        embedder = DeterministicHashEmbedder()
        docs = [(f"doc-{i + 1}", txt) for i, txt in enumerate(args.doc)]
        ranked = rank_by_similarity(args.query, docs, embedder)
        print(json.dumps([r.__dict__ for r in ranked], indent=2))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
