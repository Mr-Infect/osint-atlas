"""Safe allowlist-only Dark Web & advisory evidence collector (`Local / 127.0.0.1` safe).

Enforces strict source allowlists, never crawling arbitrary `.onion` URLs.
MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from osint_atlas.logging_utils import configure_logging

DEFAULT_ALLOWLIST_HOSTS = {"127.0.0.1", "localhost", "::1"}


def collect_allowlisted(
    source: str,
    *,
    query: str | None = None,
    allow_hosts: set[str] | None = None,
    max_bytes: int = 1_000_000,
) -> dict[str, object]:
    """Read local JSON/HTML file or fetch strictly allowlisted localhost URL safely."""
    allowed = allow_hosts or DEFAULT_ALLOWLIST_HOSTS
    now_utc = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

    if source.startswith(("http://", "https://")):
        parsed = urlparse(source)
        host = (parsed.hostname or "").lower()
        if host not in allowed:
            raise ValueError(
                f"Blocked non-allowlisted host '{host}'. Allowed hosts: {sorted(allowed)}."
            )
        req = urllib.request.Request(
            source, headers={"User-Agent": "OSINT-ATLAS-SafeCollector/1.0"}
        )
        with urllib.request.urlopen(req, timeout=5) as resp:  # noqa: S310
            raw_bytes = resp.read(max_bytes)
    else:
        p = Path(source)
        if not p.is_file():
            raise FileNotFoundError(f"Source file not found: {source}")
        raw_bytes = p.read_bytes()[:max_bytes]

    sha = hashlib.sha256(raw_bytes).hexdigest()
    text = raw_bytes.decode("utf-8", errors="replace")
    matches: list[object] = []
    if query:
        q = query.lower()
        try:
            doc = json.loads(text)
            rows = (
                doc
                if isinstance(doc, list)
                else next((v for v in doc.values() if isinstance(v, list)), [doc])
            )
            matches = [r for r in rows if q in json.dumps(r).lower()]
        except json.JSONDecodeError:
            matches = [line for line in text.splitlines() if q in line.lower()]

    return {
        "source": source,
        "acquired_utc": now_utc,
        "byte_size": len(raw_bytes),
        "sha256": sha,
        "query": query,
        "match_count": len(matches),
        "matches": matches,
    }


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-dw-collect."""
    p = argparse.ArgumentParser(
        prog="osint-dw-collect",
        description="Safely collect allowlisted local or 127.0.0.1 cyber-range evidence.",
    )
    p.add_argument("--source", required=True, help="Local JSON/HTML file or 127.0.0.1 URL")
    p.add_argument("--query", default=None, help="Optional case-insensitive filter string")
    p.add_argument("-o", "--output", default=None)
    return p


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-dw-collect."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level="WARNING", json_output=False)
    try:
        res = collect_allowlisted(args.source, query=args.query)
        out = json.dumps(res, indent=2)
        if args.output:
            Path(args.output).write_text(out, encoding="utf-8")
        else:
            print(out)
        return 0
    except (OSError, ValueError) as exc:
        logger.error("Allowlisted collection failed: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
