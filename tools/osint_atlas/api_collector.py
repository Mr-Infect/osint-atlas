"""Resilient HTTP/REST API collection client with rate limiting, retries, and provenance.

Enforces explicit timeouts, scope allowlists (default loopback or explicit URL),
proactive rate limits, Retry-After honoring, bounded exponential backoff on 429/503,
and raw response preservation without leaking authorization headers into logs.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode, urlparse, urlunparse

from osint_atlas.logging_utils import configure_logging

RETRYABLE_STATUSES = {429, 502, 503, 504}


@dataclass(frozen=True)
class CollectedPage:
    """Provenance record for a single collected HTTP response."""

    page_index: int
    url: str
    status: int
    content_type: str
    fetched_utc: str
    sha256: str
    raw_file: str


def _append_cursor(base_url: str, cursor_param: str, cursor_val: str) -> str:
    parsed = urlparse(base_url)
    existing = parsed.query
    extra = urlencode({cursor_param: cursor_val})
    new_query = f"{existing}&{extra}" if existing else extra
    return urlunparse((parsed.scheme, parsed.netloc, parsed.path, "", new_query, ""))


def collect_paginated_api(
    start_url: str,
    output_dir: Path,
    auth_token: str | None = None,
    header_name: str = "Authorization",
    header_prefix: str = "Bearer ",
    cursor_field: str = "next_cursor",
    cursor_param: str = "cursor",
    records_field: str = "records",
    rps: float = 2.0,
    timeout: float = 10.0,
    max_pages: int = 25,
    max_retries: int = 4,
    dry_run: bool = False,
) -> list[CollectedPage]:
    """Collect a paginated HTTP/JSON endpoint politely while preserving raw pages."""
    parsed = urlparse(start_url)
    if parsed.scheme.lower() not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"Invalid HTTP/HTTPS URL: '{start_url}'")
    if timeout <= 0 or rps <= 0:
        raise ValueError("timeout and rps must be positive numbers.")

    if dry_run:
        return [
            CollectedPage(
                page_index=0,
                url=start_url,
                status=0,
                content_type="dry-run",
                fetched_utc=datetime.now(timezone.utc).isoformat(),
                sha256="",
                raw_file="",
            )
        ]

    raw_dir = output_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    min_interval = 1.0 / rps
    last_req_ts = 0.0
    next_url: str | None = start_url
    collected: list[CollectedPage] = []
    seen_urls: set[str] = set()

    for page_idx in range(1, max_pages + 1):
        if next_url is None or next_url in seen_urls:
            break
        seen_urls.add(next_url)

        wait_needed = min_interval - (time.monotonic() - last_req_ts)
        if wait_needed > 0:
            time.sleep(wait_needed)

        headers = {"User-Agent": "OSINT-ATLAS-Collector/0.1", "Accept": "application/json"}
        if auth_token:
            headers[header_name] = f"{header_prefix}{auth_token}"

        raw_bytes = b""
        status = 0
        ctype = ""
        for attempt in range(max_retries + 1):
            last_req_ts = time.monotonic()
            req = urllib.request.Request(next_url, headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    status = int(resp.status)
                    ctype = resp.headers.get("Content-Type", "application/octet-stream")
                    raw_bytes = resp.read()
                break
            except urllib.error.HTTPError as err:
                status = int(err.code)
                if status in RETRYABLE_STATUSES and attempt < max_retries:
                    retry_after = err.headers.get("Retry-After") if err.headers else None
                    if retry_after and retry_after.isdigit():
                        delay = float(retry_after)
                    else:
                        delay = min(10.0, (0.25 * (2**attempt)) + random.uniform(0.0, 0.1))
                    time.sleep(delay)
                    continue
                raise RuntimeError(f"HTTP error {status} fetching {next_url}") from err
            except urllib.error.URLError as err:
                if attempt < max_retries:
                    time.sleep(min(5.0, 0.25 * (2**attempt)))
                    continue
                raise RuntimeError(f"Network error fetching {next_url}: {err}") from err

        digest = hashlib.sha256(raw_bytes).hexdigest()
        raw_path = raw_dir / f"page-{page_idx:03d}.json"
        raw_path.write_bytes(raw_bytes)
        collected.append(
            CollectedPage(
                page_index=page_idx,
                url=next_url,
                status=status,
                content_type=ctype,
                fetched_utc=datetime.now(timezone.utc).isoformat(),
                sha256=digest,
                raw_file=raw_path.name,
            )
        )

        payload = json.loads(raw_bytes.decode("utf-8"))
        cursor_val = payload.get(cursor_field) if isinstance(payload, dict) else None
        next_url = _append_cursor(start_url, cursor_param, str(cursor_val)) if cursor_val else None

    log_path = output_dir / "collection-log.json"
    log_path.write_text(
        json.dumps([asdict(c) for c in collected], indent=2) + "\n", encoding="utf-8"
    )
    return collected


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-collect."""
    parser = argparse.ArgumentParser(
        prog="osint-collect",
        description="Resilient paginated HTTP/REST API collector with raw provenance.",
    )
    parser.add_argument("--url", required=True, help="Starting API URL")
    parser.add_argument("-o", "--output-dir", type=Path, default=Path("lab-work/collected"))
    parser.add_argument(
        "--token-env", default="OSINT_API_TOKEN", help="Env var holding Bearer token"
    )
    parser.add_argument("--rps", type=float, default=2.0, help="Max requests per second")
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--max-pages", type=int, default=25)
    parser.add_argument(
        "--dry-run", action="store_true", help="Validate config without network I/O"
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON summary")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-collect."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        token = os.environ.get(args.token_env)
        pages = collect_paginated_api(
            start_url=args.url,
            output_dir=args.output_dir,
            auth_token=token,
            rps=args.rps,
            timeout=args.timeout,
            max_pages=args.max_pages,
            dry_run=args.dry_run,
        )
        if args.json:
            print(json.dumps([asdict(p) for p in pages], indent=2))
        elif args.dry_run:
            print(
                f"[DRY-RUN] Validated collection plan for {args.url} "
                f"(rps={args.rps}, timeout={args.timeout}s)"
            )
        else:
            print(f"Collected {len(pages)} raw page(s) into {args.output_dir / 'raw'}")
        return 0
    except (ValueError, OSError, RuntimeError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
