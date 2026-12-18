"""RFC 3986 URL canonicalization, redirect unwrapping, and tracking-parameter stripping.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

from osint_atlas.logging_utils import configure_logging

TRACKING_PARAM_PREFIXES = ("utm_", "mtm_", "pk_")
TRACKING_PARAMS = {
    "fbclid",
    "gclid",
    "mc_cid",
    "mc_eid",
    "ref",
    "igsh",
    "si",
    "mkt_tok",
}


def unwrap_search_redirect(url: str) -> str:
    """Extract underlying destination URL from search-engine redirect wrappers if present."""
    parsed = urlparse(url.strip())
    host = (parsed.hostname or "").lower()
    if host.endswith("google.com") and parsed.path == "/url":
        params = dict(parse_qsl(parsed.query, keep_blank_values=True))
        target = params.get("q") or params.get("url")
        if target and target.lower().startswith(("http://", "https://")):
            return target
    return url.strip()


def normalize_url(raw_url: str, keep_fragment: bool = False) -> str:
    """Canonicalize a URL per RFC 3986 while removing common tracking parameters."""
    unwrapped = unwrap_search_redirect(raw_url)
    parsed = urlparse(unwrapped)
    if parsed.scheme.lower() not in ("http", "https"):
        raise ValueError(f"Unsupported or missing HTTP/HTTPS scheme in URL: '{raw_url}'")
    if not parsed.netloc:
        raise ValueError(f"Missing host in URL: '{raw_url}'")

    scheme = parsed.scheme.lower()
    host = (parsed.hostname or "").lower()
    port = parsed.port
    if (scheme == "http" and port == 80) or (scheme == "https" and port == 443) or port is None:
        netloc = host
    else:
        netloc = f"{host}:{port}"

    path = parsed.path or "/"
    if path != "/" and path.endswith("/"):
        path = path.rstrip("/")

    filtered_params = [
        (k, v)
        for k, v in parse_qsl(parsed.query, keep_blank_values=True)
        if not (k.lower() in TRACKING_PARAMS or k.lower().startswith(TRACKING_PARAM_PREFIXES))
    ]
    filtered_params.sort(key=lambda pair: (pair[0], pair[1]))
    query = urlencode(filtered_params)
    fragment = parsed.fragment if keep_fragment else ""

    return urlunparse((scheme, netloc, path, "", query, fragment))


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-url."""
    parser = argparse.ArgumentParser(
        prog="osint-url",
        description="Normalize HTTP/HTTPS URLs and strip tracking parameters offline.",
    )
    parser.add_argument("urls", nargs="*", help="URLs to normalize")
    parser.add_argument("-f", "--file", type=Path, default=None, help="File of URLs (one per line)")
    parser.add_argument("--keep-fragment", action="store_true")
    parser.add_argument("--json", action="store_true", help="Emit JSON list of normalized URLs")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-url."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        raw_list: list[str] = list(args.urls)
        if args.file is not None:
            raw_list.extend(
                line.strip()
                for line in args.file.read_text(encoding="utf-8").splitlines()
                if line.strip() and not line.strip().startswith("#")
            )
        if not raw_list:
            raise ValueError("Provide at least one URL argument or --file.")

        results = [
            {"raw": u, "normalized": normalize_url(u, keep_fragment=args.keep_fragment)}
            for u in raw_list
        ]
        if args.json:
            print(json.dumps(results, indent=2))
        else:
            for item in results:
                print(item["normalized"])
        return 0
    except (OSError, ValueError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
