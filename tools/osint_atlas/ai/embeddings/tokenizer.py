"""Educational Byte-Pair Encoding (BPE) tokenizer and context budget estimator.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass

WORD_SPLIT_RE = re.compile(r"\S+|\s+")


@dataclass(frozen=True)
class ContextBudget:
    """Breakdown of token allocations within a model context window."""

    context_window: int
    system_tokens: int
    instruction_tokens: int
    evidence_tokens: int
    reserved_output_tokens: int
    total_allocated: int
    remaining_tokens: int
    exceeds_window: bool


class SimpleBPETokenizer:
    """Transparent whitespace+subword BPE implementation for instruction & labs."""

    def __init__(self) -> None:
        self.merges: list[tuple[str, str]] = []
        self.vocab: dict[str, int] = {}
        self.inverse_vocab: dict[int, str] = {}

    def train(self, corpus: str, *, num_merges: int = 100) -> None:
        """Learn most-frequent adjacent symbol merges across whitespace-delimited words."""
        words = [w for w in corpus.split() if w]
        word_freqs = Counter(" ".join(list(w) + ["</w>"]) for w in words)
        vocab_dict: dict[str, int] = dict(word_freqs)
        self.merges = []

        for _ in range(num_merges):
            pairs: Counter[tuple[str, str]] = Counter()
            for word_repr, freq in vocab_dict.items():
                symbols = word_repr.split()
                for i in range(len(symbols) - 1):
                    pairs[(symbols[i], symbols[i + 1])] += freq
            if not pairs:
                break
            best_pair, best_count = pairs.most_common(1)[0]
            if best_count < 2:
                break
            self.merges.append(best_pair)
            merged = best_pair[0] + best_pair[1]
            bigram_pat = re.escape(f"{best_pair[0]} {best_pair[1]}")
            pat = re.compile(rf"(?<!\S){bigram_pat}(?!\S)")
            vocab_dict = {pat.sub(merged, word): freq for word, freq in vocab_dict.items()}

        tokens: set[str] = {"<unk>"}
        for word_repr in vocab_dict:
            tokens.update(word_repr.split())
        self.vocab = {tok: idx for idx, tok in enumerate(sorted(tokens))}
        self.inverse_vocab = {idx: tok for tok, idx in self.vocab.items()}

    def tokenize(self, text: str) -> list[str]:
        """Split text into learned BPE subword symbols."""
        out: list[str] = []
        for word in text.split():
            symbols = list(word) + ["</w>"]
            for left, right in self.merges:
                merged = left + right
                i = 0
                next_syms: list[str] = []
                while i < len(symbols):
                    if i < len(symbols) - 1 and symbols[i] == left and symbols[i + 1] == right:
                        next_syms.append(merged)
                        i += 2
                    else:
                        next_syms.append(symbols[i])
                        i += 1
                symbols = next_syms
            out.extend(symbols)
        return out

    def encode(self, text: str) -> list[int]:
        """Convert text to integer token IDs using learned vocabulary."""
        unk = self.vocab.get("<unk>", 0)
        return [self.vocab.get(tok, unk) for tok in self.tokenize(text)]

    def decode(self, token_ids: list[int]) -> str:
        """Reconstruct approximate text from token IDs."""
        pieces = [self.inverse_vocab.get(tid, "<unk>") for tid in token_ids]
        return "".join(pieces).replace("</w>", " ").strip()


def estimate_context_budget(
    *,
    context_window: int,
    system_text: str,
    instruction_text: str,
    evidence_texts: list[str],
    reserved_output_tokens: int = 1024,
) -> ContextBudget:
    """Estimate token budget consumption for system, instructions, evidence, and output."""
    if context_window <= 0:
        raise ValueError("context_window must be positive")

    def _count(txt: str) -> int:
        stripped = txt.strip()
        if not stripped:
            return 0
        # Blended word + character heuristic realistic for BPE English/technical prose
        word_est = int(round(len(stripped.split()) * 1.35))
        char_est = (len(stripped) + 3) // 4
        return max(1, word_est, char_est)

    sys_tok = _count(system_text)
    inst_tok = _count(instruction_text)
    ev_tok = sum(_count(e) for e in evidence_texts)
    allocated = sys_tok + inst_tok + ev_tok + max(0, reserved_output_tokens)
    remaining = context_window - allocated
    return ContextBudget(
        context_window=context_window,
        system_tokens=sys_tok,
        instruction_tokens=inst_tok,
        evidence_tokens=ev_tok,
        reserved_output_tokens=max(0, reserved_output_tokens),
        total_allocated=allocated,
        remaining_tokens=remaining,
        exceeds_window=remaining < 0,
    )
