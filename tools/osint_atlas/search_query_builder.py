"""Engine-aware OSINT search query construction and syntax validation utility.

Supports Google, Bing, DuckDuckGo, and Brave Search operator dialects while
warning on deprecated operators (cache:, link:) and query word-budget limits.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass, field
from pathlib import Path

from osint_atlas.logging_utils import configure_logging

SUPPORTED_ENGINES = ("google", "bing", "duckduckgo", "brave")
DEPRECATED_OPERATORS = ("cache:", "link:", "info:")


@dataclass(frozen=True)
class BuiltQuery:
    """Structured output of search query construction."""

    engine: str
    query: str
    approx_token_count: int
    warnings: list[str] = field(default_factory=list)


def _quote_if_multiword(term: str) -> str:
    clean = term.strip()
    if not clean:
        return ""
    if clean.startswith('"') and clean.endswith('"'):
        return clean
    if " " in clean:
        return f'"{clean}"'
    return clean


def build_search_query(
    engine: str,
    terms: Sequence[str] = (),
    any_terms: Sequence[str] = (),
    exclude: Sequence[str] = (),
    site: str | None = None,
    filetype: str | None = None,
    intitle: str | None = None,
    inurl: str | None = None,
    after: str | None = None,
    before: str | None = None,
) -> BuiltQuery:
    """Build a valid search query string for a target search engine."""
    eng = engine.lower().strip()
    if eng not in SUPPORTED_ENGINES:
        raise ValueError(
            f"Unsupported engine '{engine}'. Choose from: {', '.join(SUPPORTED_ENGINES)}"
        )

    parts: list[str] = []
    warnings: list[str] = []

    if site:
        parts.append(f"site:{site.strip()}")
    if filetype:
        ft = filetype.strip().lstrip(".")
        op = "ext" if eng == "brave" else "filetype"
        parts.append(f"{op}:{ft}")
    if intitle:
        parts.append(f"intitle:{_quote_if_multiword(intitle)}")
    if inurl:
        if eng == "brave":
            warnings.append(
                "Brave Search primarily documents site:/intitle:/ext:; inurl: may be ignored."
            )
        parts.append(f"inurl:{inurl.strip()}")
    if after:
        if eng != "google":
            warnings.append(f"Date operator after: is primarily documented for Google, not {eng}.")
        parts.append(f"after:{after.strip()}")
    if before:
        if eng != "google":
            warnings.append(f"Date operator before: is primarily documented for Google, not {eng}.")
        parts.append(f"before:{before.strip()}")

    for term in terms:
        quoted = _quote_if_multiword(term)
        if quoted:
            for dep in DEPRECATED_OPERATORS:
                if dep in quoted.lower():
                    warnings.append(f"Deprecated/retired operator detected in term: {dep}")
            parts.append(quoted)

    any_clean = [_quote_if_multiword(t) for t in any_terms if t.strip()]
    if len(any_clean) == 1:
        parts.append(any_clean[0])
    elif len(any_clean) > 1:
        parts.append(f"({' OR '.join(any_clean)})")

    for ex in exclude:
        ex_clean = ex.strip().lstrip("-")
        if ex_clean:
            if eng == "brave":
                parts.append(f"NOT {_quote_if_multiword(ex_clean)}")
            else:
                parts.append(f"-{_quote_if_multiword(ex_clean)}")

    query = " ".join(parts).strip()
    if not query:
        raise ValueError("Cannot build an empty query; specify at least one term or operator.")

    token_count = len(query.split())
    if token_count > 30:
        warnings.append(
            f"Query contains {token_count} whitespace tokens (>30); "
            "engines may silently truncate long queries."
        )

    return BuiltQuery(engine=eng, query=query, approx_token_count=token_count, warnings=warnings)


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser for osint-query."""
    parser = argparse.ArgumentParser(
        prog="osint-query",
        description="Construct and validate OSINT search engine queries safely offline.",
    )
    parser.add_argument("--engine", choices=SUPPORTED_ENGINES, default="google")
    parser.add_argument("--terms", default="", help="Comma-separated required keywords/phrases")
    parser.add_argument("--any-terms", default="", help="Comma-separated Boolean OR alternatives")
    parser.add_argument("--exclude", default="", help="Comma-separated excluded terms")
    parser.add_argument("--site", default=None)
    parser.add_argument("--filetype", default=None)
    parser.add_argument("--intitle", default=None)
    parser.add_argument("--inurl", default=None)
    parser.add_argument("--after", default=None, help="YYYY-MM-DD")
    parser.add_argument("--before", default=None, help="YYYY-MM-DD")
    parser.add_argument("--spec-file", type=Path, default=None, help="Optional JSON query spec")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--log-level", default="WARNING", choices=("DEBUG", "INFO", "WARNING", "ERROR")
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for osint-query."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    logger = configure_logging(level=args.log_level, json_output=args.json)

    try:
        if args.spec_file is not None:
            spec = json.loads(args.spec_file.read_text(encoding="utf-8"))
            built = build_search_query(**spec)
        else:
            built = build_search_query(
                engine=args.engine,
                terms=[t for t in args.terms.split(",") if t.strip()],
                any_terms=[t for t in args.any_terms.split(",") if t.strip()],
                exclude=[t for t in args.exclude.split(",") if t.strip()],
                site=args.site,
                filetype=args.filetype,
                intitle=args.intitle,
                inurl=args.inurl,
                after=args.after,
                before=args.before,
            )
        if args.json:
            print(json.dumps(asdict(built), indent=2))
        else:
            print(f"[{built.engine}] {built.query}")
            for w in built.warnings:
                print(f"WARNING: {w}", file=sys.stderr)
        return 0
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        logger.error("%s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
