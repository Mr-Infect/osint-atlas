"""X.509 PEM certificate and trust-chain verifier backed by OpenSSL (`Local processing`).

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path

from osint_atlas.logging_utils import configure_logging


def inspect_x509_pem(
    cert_path: Path,
    *,
    ca_bundle: Path | None = None,
    san_warn_threshold: int = 10,
) -> dict[str, object]:
    """Extract X.509 fields cleanly using `openssl x509` and optional CA chain check."""
    if not cert_path.is_file():
        raise FileNotFoundError(f"Certificate PEM not found: {cert_path}")
    openssl_bin = shutil.which("openssl")
    if not openssl_bin:
        raise RuntimeError("openssl binary not found on PATH.")

    meta_proc = subprocess.run(
        [
            openssl_bin,
            "x509",
            "-in",
            str(cert_path),
            "-noout",
            "-subject",
            "-issuer",
            "-serial",
            "-dates",
            "-fingerprint",
            "-sha256",
            "-ext",
            "subjectAltName",
        ],
        capture_output=True,
        text=True,
        check=True,
        timeout=10,
    )
    text_out = meta_proc.stdout

    def _grab(prefix: str) -> str:
        m = re.search(
            rf"^{re.escape(prefix)}\s*=\s*(.+)$", text_out, flags=re.MULTILINE | re.IGNORECASE
        )
        return m.group(1).strip() if m else ""

    subject = _grab("subject")
    issuer = _grab("issuer")
    serial = _grab("serial")
    not_before = _grab("notBefore")
    not_after = _grab("notAfter")
    fp = _grab("sha256 Fingerprint").replace(":", "").lower()

    sans = re.findall(r"DNS:([^,\s]+)", text_out)
    ip_sans = re.findall(r"IP Address:([^,\s]+)", text_out)

    verify_ok: bool | None = None
    verify_detail = "Not checked (no --ca-bundle supplied)"
    if ca_bundle is not None:
        if not ca_bundle.is_file():
            raise FileNotFoundError(f"CA bundle not found: {ca_bundle}")
        vproc = subprocess.run(
            [openssl_bin, "verify", "-CAfile", str(ca_bundle), str(cert_path)],
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
        verify_ok = vproc.returncode == 0
        verify_detail = (vproc.stdout or vproc.stderr).strip()

    warnings: list[str] = []
    if len(sans) >= san_warn_threshold:
        warnings.append(
            f"High SAN count ({len(sans)} >= {san_warn_threshold}): "
            "likely shared CDN/multi-tenant cert."
        )
    if subject and subject == issuer:
        warnings.append("Self-signed certificate (Subject == Issuer).")

    expired = False
    if not_after:
        try:
            exp_dt = datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z").replace(
                tzinfo=timezone.utc
            )
            expired = exp_dt < datetime.now(timezone.utc)
        except ValueError:
            pass

    return {
        "file_path": str(cert_path),
        "subject": subject,
        "issuer": issuer,
        "serial_number": serial,
        "not_before": not_before,
        "not_after": not_after,
        "expired_now": expired,
        "sha256_fingerprint": fp,
        "san_dns": sans,
        "san_ip": ip_sans,
        "ca_verify_ok": verify_ok,
        "ca_verify_detail": verify_detail,
        "warnings": warnings,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-x509."""
    p = argparse.ArgumentParser(
        prog="osint-x509",
        description="Inspect PEM X.509 certificate metadata and verify trust chains offline.",
    )
    p.add_argument("--cert", required=True, help="Path to leaf X.509 PEM certificate")
    p.add_argument("--ca-bundle", default=None, help="Optional Root+Intermediate CA bundle PEM")
    p.add_argument("--san-warn-threshold", type=int, default=10)
    p.add_argument("-o", "--output", help="Write JSON summary to file")
    p.add_argument("--log-level", default="WARNING", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-x509."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=False)
    try:
        res = inspect_x509_pem(
            Path(args.cert),
            ca_bundle=Path(args.ca_bundle) if args.ca_bundle else None,
            san_warn_threshold=args.san_warn_threshold,
        )
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        logger.error("X.509 inspection failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
