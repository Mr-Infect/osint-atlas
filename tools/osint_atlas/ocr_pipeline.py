"""OCR extraction (`tesseract`) and CER/WER accuracy evaluation utility.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

from osint_atlas.evidence_hash import compute_file_hash
from osint_atlas.logging_utils import configure_logging


@dataclass(frozen=True)
class ErrorRateReport:
    """Character Error Rate (CER) and Word Error Rate (WER) evaluation summary."""

    ref_chars: int
    ref_words: int
    char_edits: int
    word_edits: int
    cer: float
    wer: float


def _seq_edit_distance(a: Sequence[str], b: Sequence[str]) -> int:
    if len(a) < len(b):
        a, b = b, a
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, item_a in enumerate(a, start=1):
        curr = [i]
        for j, item_b in enumerate(b, start=1):
            cost = 0 if item_a == item_b else 1
            curr.append(min(curr[-1] + 1, prev[j] + 1, prev[j - 1] + cost))
        prev = curr
    return prev[-1]


def compute_cer_wer(reference: str, hypothesis: str) -> ErrorRateReport:
    """Compute exact Levenshtein CER and WER between reference and hypothesis text."""
    ref_c = " ".join(reference.split())
    hyp_c = " ".join(hypothesis.split())
    ref_w = ref_c.split()
    hyp_w = hyp_c.split()

    c_edits = _seq_edit_distance(list(ref_c), list(hyp_c))
    w_edits = _seq_edit_distance(ref_w, hyp_w)
    cer = round(c_edits / len(ref_c), 4) if ref_c else 0.0
    wer = round(w_edits / len(ref_w), 4) if ref_w else 0.0
    return ErrorRateReport(
        ref_chars=len(ref_c),
        ref_words=len(ref_w),
        char_edits=c_edits,
        word_edits=w_edits,
        cer=cer,
        wer=wer,
    )


def run_ocr_image(
    image_path: Path,
    *,
    lang: str = "eng",
    psm: int = 6,
) -> dict[str, object]:
    """Run local `/usr/bin/tesseract` safely on an image and return SHA-256 + text."""
    if not image_path.is_file():
        raise FileNotFoundError(f"Image not found: {image_path}")
    tess = shutil.which("tesseract")
    if not tess:
        raise RuntimeError("tesseract binary not found on PATH.")

    raw = subprocess.check_output(
        [tess, str(image_path), "stdout", "--psm", str(psm), "-l", lang],
        stderr=subprocess.DEVNULL,
        timeout=30,
    )
    text = raw.decode("utf-8", errors="replace").strip()
    return {
        "file_path": str(image_path),
        "sha256": compute_file_hash(image_path).digest,
        "lang": lang,
        "psm": psm,
        "extracted_text": text,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-ocr."""
    parser = argparse.ArgumentParser(
        prog="osint-ocr",
        description="Local OCR extraction (Tesseract) and CER/WER transcript error evaluator.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    ext = sub.add_parser("extract", help="Extract text from image using tesseract")
    ext.add_argument("image_path", type=Path)
    ext.add_argument("--lang", default="eng")
    ext.add_argument("--psm", type=int, default=6)
    ext.add_argument("--ref-file", type=Path, default=None)

    ev = sub.add_parser(
        "eval", help="Evaluate CER and WER from reference vs hypothesis strings/files"
    )
    ev.add_argument("reference", type=Path)
    ev.add_argument("hypothesis", type=Path)

    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-ocr."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        if args.cmd == "extract":
            out = run_ocr_image(args.image_path, lang=args.lang, psm=args.psm)
            if args.ref_file is not None:
                ref_txt = args.ref_file.read_text(encoding="utf-8")
                out["accuracy"] = asdict(compute_cer_wer(ref_txt, str(out["extracted_text"])))
        else:
            ref_txt = args.reference.read_text(encoding="utf-8")
            hyp_txt = args.hypothesis.read_text(encoding="utf-8")
            out = asdict(compute_cer_wer(ref_txt, hyp_txt))
        print(json.dumps(out, indent=2))
        return 0
    except (
        FileNotFoundError,
        RuntimeError,
        ValueError,
        OSError,
        subprocess.SubprocessError,
    ) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
