"""SigMF (.sigmf-meta + .sigmf-data) metadata validator & IQ summary analyzer (`Local processing`).

Zero third-party dependencies required: parses `cf32_le` and `ci16_le` complex IQ streams in
pure Python and verifies SHA-512 sidecar checksums cleanly.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import struct
import sys
from collections.abc import Sequence
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def read_sigmf_iq(
    meta_path: Path, *, max_samples: int = 16384
) -> tuple[dict[str, object], list[complex]]:
    """Load SigMF metadata sidecar, verify datatype/SHA-512 if present, and decode IQ samples."""
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    if not isinstance(meta, dict) or "global" not in meta or "captures" not in meta:
        raise ValueError(f"Invalid SigMF sidecar missing required keys: {meta_path}")

    glob = meta["global"]
    if not isinstance(glob, dict):
        raise ValueError("SigMF 'global' field must be an object.")

    dtype = str(glob.get("core:datatype", "cf32_le"))
    data_path = meta_path.with_suffix(".sigmf-data")
    if not data_path.is_file():
        raise FileNotFoundError(f"Missing companion .sigmf-data file: {data_path}")

    raw_bytes = data_path.read_bytes()
    expected_sha = glob.get("core:sha512")
    if expected_sha and hashlib.sha512(raw_bytes).hexdigest() != str(expected_sha).lower():
        raise ValueError("SigMF core:sha512 integrity check failed against .sigmf-data.")

    samples: list[complex] = []
    if dtype == "cf32_le":
        step = 8
        count = min(len(raw_bytes) // step, max_samples)
        for idx in range(count):
            i_v, q_v = struct.unpack_from("<ff", raw_bytes, idx * step)
            samples.append(complex(i_v, q_v))
    elif dtype == "ci16_le":
        step = 4
        count = min(len(raw_bytes) // step, max_samples)
        for idx in range(count):
            i_v, q_v = struct.unpack_from("<hh", raw_bytes, idx * step)
            samples.append(complex(i_v / 32768.0, q_v / 32768.0))
    else:
        raise ValueError(f"Unsupported SigMF core:datatype '{dtype}'; use cf32_le or ci16_le.")

    return meta, samples


def analyze_sigmf(meta_path: Path, *, max_samples: int = 16384) -> dict[str, object]:
    """Summarize SigMF metadata, SHA-512 verification, DC offset, RMS power, and crest factor."""
    meta, samples = read_sigmf_iq(meta_path, max_samples=max_samples)
    if not samples:
        raise ValueError("Zero IQ samples decoded from .sigmf-data.")

    n = len(samples)
    mean_i = sum(z.real for z in samples) / n
    mean_q = sum(z.imag for z in samples) / n
    powers = [abs(z) ** 2 for z in samples]
    rms = math.sqrt(sum(powers) / n)
    peak_amp = max(abs(z) for z in samples)
    rms_dbfs = round(20.0 * math.log10(max(rms, 1e-12)), 3)
    crest_db = round(20.0 * math.log10(max(peak_amp / max(rms, 1e-12), 1e-12)), 3)

    glob = meta["global"]
    caps = meta["captures"]
    ann = meta.get("annotations", [])
    center_freq = (
        caps[0].get("core:frequency")
        if isinstance(caps, list) and caps and isinstance(caps[0], dict)
        else None
    )
    sample_rate = glob.get("core:sample_rate") if isinstance(glob, dict) else None

    return {
        "meta_file": str(meta_path),
        "datatype": glob.get("core:datatype") if isinstance(glob, dict) else None,
        "sample_rate_hz": sample_rate,
        "center_frequency_hz": center_freq,
        "samples_analyzed": n,
        "sha512_verified": bool(isinstance(glob, dict) and glob.get("core:sha512")),
        "dc_offset_i": round(mean_i, 6),
        "dc_offset_q": round(mean_q, 6),
        "rms_power_dbfs": rms_dbfs,
        "crest_factor_db": crest_db,
        "annotations_count": len(ann) if isinstance(ann, list) else 0,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-iq."""
    p = argparse.ArgumentParser(
        prog="osint-iq",
        description="Inspect and validate SigMF (.sigmf-meta + .sigmf-data) RF IQ captures.",
    )
    p.add_argument("meta_file", help="Path to .sigmf-meta sidecar file")
    p.add_argument("--max-samples", type=int, default=16384)
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-iq."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        res = analyze_sigmf(Path(args.meta_file), max_samples=int(args.max_samples))
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out + "\n", encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("SigMF inspection failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
