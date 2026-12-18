"""Duplicate & near-duplicate image comparison and Hamming threshold calibration tool.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from dataclasses import asdict
from pathlib import Path

from osint_atlas.logging_utils import configure_logging
from osint_atlas.perceptual_hash import PerceptualHashes, hamming_distance, hash_image_file

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".ppm", ".webp"}


def compare_image_directory(
    directory: Path,
    *,
    metric: str = "phash",
    max_hamming: int = 8,
    ground_truth_same_pairs: list[tuple[str, str]] | None = None,
) -> dict[str, object]:
    """Hash all images in `directory` and find exact SHA-256 + perceptual near-matches."""
    if not directory.is_dir():
        raise FileNotFoundError(f"Directory not found: {directory}")

    files = sorted(p for p in directory.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS)
    records: list[PerceptualHashes] = [hash_image_file(f) for f in files]

    pairs: list[dict[str, object]] = []
    predicted_set: set[tuple[str, str]] = set()
    for i in range(len(records)):
        for j in range(i + 1, len(records)):
            ra, rb = records[i], records[j]
            da = hamming_distance(ra.ahash_hex, rb.ahash_hex)
            dd = hamming_distance(ra.dhash_hex, rb.dhash_hex)
            dp = hamming_distance(ra.phash_hex, rb.phash_hex)
            exact_sha = ra.sha256 == rb.sha256
            dist_sel = {"ahash": da, "dhash": dd, "phash": dp}[metric]
            is_match = exact_sha or dist_sel <= max_hamming
            name_a = Path(ra.file_path).name
            name_b = Path(rb.file_path).name
            if is_match:
                pair_key = (name_a, name_b) if name_a < name_b else (name_b, name_a)
                predicted_set.add(pair_key)
                pairs.append(
                    {
                        "left": name_a,
                        "right": name_b,
                        "exact_sha256": exact_sha,
                        "ahash_dist": da,
                        "dhash_dist": dd,
                        "phash_dist": dp,
                    }
                )

    out: dict[str, object] = {
        "disclaimer": (
            "Perceptual similarity does not establish shared authorship, history, or ownership."
        ),
        "files_hashed": len(records),
        "metric": metric,
        "max_hamming": max_hamming,
        "hashes": [asdict(r) for r in records],
        "matched_pairs": pairs,
    }

    if ground_truth_same_pairs is not None:
        true_set = {(a, b) if a < b else (b, a) for a, b in ground_truth_same_pairs}
        tp = len(predicted_set & true_set)
        fp = len(predicted_set - true_set)
        fn = len(true_set - predicted_set)
        prec = round(tp / (tp + fp), 4) if (tp + fp) else 0.0
        rec = round(tp / (tp + fn), 4) if (tp + fn) else 0.0
        out["calibration_metrics"] = {
            "tp": tp,
            "fp": fp,
            "fn": fn,
            "precision": prec,
            "recall": rec,
        }
    return out


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-img-dup."""
    parser = argparse.ArgumentParser(
        prog="osint-img-dup",
        description="Compare directory images via SHA-256 and perceptual Hamming thresholds.",
    )
    parser.add_argument("directory", type=Path)
    parser.add_argument("--metric", choices=("ahash", "dhash", "phash"), default="phash")
    parser.add_argument("--max-hamming", type=int, default=8)
    parser.add_argument("-o", "--output", type=Path, default=None)
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-img-dup."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        rep = compare_image_directory(
            args.directory, metric=args.metric, max_hamming=args.max_hamming
        )
        txt = json.dumps(rep, indent=2)
        if args.output is not None:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(txt, encoding="utf-8")
        print(txt)
        return 0
    except (FileNotFoundError, ValueError, OSError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
